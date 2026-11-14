"""Guarded Systura authoring proposals (Python 3.10+, task 012 S4, plan/authoring.md).

Each `*_proposal` is a pure-ish compute step for `systura_publish`: it captures
the complete manifest, validates the explicit caller judgment against HEAD,
index, working and retained history, and returns (request, before, after,
working catalog, pending). Nothing here writes; publication is the caller's
`publish.apply` round trip. No tool proves the caller's semantic judgment.
"""

try:
    from . import systura_catalog as catalog
    from . import systura_conflicts as conflicts
    from . import systura_history as history
    from . import systura_publish as publish
except ImportError:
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
    return {"id": ident, "retained": sorted({o["revision"] for o in retained.occurrences(ident)}),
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
    if revision not in {o["revision"] for o in retained.occurrences(target)}:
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
    retained_numbers = {o["revision"] for o in retained.occurrences(ident)}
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
        allocated = max(retained_numbers | {committed.revision})
        if (working.revision != prepared or prepared <= allocated
                or (staged is not None and staged.revision > prepared)):
            raise invalid_pin("classification", f"{ident}: --prepared-revision {prepared} must equal the "
                              f"working marker ({working.revision}), exceed every retained allocation "
                              f"({allocated}) and not be below the staged marker", **where)


def pin_proposal(root, head, arguments, paths):
    """Compute a preview-pin proposal from fresh inputs; raises before any preview."""
    known = conflicts.load(paths)
    source, kind, target = arguments["source"], arguments["kind"], arguments["target"]
    revision = arguments["revision"]
    classification = arguments["source-classification"]
    manifest_inputs = dict(conflicts=known.entries)
    _, working = publish.capture(root, head, **manifest_inputs)
    catalogs = {"head": catalog.parse_catalog(catalog.commit_snapshot(root, head)),
                "index": catalog.parse_catalog(catalog.index_snapshot(root)),
                "working": catalog.parse_catalog(working)}
    selected = catalogs["working"]
    for ident in (source, target):
        if ident not in selected.records:
            raise catalog.CatalogError("unknown-id", f"{ident}: not in the working catalog",
                                       id=ident, input_state="working")
    edge = next((e for e in selected.edges if (e.source, e.kind, e.target) == (source, kind, target)), None)
    if edge is None:
        raise invalid_pin("edge", f"{source} {kind} {target}: no such working relationship",
                          source=source, kind=kind, target=target, id=source)
    retained = history.load(root, head)
    check_target(edge, revision, catalogs, retained, known)
    check_source(edge, classification, arguments.get("prepared-revision"), catalogs, retained, known)
    lines = working.files[edge.path].decode("utf-8").split("\n")
    lines[edge.line - 1] = pinned_line(edge, revision)
    proposed = dict(working.files)
    proposed[edge.path] = "\n".join(lines).encode("utf-8")
    proposal = catalog.parse_catalog(catalog.Snapshot("working", proposed))
    before = {edge.path: working.files[edge.path]}
    after = {edge.path: proposed[edge.path]}
    allocations = [allocation(i, retained, catalogs) for i in sorted({source, target})]
    manifest, recaptured = publish.capture(root, head, writes=(edge.path,), allocations=allocations,
                                           **manifest_inputs)
    if recaptured.files != working.files:
        raise catalog.CatalogError("capture-race", "working catalog changed during capture; re-run")
    operation = {"name": "preview-pin", "arguments": arguments, "conflicts": paths}
    request = publish.request(root, operation, manifest, before, after)
    pending = catalog.pending(catalogs["head"], catalogs["index"], selected)
    return request, before, after, proposal, pending


# ---------------------------------------------------------------- revision markers

REASONS = ("continuing-requirement", "complete-unknown")


def invalid_revision(reason, message, **detail):
    return catalog.CatalogError("invalid-revision", message, reason=reason, input_state="working", **detail)


def revision_arguments(ident, material, reason=None, prepared=None):
    """Request `arguments` for preview-revision (plan/publication.md naming)."""
    arguments = {"id": ident}
    if material:
        arguments.update({"material": True, "reason": reason})
    else:
        arguments["non-material"] = True
    if prepared is not None:
        arguments["prepared-revision"] = prepared
    return arguments


def marker_index(lines):
    """Line index of the canonical marker (already validated by parse_catalog)."""
    index = 1
    while not lines[index].strip():
        index += 1
    return index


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
                               "preview-init-marker or pinning rules, not revision advancement", **where)
    material = arguments.get("material", False)
    if material and arguments["reason"] == "continuing-requirement" and working.type != "requirements":
        raise invalid_revision("reason", f"{ident}: continuing-requirement applies only to requirements; "
                               "replace decisions/qualities with a new ID", **where)
    prepared = arguments.get("prepared-revision")
    retained_numbers = {o["revision"] for o in retained.occurrences(ident)}
    if prepared is None:
        if working.revision != committed.revision:
            raise catalog.CatalogError(
                "prepared-revision-required", f"{ident}: working revision {working.revision} differs from "
                f"committed {committed.revision}; pass --prepared-revision", input_state="working", **where)
        if not material:
            return committed.revision
        allocated = retained_numbers | {committed.revision, working.revision}
        if staged is not None:
            allocated.add(staged.revision)
        return max(allocated) + 1
    allocated = max(retained_numbers | {committed.revision})
    if (working.revision != prepared or prepared <= allocated
            or (staged is not None and staged.revision > prepared)):
        raise invalid_revision("prepared", f"{ident}: --prepared-revision {prepared} must equal the working "
                               f"marker ({working.revision}), exceed every retained allocation "
                               f"({allocated}) and not be below the staged marker", **where)
    return prepared


