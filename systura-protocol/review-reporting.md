# Relationship freshness reports

Read authored definitions, not the logical-edge index, for target pins. Validate the
current/staged/working catalogs and relationship structure. Include active and retired
sources and targets. An unavailable or invalid identity is not a successful empty report.

## Status derivation

Report each Depends on and Addresses edge with source ID, relation, target ID, pin
(or null), current target revision, source revision, both lifecycle states, and pending
flags. Resolve a present pin against retained history before claiming freshness.

1. Malformed identity/pin/catalog, unavailable target revision/history, or known material
   identity conflict: error with affected edge and reason; never report it fresh.
2. Either endpoint pending: `pending`. Show pin comparison separately if available,
   but do not claim durable freshness for the edge.
3. No pin: `unassessed`.
4. Pin differs from the current target revision: `stale` (needs local review).
5. Matching validated pin: `fresh`.

Any nonmatching valid pin is stale, even if numerically higher than the current marker.
Do not use max-number selection or require every historical pin to match today's marker.
Fresh means target-revision agreement only. It is not `reviewed`, `approved`, `valid`,
or `appropriate`, and does not establish that source-originated edits were reviewed.
Known adverse/unresolved prose must still be read; reports do not automatically interpret
free-form judgments. Never use fresh status to clear a known adverse judgment.

## Output and interpretation

Return structured results identifying scope as `relationship-freshness`, captured HEAD,
pending IDs, and separate dependency and Addresses entries with the fields above.
Return errors explicitly, not as fresh entries or silently omitted edges. No overall
approval/clean verdict, event counts, review tips, or ledger durability fields are required.

If exposed as a command, report exits 0 for a successfully computed report, including
stale/unassessed/pending edges, and 2 for validation/retrieval/operational errors. Exit 0
is not a review gate. A structural relationship check is separately specified in
[relationships](relationships.md); it does not establish freshness or approval.

Optional dependency investigation paths must avoid cycles and be labelled possible
investigation scope. They must not change downstream edge statuses without direct pin
mismatches or pending changes. Addresses has no transitive propagation. Retired-source
blocking in a combined governance verdict is unspecified; show lifecycle without
inventing such a verdict. Use Git exact-state history for removed relationships and
previous bases; no mandatory removed-edge ledger is introduced.
