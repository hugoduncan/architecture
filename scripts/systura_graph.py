"""Discovery and complete graph projections over captured catalogs (Python 3.10+, D32).

Pure functions over already-validated `systura_catalog.Catalog` values: no
parsing, filesystem access or writes. The selected catalog supplies every node
and edge; the other captured catalogs supply only committed/pending metadata.
"""

try:
    from . import systura_catalog as catalog
except ImportError:
    import systura_catalog as catalog


REVIEWABLE_KINDS = sorted(catalog.REVIEWABLE)


def node(record, catalogs, pending_ids):
    """Node schema (plan/results.md): selected record plus HEAD-only committed fields."""
    committed = catalogs["head"].records.get(record.id)
    key = lambda r: r and r.key()
    states = [s for s in ("index", "working")
              if key(catalogs[s].records.get(record.id)) != key(committed)]
    return {"id": record.id, "entity": record.entity, "type": record.type, "title": record.title,
            "revision": record.revision, "lifecycle": record.lifecycle, "location": record.path,
            "committed_revision": committed.revision if committed else None,
            "committed_reference": f"{record.id}@{committed.revision}" if committed else None,
            "pending": record.id in pending_ids,
            "pending_states": states}


def edge(item):
    return {"source": item.source, "target": item.target, "kind": item.kind,
            "pin": item.pin, "reviewable": item.reviewable}


def nodes(selected, catalogs, pending_ids):
    return [node(selected.records[i], catalogs, pending_ids) for i in sorted(selected.records)]


def edges(selected, keep=lambda e: True):
    return [edge(e) for e in sorted(selected.edges, key=lambda e: (e.source, e.kind, e.target)) if keep(e)]


def require(selected, ident):
    """Selected record for ID; a missing selected ID fails (never a null node)."""
    if ident not in selected.records:
        raise catalog.CatalogError("unknown-id", f"{ident}: not in the {selected.state} catalog",
                                   id=ident, input_state=selected.state)
    return selected.records[ident]


def find(selected, catalogs, pending_ids, query, exact):
    """Exact-ID lookup or literal casefolded title-substring search."""
    if exact:
        results = [node(require(selected, query), catalogs, pending_ids)]
    else:
        needle = query.casefold()
        results = [n for n in nodes(selected, catalogs, pending_ids) if needle in n["title"].casefold()]
    return {"query": query, "match": "id" if exact else "title-substring", "results": results}


def neighbourhood(selected, catalogs, pending_ids, ident, content):
    """Selected node, declared incoming/outgoing edges, optional exact definition text."""
    record = require(selected, ident)
    result = {"node": node(record, catalogs, pending_ids),
              "incoming": edges(selected, lambda e: e.target == ident),
              "outgoing": edges(selected, lambda e: e.source == ident)}
    if content:
        result["content"] = record.body.decode("utf-8")
    return result


def graph(selected, catalogs, pending_ids):
    return {"nodes": nodes(selected, catalogs, pending_ids), "edges": edges(selected),
            "reviewable_kinds": REVIEWABLE_KINDS}


def validate(selected):
    return {"node_count": len(selected.records), "edge_count": len(selected.edges),
            "reviewable_count": sum(1 for e in selected.edges if e.reviewable),
            "incomplete_count": len(selected.diagnostics)}
