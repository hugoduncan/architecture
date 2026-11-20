"""Guarded Systura authoring proposals (Python 3.10+, task 012 S4, plan/authoring.md).

Each `*_proposal` is a pure-ish compute step for `systura_publish`: it captures
the complete manifest, validates the explicit caller judgment against HEAD,
index, working and retained history, and returns a named `publish.Proposal`
with publication inputs, pending IDs and proposed-catalog diagnostics. Nothing here
writes. The caller uses `systura_cli.proposal_result` for preview or direct apply.
Direct apply calls `systura_publish.apply_proposal`, which recomputes and checks
the invocation-local proposal before publication; no saved preview is an input.
No tool proves the caller's semantic judgment.
"""

try:
    from . import systura_capture as capture
    from . import systura_catalog as catalog
    from . import systura_conflicts as conflicts
    from . import systura_history as history
    from . import systura_publish as publish
except ImportError:
    import systura_capture as capture
    import systura_catalog as catalog
    import systura_conflicts as conflicts
    import systura_history as history
    import systura_publish as publish

PIN_KINDS = ("depends-on", "addresses")
CLASSIFICATIONS = ("non-material", "prepared-material", "new")
LABEL = {kind: label for label, kind in catalog.LABELS.items()}


def invalid_pin(reason, message, **detail):
    return catalog.CatalogError("invalid-pin", message, reason=reason, input_state="working", **detail)


def pin_arguments(source, kind, target, revision, classification, prepared=None):
    """Request `arguments` object (plan/publication.md naming)."""
    arguments = {"source": source, "kind": kind, "target": target, "revision": revision,
                 "affirm-reconciled": True, "source-classification": classification}
    if prepared is not None:
        arguments["prepared-revision"] = prepared
    return arguments


def allocation(ident, retained, catalogs):
    numbers = lambda state: sorted({catalogs[state].records[ident].revision}
                                   if ident in catalogs[state].records else [])
    return {"id": ident, "retained": sorted(retained.revisions(ident)),
            "index": numbers("index"), "working": numbers("working")}


def pinned_line(edge, revision):
    return f"- {LABEL[edge.kind]}: [{edge.target}@{revision} — {edge.title}]({edge.link})"


def check_target(edge, revision, catalogs, retained, known):
    target = edge.target
    where = dict(source=edge.source, kind=edge.kind, target=target, id=target,
                 location=edge.path, line=edge.line)
    committed = catalogs["head"].records.get(target)
    if committed is None or committed.revision != revision:
        raise invalid_pin("target-revision", f"{target}: --revision {revision} is not the committed "
                          f"current revision ({committed.revision if committed else 'none'})", **where)
    for state in ("index", "working"):
        record = catalogs[state].records.get(target)
        if record is None or record.key() != committed.key():
            raise invalid_pin("target-pending", f"{target}: target has pending {state} changes", **where)
    if revision not in retained.revisions(target):
        raise invalid_pin("target-provenance", f"{target}@{revision}: no retained numbered state", **where)
    for number in (revision, edge.pin):
        if number is not None and known.blocked(target, number):
            raise conflicts.error(target, number, input_state="working")


def check_source(edge, classification, prepared, catalogs, retained, known):
    ident = edge.source
    where = dict(source=ident, kind=edge.kind, target=edge.target, id=ident,
                 location=edge.path, line=edge.line)
    working = catalogs["working"].records[ident]
    committed = catalogs["head"].records.get(ident)
    staged = catalogs["index"].records.get(ident)
    retained_numbers = retained.revisions(ident)
    for record in (working, committed):
        if record is not None and known.blocked(ident, record.revision):
            raise conflicts.error(ident, record.revision, input_state="working")
    if classification == "new":
        if committed is not None or retained.known(ident) or working.revision != 1:
            raise invalid_pin("classification", f"{ident}: `new` requires an uncommitted source at "
                              "revision 1 with no retained identity", **where)
    elif committed is None:
        raise invalid_pin("classification", f"{ident}: source has no committed identity; "
                          "classify it as `new`", **where)
    elif classification == "non-material":
        if working.revision != committed.revision:
            raise catalog.CatalogError(
                "prepared-revision-required", f"{ident}: working revision {working.revision} differs from "
                f"committed {committed.revision}; classify as prepared-material", input_state="working", **where)
    else:
        if known.blocked(ident, prepared):
            raise conflicts.error(ident, prepared, input_state="working")
        problem = prepared_problem(ident, prepared, working, committed, staged, retained_numbers)
        if problem:
            raise invalid_pin("classification", problem, **where)


