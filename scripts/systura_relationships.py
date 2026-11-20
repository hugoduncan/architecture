#!/usr/bin/env python3
"""Check or regenerate Systura's derived relationship index (Python 3.10+).

Usage: systura_relationships.py [GLOBAL_OPTIONS] decisions OPERATION [ARGUMENTS]
Breaking change: unscoped operations are rejected. Only Decisions is supported;
Entities and analysis operations are not implemented.
Operation options follow OPERATION.

  check [--state head|working]  require exact relationship-TSV equality (default working)
  build                         preview working relationship-index regeneration

  build --apply                  recompute current inputs and publish through the shared
                                lock/journal publisher (systura_publish.py)

Global options precede decisions: --root ROOT, --known-conflict FILE (repeatable;
validated and captured per invocation, never resolved against identities).
Build previews by default; --apply writes current inputs without a saved preview
or token. Previews do not bind later writes. No operation stages or commits.
Output is one JSON object on stdout; success exits 0, every error exits 2.
All repository operations share one nonblocking worktree lock. Contention returns
writer-busy (exit 2); an unfinished journal blocks normal reads and writes until
recovery. Locks do not span invocations or coordinate external editors/Git.

"""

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


def register_commands(parser):
    """Register capability operations on a supplied group parser."""
    commands = parser.add_subparsers(dest="command", required=True, parser_class=cli.Parser)
    check = commands.add_parser("check")
    check.add_argument("--state", choices=("head", "working"), default="working")
    build = commands.add_parser("build")
    build.add_argument("--apply", action="store_true")
    return commands.choices


def arguments(argv):
    parser = cli.parser("systura_relationships.py", __doc__)
    register_commands(cli.decisions_parser(parser))
    return parser.parse_args(argv)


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
    paths = cli.known_conflicts(args) or []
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

    return cli.proposal_result(root, head, "build",
                               lambda: proposal(root, head, operation), apply=args.apply)


def main(argv=None):
    return cli.main(arguments, run, __doc__, argv)


if __name__ == "__main__":
    sys.exit(main())
