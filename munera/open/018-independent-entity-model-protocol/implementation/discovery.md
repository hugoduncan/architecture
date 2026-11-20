# EM-D19 — Scoped read-only discovery

2026-11-19: The user adopted and authorized committing the discovery contract.
Recorded EM-D19 at revision 1: list/find models, list/find entities, read entity,
and incoming/outgoing relationship discovery. Require explicit repository/state,
model-local scope, literal case-sensitive search, deterministic index order,
source-owned assertion content, and explicit errors for invalid catalogs. Historical
reads use exact EM-D8 occurrences. No silent repair, graph/query-language requirement,
or inference of semantic approval is introduced.

Updated design, cases, project decisions, steps, family guidance, and orientation.
EM-D18 receives navigation to EM-D19 and retains revision 1. EM-D19 adds unassessed
Addresses links to EM-R2 and EM-R3; no existing pin changes. No discovery service,
parser, store, or software component is implemented by these operation semantics.

Catalog validation and regenerated relationship-index checks pass: 178 records,
441 edges, and 153 incomplete pins. Local Markdown targets and whitespace checks
pass. Cases cover lifecycle scope, exact/search misses, literal case sensitivity,
state coherence, historical occurrences, incoming direction, source prose, invalid
catalogs, and read-only behavior. These are design checks, not implemented operation
conformance or complete requirement satisfaction.

Maintenance rules will be proposed after this commit, as requested. They are not
selected by this discovery decision.