def pin_proposal(root, head, arguments, paths):
    """Compute a pin proposal from fresh inputs before preview or publication."""
    known = conflicts.load(paths)
    source, kind, target = arguments["source"], arguments["kind"], arguments["target"]
    revision = arguments["revision"]
    classification = arguments["source-classification"]
    initial, working, catalogs = capture.first_capture(root, head, known.entries)
    selected = catalogs["working"]
    for ident in (source, target):
        if ident not in selected.records:
            raise catalog.CatalogError("unknown-id", f"{ident}: not in the working catalog",
                                       id=ident, input_state="working")
    edge = next((e for e in selected.edges if (e.source, e.kind, e.target) == (source, kind, target)), None)
    if edge is None:
        raise invalid_pin("edge", f"{source} {kind} {target}: no such working relationship",
                          source=source, kind=kind, target=target, id=source)
    retained = history.load(root, head, refs=initial["refs"])
    check_target(edge, revision, catalogs, retained, known)
    check_source(edge, classification, arguments.get("prepared-revision"), catalogs, retained, known)
    lines = working.files[edge.path].decode("utf-8").splitlines(keepends=True)
    catalog.replace_line(lines, edge.line - 1, pinned_line(edge, revision))
    proposed = dict(working.files)
    proposed[edge.path] = "".join(lines).encode("utf-8")
    proposal = catalog.parse_catalog(catalog.Snapshot("working", proposed))
    before = {edge.path: working.files[edge.path]}
    after = {edge.path: proposed[edge.path]}
    allocations = [allocation(i, retained, catalogs) for i in sorted({source, target})]
    operation = {"name": "preview-pin", "arguments": arguments, "conflicts": paths}
    request = publish.bound_request(root, head, operation, initial, before, after,
                                    writes=(edge.path,), allocations=allocations,
                                    conflicts=known.entries)
    pending = capture.pending(catalogs)
    return publish.Proposal(request=request, before=before, after=after,
                            pending=pending, diagnostics=proposal.diagnostics)


# ---------------------------------------------------------------- revision markers

REASONS = ("continuing-requirement", "complete-unknown")


def invalid_revision(reason, message, **detail):
    return catalog.CatalogError("invalid-revision", message, reason=reason, input_state="working", **detail)


def revision_arguments(ident, material, reason=None, prepared=None):
    """Build explicit revision arguments."""
    arguments = {"id": ident}
    if material:
        arguments.update({"material": True, "reason": reason})
    else:
        arguments["non-material"] = True
    if prepared is not None:
        arguments["prepared-revision"] = prepared
    return arguments


def set_marker(text, number):
    """TEXT with its canonical marker (already validated by parse_catalog) set to NUMBER."""
    lines = text.splitlines(keepends=True)
    index = 1
    while not lines[index].strip():
        index += 1
    catalog.replace_line(lines, index, f"Revision: {number}")
    return "".join(lines)


def prepared_problem(ident, prepared, working, committed, staged, retained_numbers):
    """Why PREPARED is not a valid prepared-material allocation, or None."""
    allocated = max(retained_numbers | {committed.revision})
    if (working.revision != prepared or prepared <= allocated
            or (staged is not None and staged.revision > prepared)):
        return (f"{ident}: --prepared-revision {prepared} must equal the working marker "
                f"({working.revision}), exceed every retained allocation ({allocated}) "
                "and not be below the staged marker")
    return None


def revision_target(ident, arguments, catalogs, retained, known):
    """Validate the explicit judgment; return the proposed working marker number."""
    working = catalogs["working"].records[ident]
    committed = catalogs["head"].records.get(ident)
    staged = catalogs["index"].records.get(ident)
    where = dict(id=ident, location=working.path)
    blocked = known.revisions(ident)
    if blocked:  # allocation scope: ANY reported revision blocks, not just the chosen one
        raise conflicts.error(ident, blocked[0], input_state="working", location=working.path)
    if committed is None:
        raise invalid_revision("uncommitted", f"{ident}: no committed identity; new IDs use "
                               "init-marker or pinning rules, not revision advancement", **where)
    material = arguments.get("material", False)
    if material and arguments["reason"] == "continuing-requirement" and working.type != "requirements":
        raise invalid_revision("reason", f"{ident}: continuing-requirement applies only to requirements; "
                               "replace decisions/qualities with a new ID", **where)
    prepared = arguments.get("prepared-revision")
    retained_numbers = retained.revisions(ident)
    if prepared is None:
        if working.revision != committed.revision:
            raise catalog.CatalogError(
                "prepared-revision-required", f"{ident}: working revision {working.revision} differs from "
                f"committed {committed.revision}; pass --prepared-revision", input_state="working", **where)
        if not material:
            return committed.revision
        allocated = {*retained_numbers, committed.revision, working.revision}
        if staged is not None:
            allocated.add(staged.revision)
        return max(allocated) + 1
    problem = prepared_problem(ident, prepared, working, committed, staged, retained_numbers)
    if problem:
        raise invalid_revision("prepared", problem, **where)
    return prepared