def revision_proposal(root, head, arguments, paths):
    """Compute a preview-revision proposal from fresh inputs; raises before any preview."""
    known = conflicts.load(paths)
    ident = arguments["id"]
    _, working = publish.capture(root, head, conflicts=known.entries)
    catalogs = {"head": catalog.parse_catalog(catalog.commit_snapshot(root, head)),
                "index": catalog.parse_catalog(catalog.index_snapshot(root)),
                "working": catalog.parse_catalog(working)}
    record = catalogs["working"].records.get(ident)
    if record is None:
        raise catalog.CatalogError("unknown-id", f"{ident}: not in the working catalog",
                                   id=ident, input_state="working")
    retained = history.load(root, head)
    number = revision_target(ident, arguments, catalogs, retained, known)
    lines = working.files[record.path].decode("utf-8").split("\n")
    lines[marker_index(lines)] = f"Revision: {number}"
    proposed = dict(working.files)
    proposed[record.path] = "\n".join(lines).encode("utf-8")
    proposal = catalog.parse_catalog(catalog.Snapshot("working", proposed))
    changed = proposed[record.path] != working.files[record.path]
    before = {record.path: working.files[record.path]} if changed else {}
    after = {record.path: proposed[record.path]} if changed else {}
    manifest, recaptured = publish.capture(root, head, writes=(record.path,),
                                           allocations=[allocation(ident, retained, catalogs)],
                                           conflicts=known.entries)
    if recaptured.files != working.files:
        raise catalog.CatalogError("capture-race", "working catalog changed during capture; re-run")
    operation = {"name": "preview-revision", "arguments": arguments, "conflicts": paths}
    request = publish.request(root, operation, manifest, before, after)
    pending = catalog.pending(catalogs["head"], catalogs["index"], catalogs["working"])
    return request, before, after, proposal, pending


# ---------------------------------------------------------------- bounded init

def invalid_init(reason, message, **detail):
    return catalog.CatalogError("invalid-init", message, reason=reason, input_state="working", **detail)


def init_arguments(ident, path):
    """Request `arguments` for preview-init-marker (plan/publication.md naming)."""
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
    """Compute a preview-init-marker proposal from fresh inputs; raises before any preview."""
    known = conflicts.load(paths)
    ident, path = arguments["id"], arguments["path"]
    where = dict(id=ident, location=path)
    blocked = known.revisions(ident)
    if blocked:  # init blocks ANY conflict for the selected ID
        raise conflicts.error(ident, blocked[0], input_state="working", location=path)
    _, working = publish.capture(root, head, conflicts=known.entries)
    catalogs = {"head": catalog.parse_catalog(catalog.commit_snapshot(root, head)),
                "index": catalog.parse_catalog(catalog.index_snapshot(root))}
    if ident in catalogs["head"].records:
        raise invalid_init("committed", f"{ident}: already committed; init is new-ID only", **where)
    retained = history.load(root, head)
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
    writes = (path, f"systura/{catalog.definition_location(path)[1]}-index.tsv", catalog.RELATIONSHIP_INDEX)
    manifest, recaptured = publish.capture(root, head, writes=writes,
                                           allocations=[allocation(ident, retained, catalogs)],
                                           conflicts=known.entries)
    if recaptured.files != working.files:
        raise catalog.CatalogError("capture-race", "working catalog changed during capture; re-run")
    operation = {"name": "preview-init-marker", "arguments": arguments, "conflicts": paths}
    request = publish.request(root, operation, manifest, before, after)
    pending = catalog.pending(catalogs["head"], catalogs["index"], proposal)
    return request, before, after, proposal, pending
