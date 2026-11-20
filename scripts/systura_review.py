#!/usr/bin/env python3
"""Read Systura numbered revisions and retained history; preview/apply authoring (Python 3.10+).

Usage: systura_review.py [GLOBAL_OPTIONS] decisions OPERATION [ARGUMENTS]
Breaking change: unscoped operations are rejected. Only Decisions is supported;
Entities and analysis operations are not implemented.
Operation options follow OPERATION.

Read-only (no writes): current, resolve, history, status, find, node, graph,
validate. --state selects HEAD or the working tree; default `head` except
`status` (default `working`); resolve/history read retained history only.
Authoring previews by default; --apply writes current inputs under the shared
lock/journal, without staging. Saved-preview and token arguments are rejected.

  current ID [--state head|working]        selected metadata, committed reference, pending
  resolve ID@N [--commit FULL_SHA] [--content]
                                           every retained exact state of ID at revision N
  history ID [--content]                   every retained numbered occurrence of ID
  status (ID|--all) [--state head|working] direct Depends on/Addresses pin freshness
                                           (pending|unassessed|stale|fresh; never approval)
  find QUERY [--id] [--state head|working] literal case-insensitive title search, or exact ID
  node ID [--content] [--state head|working]
                                           selected metadata, incoming/outgoing typed edges
  graph [--state head|working]             complete node/edge export (no freshness/approval)
  validate [--state head|working]          structural validation counts, incomplete pins
  pin SRC KIND TARGET --revision N --affirm-reconciled
      --source-classification non-material|prepared-material|new [--prepared-revision N]
      [--apply]                           reconcile one depends-on/addresses edge
  revision ID (--material --reason continuing-requirement|complete-unknown
      | --non-material) [--prepared-revision N] [--apply]
  init-marker ID --path PATH [--apply]    initialize a new definition at revision 1

Global options precede decisions: --root ROOT (worktree top level, default cwd),
--known-conflict FILE (repeatable systura-conflicts/1 caller assertions; matching
ID@N identities fail `known-conflict`, exit 2).
Output is one JSON object on stdout; success exits 0, every error exits 2.

Former event commands (`assess`, `check`, `report`, argument-less `history`)
and SHA references are rejected as usage errors; historical assessment JSON is
never read or written.
All repository operations share one nonblocking worktree lock. Contention returns
writer-busy (exit 2); an unfinished journal blocks normal reads and writes until
recovery. Locks do not span invocations or coordinate external editors/Git.

"""

import sys

try:
    from . import systura_authoring as authoring
    from . import systura_capture as capture
    from . import systura_catalog as catalog
    from . import systura_cli as cli
    from . import systura_conflicts as conflicts
    from . import systura_graph as graph
    from . import systura_history as history
    from . import systura_publish as publish
except ImportError:
    import systura_authoring as authoring
    import systura_capture as capture
    import systura_conflicts as conflicts
    import systura_catalog as catalog
    import systura_cli as cli
    import systura_graph as graph
    import systura_history as history
    import systura_publish as publish