def revision_proposal(root, head, arguments, paths):
    """Compute a revision proposal from fresh inputs before preview or publication."""
    known = conflicts.load(paths)
    ident = arguments["id"]
    initial, working, catalogs = capture.first_capture(root, head, known.entries)
    record = catalogs["working"].records.get(ident)
    if record is None:
        raise catalog.CatalogError("unknown-id", f"{ident}: not in the working catalog",
                                   id=ident, input_state="working")
    retained = history.load(root, head, refs=initial["refs"])
    number = revision_target(ident, arguments, catalogs, retained, known)
    proposed = dict(working.files)
    proposed[record.path] = set_marker(working.files[record.path].decode("utf-8"), number).encode("utf-8")
    proposal = catalog.parse_catalog(catalog.Snapshot("working", proposed))
    changed = proposed[record.path] != working.files[record.path]
    before = {record.path: working.files[record.path]} if changed else {}
    after = {record.path: proposed[record.path]} if changed else {}
    operation = {"name": "preview-revision", "arguments": arguments, "conflicts": paths}
    request = publish.bound_request(root, head, operation, initial, before, after,
                                    writes=(record.path,),
                                    allocations=[allocation(ident, retained, catalogs)],
                                    conflicts=known.entries)
    pending = capture.pending(catalogs)
    return publish.Proposal(request=request, before=before, after=after,
                            pending=pending, diagnostics=proposal.diagnostics)


# ---------------------------------------------------------------- bounded init

def invalid_init(reason, message, **detail):
    return catalog.CatalogError("invalid-init", message, reason=reason, input_state="working", **detail)


def init_arguments(ident, path):
    """Build explicit init-marker arguments."""
    return {"id": ident, "path": path}


def init_files(working, ident, path):
    """Proposed working files for a new ID: already-initialized no-op or prepared draft.

    An already initialized pending ID at revision 1 at PATH is an explicit no-op;
    any other marker fails. Otherwise the bounded preparation inserts
    `Revision: 1`, derives the type-index row and regenerates the relationship TSV.
    """
    where = dict(id=ident, location=path)
    try:
        parsed = catalog.parse_catalog(working)
    except catalog.CatalogError:
        parsed = None
    if parsed is not None and ident in parsed.records:
        record = parsed.records[ident]
        if record.path != path or record.revision != 1 or record.lifecycle != "active":
            raise invalid_init("marker", f"{ident}: already initialized as {record.path} revision "
                               f"{record.revision}; only a pending active revision-1 definition at "
                               f"{path} is a no-op", **where)
        return dict(working.files)
    proposed = catalog.prepare_init(working, ident, path)
    files = dict(proposed.files)
    files[catalog.RELATIONSHIP_INDEX] = catalog.parse_catalog(proposed).tsv()
    return files


def init_proposal(root, head, arguments, paths):
    """Compute an init-marker proposal from fresh inputs before preview or publication."""
    known = conflicts.load(paths)
    ident, path = arguments["id"], arguments["path"]
    where = dict(id=ident, location=path)
    blocked = known.revisions(ident)
    if blocked:  # init blocks ANY conflict for the selected ID
        raise conflicts.error(ident, blocked[0], input_state="working", location=path)
    initial, working, catalogs = capture.first_capture(root, head, known.entries, parse_working=False)
    if ident in catalogs["head"].records:
        raise invalid_init("committed", f"{ident}: already committed; init is new-ID only", **where)
    retained = history.load(root, head, refs=initial["refs"])
    if retained.known(ident):
        raise invalid_init("retained", f"{ident}: has retained history; init is not migration", **where)
    staged = catalogs["index"].records.get(ident)
    if staged is not None and (staged.revision != 1 or staged.path != path):
        raise invalid_init("staged", f"{ident}: staged definition must be omitted or revision 1 at "
                           f"{path}", **where)
    proposed = init_files(working, ident, path)
    proposal = catalog.parse_catalog(catalog.Snapshot("working", proposed))
    catalogs["working"] = proposal
    changed = sorted(p for p in proposed if proposed[p] != working.files.get(p))
    before = {p: working.files.get(p) for p in changed}
    after = {p: proposed[p] for p in changed}
    writes = (path, f"{catalog.DECISIONS_ROOT}/{catalog.definition_location(path)[1]}-index.tsv", catalog.RELATIONSHIP_INDEX)
    operation = {"name": "preview-init-marker", "arguments": arguments, "conflicts": paths}
    request = publish.bound_request(root, head, operation, initial, before, after,
                                    writes=writes,
                                    allocations=[allocation(ident, retained, catalogs)],
                                    conflicts=known.entries)
    pending = catalog.pending(catalogs["head"], catalogs["index"], proposal)
    return publish.Proposal(request=request, before=before, after=after,
                            pending=pending, diagnostics=proposal.diagnostics)
