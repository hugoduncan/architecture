# EM-D8 — Retrieval design

2026-11-19: The user adopted the recommendation to match Decisions retrieval
mechanics at whole-model scope. Recorded EM-D8 at revision 1 and updated design,
examples, project decisions, steps, and orientation. Incomplete relevant history
fails explicitly; exact retrieval is a resolve mode, not a separate operation.
Reference syntax, storage, and replica reconciliation remain open.

Reviewed against the Decisions protocol's versioning and read-operation rules:
current-state validation, pending status, retained occurrences, exact commit matching,
historical catalogs, shallow/grafted history rejection, ignored replacement objects,
reachable retention, derived caches, read-only behavior, and structured errors agree.
Model context and optional entity selection are the scope-specific adaptations;
Decisions pins and freshness reports are not imported. This is design comparison,
not tool conformance or semantic approval of an Addresses link.

EM-D7 receives only a navigation update to the new decision and retains revision 1.
No existing pin changes. EM-D8 adds one unassessed Addresses link to EM-R3. Catalog
validation and relationship-index checks pass: 167 records, 420 edges, 132 incomplete
pins. Local Markdown targets and whitespace checks pass. Examples cover repeated
revision occurrences, exact selection, moves, absent entities, mismatches, missing
history, conflict reporting, pending state, retention, and retired reads.

Changes remain uncommitted. No protocol or tooling implementation is claimed.
