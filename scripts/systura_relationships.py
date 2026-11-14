#!/usr/bin/env python3
"""Check or preview Systura's derived relationship index (Python 3.10+).

  check [--state head|working]  require exact relationship-TSV equality (default working)
  build                         preview working relationship-index regeneration

Output is one JSON object on stdout; success exits 0, every error exits 2.
`build --apply --preview FILE --token TOK` publishes through the shared
publisher (task 012 S4) and is rejected until that publisher exists.
"""

import hashlib
from pathlib import Path
import sys

try:
    from . import systura_catalog as catalog
    from . import systura_cli as cli
except ImportError:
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
    if args.apply or args.preview or args.token:
        raise cli.Usage("build --apply requires the shared publisher (task 012 S4); not yet available")
    selected = catalogs["working"]
    content = selected.tsv()
    current = snapshots["working"].files.get(catalog.RELATIONSHIP_INDEX)
    result = cli.envelope(root, head, "working", "build", "preview", pending, selected.diagnostics)
    result.update(changed=current != content, relationships=len(content.splitlines()),
                  content=content.decode("utf-8"),
                  content_sha256=hashlib.sha256(content).hexdigest())
    return result


def main(argv=None):
    return cli.main(run, __doc__, argv)


if __name__ == "__main__":
    sys.exit(main())