def register_commands(parser):
    """Register capability operations on a supplied group parser."""
    commands = parser.add_subparsers(dest="command", required=True, parser_class=cli.Parser)
    current = commands.add_parser("current")
    current.add_argument("id")
    current.add_argument("--state", choices=("head", "working"), default="head")
    resolve = commands.add_parser("resolve")
    resolve.add_argument("reference")
    resolve.add_argument("--commit")
    resolve.add_argument("--content", action="store_true")
    past = commands.add_parser("history")
    past.add_argument("id")
    past.add_argument("--content", action="store_true")
    status = commands.add_parser("status")
    status.add_argument("id", nargs="?")
    status.add_argument("--all", action="store_true")
    status.add_argument("--state", choices=("head", "working"), default="working")
    find = commands.add_parser("find")
    find.add_argument("query")
    find.add_argument("--id", action="store_true")
    neighbour = commands.add_parser("node")
    neighbour.add_argument("id")
    neighbour.add_argument("--content", action="store_true")
    for name in ("graph", "validate"):
        commands.add_parser(name)
    for sub in (find, neighbour, commands.choices["graph"], commands.choices["validate"]):
        sub.add_argument("--state", choices=("head", "working"), default="head")
    pin = commands.add_parser("pin")
    pin.add_argument("source")
    pin.add_argument("kind", choices=authoring.PIN_KINDS)
    pin.add_argument("target")
    pin.add_argument("--revision", type=positive, required=True)
    pin.add_argument("--affirm-reconciled", action="store_true")
    pin.add_argument("--source-classification", choices=authoring.CLASSIFICATIONS, required=True)
    pin.add_argument("--prepared-revision", type=positive)
    revision = commands.add_parser("revision")
    revision.add_argument("id")
    judgment = revision.add_mutually_exclusive_group(required=True)
    judgment.add_argument("--material", action="store_true")
    judgment.add_argument("--non-material", action="store_true")
    revision.add_argument("--reason", choices=authoring.REASONS)
    revision.add_argument("--prepared-revision", type=positive)
    init = commands.add_parser("init-marker")
    init.add_argument("id")
    init.add_argument("--path", required=True)
    for command in (pin, revision, init):
        command.add_argument("--apply", action="store_true")
    return commands.choices


def validate_arguments(args):
    """Reject semantic argument errors before repository admission."""
    if args.command == "revision" and (args.reason is None) == args.material:
        raise cli.Usage("--reason is required exactly with --material")
    if args.command == "pin":
        if not args.affirm_reconciled:
            raise cli.Usage("pin requires --affirm-reconciled")
        if (args.prepared_revision is None) != (args.source_classification != "prepared-material"):
            raise cli.Usage("--prepared-revision is required exactly for --source-classification prepared-material")
    if args.command == "status" and (args.id is None) == (not args.all):
        raise cli.Usage("status requires exactly one of ID or --all")
    if args.command == "resolve":
        history.parse_reference(args.reference)
        if args.commit is not None and history.FULL_SHA.fullmatch(args.commit) is None:
            raise cli.Usage(f"{args.commit!r}: --commit requires a full lowercase object ID")
    return args


def arguments(argv):
    parser = cli.parser("systura_review.py", __doc__)
    register_commands(cli.decisions_parser(parser))
    return validate_arguments(parser.parse_args(argv))


def positive(value):
    try:
        return catalog.parse_revision(value)
    except ValueError as error:
        raise cli.Usage(str(error)) from None


# ---------------------------------------------------------------- commands

def current(args, catalogs, pending_ids, known):
    ident = args.id
    if not any(ident in c.records for c in catalogs.values()):
        raise catalog.CatalogError("unknown-id", f"{ident}: unknown ID", id=ident)
    committed = catalogs["head"].records.get(ident)
    selected = catalogs[args.state].records.get(ident)
    for record in (selected, committed):
        if record is not None and known.blocked(ident, record.revision):
            raise conflicts.error(ident, record.revision)
    result = {"node": None, "pending_record": None,
              "committed_revision": committed.revision if committed else None,
              "committed_reference": f"{ident}@{committed.revision}" if committed else None}
    if selected is not None:
        result["node"] = graph.node(selected, catalogs, pending_ids)
    elif args.state == "working":
        raise catalog.CatalogError("unknown-id", f"{ident}: not in the working catalog",
                                   id=ident, input_state="working")
    else:
        state = "working" if ident in catalogs["working"].records else "index"
        result["pending_record"] = graph.node(catalogs[state].records[ident], catalogs, pending_ids) | {
            "record_state": state}
    return result


