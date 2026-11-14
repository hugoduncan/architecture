#!/usr/bin/env python3
"""Read Systura numbered revisions and retained history (Python 3.10+).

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
  preview-pin SRC KIND TARGET --revision N --affirm-reconciled
      --source-classification non-material|prepared-material|new [--prepared-revision N]
                                           preview pinning one depends-on/addresses edge
  apply-pin --preview FILE --token TOK     publish a saved pin preview (shared lock/journal)
  preview-revision ID (--material --reason continuing-requirement|complete-unknown
      | --non-material) [--prepared-revision N]
                                           preview the working revision marker
  apply-revision --preview FILE --token TOK
                                           publish a saved revision preview
  preview-init-marker ID --path PATH       preview bounded new-definition initialization
                                           at revision 1 (index row + relationship TSV)
  init-marker --preview FILE --token TOK   publish a saved init preview

Global options precede COMMAND: --root ROOT (worktree top level, default cwd),
--known-conflict FILE (repeatable systura-conflicts/1 caller assertions; matching
ID@N identities fail `known-conflict`, exit 2).
Output is one JSON object on stdout; success exits 0, every error exits 2.

Former event commands (`assess`, `check`, `report`, argument-less `history`)
and SHA references are rejected as usage errors; historical assessment JSON is
never read or written.
"""

import json
import os
import subprocess
import sys

try:
    from . import systura_authoring as authoring
    from . import systura_catalog as catalog
    from . import systura_cli as cli
    from . import systura_conflicts as conflicts
    from . import systura_graph as graph
    from . import systura_history as history
    from . import systura_publish as publish
except ImportError:
    import systura_authoring as authoring
    import systura_conflicts as conflicts
    import systura_catalog as catalog
    import systura_cli as cli
    import systura_graph as graph
    import systura_history as history
    import systura_publish as publish

def arguments(argv):
    parser = cli.parser("systura_review.py", __doc__)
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
    pin = commands.add_parser("preview-pin")
    pin.add_argument("source")
    pin.add_argument("kind", choices=authoring.PIN_KINDS)
    pin.add_argument("target")
    pin.add_argument("--revision", type=positive, required=True)
    pin.add_argument("--affirm-reconciled", action="store_true")
    pin.add_argument("--source-classification", choices=authoring.CLASSIFICATIONS, required=True)
    pin.add_argument("--prepared-revision", type=positive)
    apply_pin = commands.add_parser("apply-pin")
    apply_pin.add_argument("--preview", required=True)
    apply_pin.add_argument("--token", required=True)
    revision = commands.add_parser("preview-revision")
    revision.add_argument("id")
    judgment = revision.add_mutually_exclusive_group(required=True)
    judgment.add_argument("--material", action="store_true")
    judgment.add_argument("--non-material", action="store_true")
    revision.add_argument("--reason", choices=authoring.REASONS)
    revision.add_argument("--prepared-revision", type=positive)
    apply_revision = commands.add_parser("apply-revision")
    apply_revision.add_argument("--preview", required=True)
    apply_revision.add_argument("--token", required=True)
    init = commands.add_parser("preview-init-marker")
    init.add_argument("id")
    init.add_argument("--path", required=True)
    apply_init = commands.add_parser("init-marker")
    apply_init.add_argument("--preview", required=True)
    apply_init.add_argument("--token", required=True)
    args = parser.parse_args(argv)
    if args.command == "preview-revision" and (args.reason is None) == args.material:
        raise cli.Usage("--reason is required exactly with --material")
    if args.command == "preview-pin":
        if not args.affirm_reconciled:
            raise cli.Usage("preview-pin requires --affirm-reconciled")
        if (args.prepared_revision is None) != (args.source_classification != "prepared-material"):
            raise cli.Usage("--prepared-revision is required exactly for --source-classification prepared-material")
    if args.command == "status" and (args.id is None) == (not args.all):
        raise cli.Usage("status requires exactly one of ID or --all")
    return args


def positive(value):
    if catalog.POSITIVE.fullmatch(value) is None:
        raise cli.Usage(f"{value!r}: expected a positive decimal revision without leading zeroes")
    return int(value)


# ---------------------------------------------------------------- current context

def current_context(root, head):
    """Validate HEAD, index and working catalogs (in that order) independently."""
    snapshots = {"head": catalog.commit_snapshot(root, head),
                 "index": catalog.index_snapshot(root),
                 "working": catalog.working_snapshot(root)}
    catalogs = {state: catalog.parse_catalog(snapshot) for state, snapshot in snapshots.items()}
    return snapshots, catalogs


def fingerprint(root, working, conflict_paths=()):
    """Inputs rechecked before success; any movement is a capture race.

    Covers HEAD (raw symbolic target and commit), retained roots, raw index and
    split-index backing files, staged entries, shallow/graft configuration,
    known-conflict bytes and the working capture (exact bytes, symlinks, and
    the lstat/listing inventory recorded by `catalog.working_snapshot`).
    """
    def git_path(name):
        return os.path.join(root, catalog.git(root, "rev-parse", "--git-path", name).decode().strip())

    def raw(path):
        try:
            with open(path, "rb") as handle:
                return handle.read()
        except (FileNotFoundError, NotADirectoryError):
            return None

    git_dir = os.path.dirname(git_path("index"))
    backing = tuple(sorted((name, raw(os.path.join(git_dir, name)))
                           for name in os.listdir(git_dir) if name.startswith("sharedindex.")))
    head = catalog.git(root, "rev-parse", "--verify", "HEAD^{commit}").decode().strip()
    return {"symbolic-head": raw(git_path("HEAD")), "head": head,
            "roots": history.retained_roots(root, head),
            "index": raw(git_path("index")), "backing": backing,
            "staged": catalog.git(root, "ls-files", "-s", "-z"),
            "shallow": raw(git_path("shallow")), "grafts": raw(git_path("info/grafts")),
            "conflicts": tuple((path, raw(path)) for path in conflict_paths),
            "working": (working.files, working.symlinks, working.inventory)}


