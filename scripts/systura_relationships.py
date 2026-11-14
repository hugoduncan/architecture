#!/usr/bin/env python3
"""Check or preview Systura's derived relationship index (Python 3.10+).

  check [--state head|working]  require exact relationship-TSV equality (default working)
  build                         preview working relationship-index regeneration

  build --apply --preview FILE --token TOK
                                publish a saved build preview through the shared
                                lock/journal publisher (systura_publish.py)

Global options precede COMMAND: --root ROOT, --known-conflict FILE (repeatable;
validated and bound into build previews, never resolved against identities).
Output is one JSON object on stdout; success exits 0, every error exits 2.
"""

from pathlib import Path
import sys

try:
    from . import systura_catalog as catalog
    from . import systura_cli as cli
    from . import systura_conflicts as conflicts
    from . import systura_publish as publish
except ImportError:
    import systura_conflicts as conflicts
    import systura_publish as publish
    import systura_catalog as catalog
    import systura_cli as cli


KINDS = catalog.KINDS


def assertions(text, location):
    """Legacy tuple view for pre-S2/S5 consumers; removed when they migrate."""
    for number, label, token, title, link in catalog.section_assertions(text.splitlines(), location):
        if label not in catalog.LABELS:
            raise ValueError(f"{location}:{number}: unsupported relationship label {label!r}")
        yield f"{location}:{number}", catalog.LABELS[label], token.rsplit("@", 1)[0] if "@" in token else token, title, link


def arguments(argv):
    parser = cli.parser("systura_relationships.py", __doc__)
    commands = parser.add_subparsers(dest="command", required=True, parser_class=cli.Parser)
    check = commands.add_parser("check")
    check.add_argument("--state", choices=("head", "working"), default="working")
    build = commands.add_parser("build")
    build.add_argument("--apply", action="store_true")
    build.add_argument("--preview", type=Path)
    build.add_argument("--token")
    return parser.parse_args(argv)


def capture(root, head):
    """Validate HEAD, staged and working catalogs; return (catalogs, snapshots, pending)."""
    snapshots = {"head": catalog.commit_snapshot(root, head),
                 "index": catalog.index_snapshot(root),
                 "working": catalog.working_snapshot(root)}
    catalogs = {state: catalog.parse_catalog(snap) for state, snap in snapshots.items()}
    return catalogs, snapshots, catalog.pending(catalogs["head"], catalogs["index"], catalogs["working"])


def run(argv, context):
    args = arguments(argv)
    root, head = catalog.repository(args.root)
    context.update(root=root, head=head)
    paths = cli.known_conflicts(args)
    if args.command == "check" or not args.apply:
        paths = paths or []
        conflicts.load(paths)
    catalogs, snapshots, pending = capture(root, head)
    if args.command == "check":
        selected, snapshot = catalogs[args.state], snapshots[args.state]
        expected = selected.tsv()
        actual = snapshot.files.get(catalog.RELATIONSHIP_INDEX)
        result = cli.envelope(root, head, args.state, "relationship-index", "read", pending, selected.diagnostics)
        if actual != expected:
            raise catalog.CatalogError(
                "index-drift", f"{catalog.RELATIONSHIP_INDEX}: "
                + ("missing" if actual is None else "stale") + " relationship index; run build",
                location=catalog.RELATIONSHIP_INDEX, input_state=args.state)
        result["relationships"] = len(expected.splitlines())
        return result
    if not (args.apply and args.preview and args.token) and (args.apply or args.preview or args.token):
        raise cli.Usage("build --apply requires --preview FILE and --token TOK")
    operation = {"name": "build", "arguments": {}, "conflicts": paths}

    def compute(paths):
        # Build exposes authored structure only: conflicts are validated and
        # bound into the capture, never resolved against identities.
        entries = conflicts.load(paths).entries
        catalogs, _, _ = capture(root, head)
        manifest, working = publish.capture(root, head, writes=(catalog.RELATIONSHIP_INDEX,),
                                            conflicts=entries)
        selected = catalog.parse_catalog(working)
        pending = catalog.pending(catalogs["head"], catalogs["index"], selected)
        before = {catalog.RELATIONSHIP_INDEX: working.files.get(catalog.RELATIONSHIP_INDEX)}
        after = {catalog.RELATIONSHIP_INDEX: selected.tsv()}
        request = publish.request(root, {**operation, "conflicts": paths}, manifest, before, after)
        return request, before, after, selected, pending

    if args.apply:
        def fresh(paths):
            req, before, after, *_ = compute(paths)
            return req, before, after

        req, before, after = publish.apply(root, args.preview, args.token, operation, fresh)
        catalogs, _, pending = capture(root, head)
        selected = catalogs["working"]
        result = cli.envelope(root, head, "working", "build", "write", pending, selected.diagnostics)
        result.update(publish.presentation(req, before, after, True))
    else:
        req, before, after, selected, pending = compute(operation["conflicts"])
        result = cli.envelope(root, head, "working", "build", "preview", pending, selected.diagnostics)
        result.update(publish.presentation(req, before, after, False))
    result["relationships"] = len(after[catalog.RELATIONSHIP_INDEX].splitlines())
    return result


def main(argv=None):
    return cli.main(run, __doc__, argv)


if __name__ == "__main__":
    sys.exit(main())
