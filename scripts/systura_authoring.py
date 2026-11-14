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