CAPTURE_HOOK = "SYSTURA_CAPTURE_HOOK"


def capture_boundary(root):
    """Deterministic test coordination point between projection and recheck.

    When SYSTURA_CAPTURE_HOOK names an executable it runs (cwd ROOT) and may
    mutate the repository; read commands must then fail `capture-race`.
    """
    hook = os.environ.get(CAPTURE_HOOK)
    if hook:
        subprocess.run([hook], cwd=root, check=True)


def recheck(root, before, captured, conflict_paths=()):
    capture_boundary(root)
    after = fingerprint(root, catalog.working_snapshot(root), conflict_paths)
    working = (captured.files, captured.symlinks, captured.inventory)
    if after != before or working != before["working"]:
        raise catalog.CatalogError("capture-race", "repository inputs changed during capture; re-run")


node = graph.node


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
        result["node"] = node(selected, catalogs, pending_ids)
    elif args.state == "working":
        raise catalog.CatalogError("unknown-id", f"{ident}: not in the working catalog",
                                   id=ident, input_state="working")
    else:
        state = "working" if ident in catalogs["working"].records else "index"
        result["pending_record"] = node(catalogs[state].records[ident], catalogs, pending_ids) | {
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
        retained_numbers = {o["revision"] for o in retained.occurrences(edge.target)}
        prepared = target_pending and edge.pin == target.revision
        if edge.pin not in retained_numbers and not prepared:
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


def run(argv, context):
    args = arguments(argv)
    root, head = catalog.repository(args.root)
    context.update(root=root, head=head)
    if args.command in AUTHORING:
        return author(args, root, head)
    conflict_paths = tuple(cli.known_conflicts(args) or ())
    known = conflicts.load(conflict_paths)
    if args.command == "resolve":
        ident, revision = history.parse_reference(args.reference)
    before = fingerprint(root, catalog.working_snapshot(root), conflict_paths)
    if before["head"] != head:
        raise catalog.CatalogError("capture-race", "HEAD moved during capture; re-run")
    snapshots, catalogs = current_context(root, head)
    pending_ids = catalog.pending(catalogs["head"], catalogs["index"], catalogs["working"])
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
        retained = history.load(root, head)
        result = cli.envelope(root, head, args.state, "relationship-freshness", "read", pending_ids,
                              [d for d in catalogs[args.state].diagnostics
                               if args.all or d["source"] == args.id])
        result.update(freshness(args, catalogs, pending_ids, retained, known))
    else:
        retained = history.load(root, head)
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
    recheck(root, before, snapshots["working"], conflict_paths)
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


# scope -> (preview command, preview builder from args, proposal from saved arguments)
FAMILIES = {"pin": ("preview-pin", pin_request, authoring.pin_proposal),
            "revision": ("preview-revision", revision_request, authoring.revision_proposal),
            "init-marker": ("preview-init-marker", init_request, authoring.init_proposal)}
# init has no `apply-` prefix: `init-marker` is its explicit write (plan/cli.md).
AUTHORING = {"preview-pin": "pin", "apply-pin": "pin",
             "preview-revision": "revision", "apply-revision": "revision",
             "preview-init-marker": "init-marker", "init-marker": "init-marker"}


def author(args, root, head):
    """Explicit preview/apply authoring through the shared publisher (plan/authoring.md)."""
    scope = AUTHORING[args.command]
    name, preview, proposal_of = FAMILIES[scope]
    paths = cli.known_conflicts(args)
    if args.command == name:
        req, before, after, proposal, pending = preview(args, root, head, paths or [])
        result = cli.envelope(root, head, "working", scope, "preview", pending, proposal.diagnostics)
        result.update(publish.presentation(req, before, after, False))
        return result
    saved = publish.load_preview(args.preview, args.token)["operation"]
    if saved["name"] != name:
        raise catalog.CatalogError("stale-preview", f"saved preview is not a {scope} preview", reason="operation")
    operation = {**saved, "conflicts": paths}

    def fresh(paths):
        return proposal_of(root, head, saved["arguments"], paths)[:3]

    req, before, after = publish.apply(root, args.preview, args.token, operation, fresh)
    snapshots, catalogs = current_context(root, head)
    pending_ids = catalog.pending(catalogs["head"], catalogs["index"], catalogs["working"])
    result = cli.envelope(root, head, "working", scope, "write", pending_ids, catalogs["working"].diagnostics)
    result.update(publish.presentation(req, before, after, True))
    return result


def main(argv=None):
    argv = sys.argv[1:] if argv is None else argv
    return cli.main(run, __doc__, argv)


if __name__ == "__main__":
    sys.exit(main())