def edge_conflict(edge, catalogs, selected, known):
    """Source/target selected or committed identities, or the pin, under conflict."""
    committed = catalogs["head"].records
    for ident, record in ((edge.source, selected.records[edge.source]), (edge.source, committed.get(edge.source)),
                          (edge.target, selected.records[edge.target]), (edge.target, committed.get(edge.target))):
        if record is not None and known.blocked(ident, record.revision):
            return ident, record.revision
    if known.blocked(edge.target, edge.pin):
        return edge.target, edge.pin
    return None


def freshness_entry(edge, catalogs, selected, pending_ids, retained, known):
    """One direct reviewable edge; raises an edge-identifying error for a bad basis.

    A pin is valid when the target has a retained numbered occurrence at that
    revision, or the target is pending and the pin names its selected revision
    (a prepared, not-yet-committed target revision).
    """
    source, target = selected.records[edge.source], selected.records[edge.target]
    committed = catalogs["head"].records
    source_head, target_head = committed.get(edge.source), committed.get(edge.target)
    source_pending, target_pending = edge.source in pending_ids, edge.target in pending_ids
    blocked = edge_conflict(edge, catalogs, selected, known)
    if blocked:
        raise catalog.CatalogError(
            "known-conflict", f"{edge.path}:{edge.line}: {edge.source} {edge.kind} {edge.target}: "
            f"{blocked[0]}@{blocked[1]} is a caller-asserted known conflict", id=blocked[0],
            revision=blocked[1], source=edge.source, kind=edge.kind, target=edge.target,
            location=edge.path, line=edge.line, input_state=selected.state)
    if edge.pin is not None:
        prepared = target_pending and edge.pin == target.revision
        if edge.pin not in retained.revisions(edge.target) and not prepared:
            raise catalog.CatalogError(
                "revision-unavailable",
                f"{edge.path}:{edge.line}: {edge.source} {edge.kind} {edge.target}@{edge.pin}: "
                "no retained numbered state", source=edge.source, kind=edge.kind, target=edge.target,
                id=edge.target, location=edge.path, line=edge.line, input_state=selected.state)
    if target_head is None:
        comparison = "missing" if edge.pin is None else "no-committed-target"
    elif edge.pin is None:
        comparison = "missing"
    else:
        comparison = "match" if edge.pin == target_head.revision else "mismatch"
    if source_pending or target_pending:
        status, reason = "pending", "endpoint has uncommitted changes"
    elif edge.pin is None:
        status, reason = "unassessed", "no revision pin"
    elif comparison == "mismatch":
        status, reason = "stale", f"pin {edge.pin} differs from committed target revision {target_head.revision}"
    else:
        status, reason = "fresh", f"pin matches committed target revision {target_head.revision}"
    return {"source": edge.source, "target": edge.target, "kind": edge.kind, "pin": edge.pin,
            "reviewable": True, "source_revision": source.revision, "target_revision": target.revision,
            "source_committed_revision": source_head.revision if source_head else None,
            "target_committed_revision": target_head.revision if target_head else None,
            "source_lifecycle": source.lifecycle, "target_lifecycle": target.lifecycle,
            "source_pending": source_pending, "target_pending": target_pending,
            "status": status, "comparison": comparison, "reason": reason}


def freshness(args, catalogs, pending_ids, retained, known):
    selected = catalogs[args.state]
    if args.id is not None and args.id not in selected.records:
        elsewhere = any(args.id in c.records for c in catalogs.values()) or retained.known(args.id)
        raise catalog.CatalogError("unknown-id", f"{args.id}: not in the {args.state} catalog"
                                   if elsewhere else f"{args.id}: unknown ID", id=args.id, input_state=args.state)
    edges = sorted((e for e in selected.edges if e.reviewable and (args.all or e.source == args.id)),
                   key=lambda e: (e.source, e.kind, e.target))
    entries = [freshness_entry(e, catalogs, selected, pending_ids, retained, known) for e in edges]
    return {"id": args.id,
            "dependencies": [e for e in entries if e["kind"] == "depends-on"],
            "addresses": [e for e in entries if e["kind"] == "addresses"]}


