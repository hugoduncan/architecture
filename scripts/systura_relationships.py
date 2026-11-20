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
All repository operations share one nonblocking worktree lock. Contention returns
writer-busy (exit 2); an unfinished journal blocks normal reads and writes until
recovery. Locks do not span invocations or coordinate external editors/Git.

"""

from pathlib import Path
import sys

try:
    from . import systura_capture as capture
    from . import systura_catalog as catalog
    from . import systura_cli as cli
    from . import systura_conflicts as conflicts
    from . import systura_graph as graph
    from . import systura_publish as publish
except ImportError:
    import systura_capture as capture
    import systura_catalog as catalog
    import systura_cli as cli
    import systura_conflicts as conflicts
    import systura_graph as graph
    import systura_publish as publish


KINDS = catalog.KINDS


def arguments(argv):
    parser = cli.parser("systura_relationships.py", __doc__)
    commands = parser.add_subparsers(dest="command", required=True, parser_class=cli.Parser)
    check = commands.add_parser("check")
    check.add_argument("--state", choices=("head", "working"), default="working")
    build = commands.add_parser("build")
    build.add_argument("--apply", action="store_true")
    build.add_argument("--preview", type=Path)
    build.add_argument("--token")
    args = parser.parse_args(argv)
    if args.command == "build":
        if not (args.apply and args.preview and args.token) and (args.apply or args.preview or args.token):
            raise cli.Usage("build --apply requires --preview FILE and --token TOK")
    return args


def proposal(root, head, operation):
    """Build a validated relationship-index proposal from current inputs."""
    paths = operation["conflicts"]
    # Build exposes authored structure only: conflicts are validated and
    # bound into the capture, never resolved against identities.
    entries = conflicts.load(paths).entries
    writes = (catalog.RELATIONSHIP_INDEX,)
    initial, working, catalogs = capture.first_capture(root, head, entries, writes=writes)
    pending = capture.pending(catalogs)
    selected = catalogs["working"]
    before = {catalog.RELATIONSHIP_INDEX: working.files.get(catalog.RELATIONSHIP_INDEX)}
    after = {catalog.RELATIONSHIP_INDEX: selected.tsv()}
    request = publish.bound_request(root, head, {**operation, "conflicts": paths}, initial,
                                    before, after, writes=writes, conflicts=entries)
    return publish.Proposal(request=request, before=before, after=after,
                            pending=pending, diagnostics=selected.diagnostics)


def run(args, context):
    """Execute parsed arguments under the shared CLI operation lock."""
    root, head = context["root"], context["head"]
    context.update(root=root, head=head)
    paths = cli.known_conflicts(args)
    if args.command == "check" or not args.apply:
        paths = paths or []
    if args.command == "check":
        # Same capture boundary as review reads (plan/snapshots.md step 5).
        known = conflicts.load(paths)
        before, snapshots, catalogs, pending = capture.read_capture(root, head, known.entries)
        selected = catalogs[args.state]
        snapshot = snapshots[args.state]
        index = f"{catalog.layout_root(snapshot)}/relationships-index.tsv"
        actual = snapshot.files.get(index)
        if actual != selected.tsv():
            raise catalog.CatalogError(
                "index-drift", f"{index}: "
                + ("missing" if actual is None else "stale") + " relationship index; run build",
                location=index, input_state=args.state)
        result = cli.envelope(root, head, args.state, "relationship-index", "read", pending, selected.diagnostics)
        result.update(graph.validate(selected), index_matches=True)
        capture.recheck(root, before)
        return result
    operation = {"name": "build", "arguments": {}, "conflicts": paths}

    def compute(paths):
        return proposal(root, head, {**operation, "conflicts": paths})

    if args.apply:
        def fresh(paths):
            return compute(paths).publication_inputs()

        req, before, after = publish.apply(root, args.preview, args.token, operation, fresh)
        _, catalogs, pending = capture.current_state(root, head)
        selected = catalogs["working"]
        result = cli.envelope(root, head, "working", "build", "write", pending, selected.diagnostics)
        result.update(publish.presentation(req, before, after, True))
    else:
        publish.refuse_journal(root)
        proposed = compute(operation["conflicts"])
        result = cli.envelope(root, head, "working", "build", "preview",
                              proposed.pending, proposed.diagnostics)
        result.update(publish.presentation(*proposed.publication_inputs(), False))
    return result


def main(argv=None):
    return cli.main(arguments, run, __doc__, argv)


if __name__ == "__main__":
    sys.exit(main())