# Read-only D32 projections of the selected catalog: command -> scope.
PROJECTIONS = {"find": "find", "node": "node", "graph": "complete", "validate": "validate"}


def run(args, context):
    """Execute parsed arguments under the shared CLI operation lock."""
    root, head = context["root"], context["head"]
    context.update(root=root, head=head)
    if args.command in AUTHORING:
        return author(args, root, head)
    conflict_paths = tuple(cli.known_conflicts(args) or ())
    known = conflicts.load(conflict_paths)
    if args.command == "resolve":
        ident, revision = history.parse_reference(args.reference)
    before, _, catalogs, pending_ids = capture.read_capture(root, head, known.entries)
    current_ids = set().union(*(c.records for c in catalogs.values()))
    if args.command == "current":
        result = cli.envelope(root, head, args.state, "current", "read", pending_ids)
        result.update(current(args, catalogs, pending_ids, known))
    elif args.command in PROJECTIONS:
        selected = catalogs[args.state]
        result = cli.envelope(root, head, args.state, PROJECTIONS[args.command], "read", pending_ids,
                              selected.diagnostics if args.command in ("graph", "validate") else ())
        if args.command == "find":
            result.update(graph.find(selected, catalogs, pending_ids, args.query, args.id))
        elif args.command == "node":
            result.update(graph.neighbourhood(selected, catalogs, pending_ids, args.id, args.content))
            result["diagnostics"] = [d for d in selected.diagnostics if d["source"] == args.id]
        elif args.command == "graph":
            result.update(graph.graph(selected, catalogs, pending_ids))
        else:
            result.update(graph.validate(selected))
    elif args.command == "status":
        retained = history.load(root, head, before["refs"])
        result = cli.envelope(root, head, args.state, "relationship-freshness", "read", pending_ids,
                              [d for d in catalogs[args.state].diagnostics
                               if args.all or d["source"] == args.id])
        result.update(freshness(args, catalogs, pending_ids, retained, known))
    else:
        retained = history.load(root, head, before["refs"])
        result = cli.envelope(root, head, "retained", args.command, "read", pending_ids)
        if args.command == "resolve":
            if known.blocked(ident, revision):
                raise conflicts.error(ident, revision, input_state="retained")
            occurrences = history.resolve(retained, ident, revision, args.commit, args.content, current_ids)
            result.update(id=ident, revision=revision, selector_commit=args.commit, occurrences=occurrences)
        else:
            occurrences, pre = history.history_of(retained, args.id, args.content, current_ids)
            for number in sorted({o["revision"] for o in occurrences}):
                if known.blocked(args.id, number):
                    raise conflicts.error(args.id, number, input_state="retained")
            result.update(id=args.id, occurrences=occurrences, pre_numbering_commits=pre)
    capture.recheck(root, before)
    return result


def pin_request(args, root, head, paths):
    arguments = authoring.pin_arguments(args.source, args.kind, args.target, args.revision,
                                        args.source_classification, args.prepared_revision)
    return authoring.pin_proposal(root, head, arguments, paths)


def revision_request(args, root, head, paths):
    arguments = authoring.revision_arguments(args.id, args.material, args.reason, args.prepared_revision)
    return authoring.revision_proposal(root, head, arguments, paths)


def init_request(args, root, head, paths):
    return authoring.init_proposal(root, head, authoring.init_arguments(args.id, args.path), paths)


AUTHORING = {"pin": pin_request, "revision": revision_request, "init-marker": init_request}


def author(args, root, head):
    """Preview or publish current explicit inputs under the shared operation lock."""
    paths = cli.known_conflicts(args) or []
    return cli.proposal_result(root, head, args.command,
                               lambda: AUTHORING[args.command](args, root, head, paths),
                               apply=args.apply)


def main(argv=None):
    argv = sys.argv[1:] if argv is None else argv
    return cli.main(arguments, run, __doc__, argv)


if __name__ == "__main__":
    sys.exit(main())
