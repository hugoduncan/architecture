# Product-to-task allocation

Product requirements remain owned by `systura-cli`; task 012 owns implementation
obligations. The committed product basis is `70ca6a6`, with CLI-R1–CLI-R15 at revision 1.
The following Refines links assert concrete contributions, not proof of complete
product satisfaction. General D21–D24 and D31 constrain implementation independently.

| Product requirement | Task obligation | Allocation |
|---|---|---|
| CLI-R8 — selection/neighbors | R26 | Exact ID, literal case-insensitive title search, content and directed typed adjacency |
| CLI-R9 — retained history | R20 | Numbered occurrences, explicit exact commit, historical paths, unavailable-state errors |
| CLI-R10 — validation/indexes | R19 | Numbered/pinned grammar plus requirement-only Refines and cycle checks |
| CLI-R11 — safe changes | R22 | Explicit judgment, captured-input preview/apply, serialization and recovery |
| CLI-R12 — navigation/lifecycle | R23 | Pin-preserving repair, distinct lifecycle revisions, no automatic redirects |
| CLI-R13 — review bases | R21, R22 | Direct status projection plus caller-authorized edge reconciliation |
| CLI-R14 — result contracts | R24 | Help, structured outputs/errors, repository/state/scope and breaking interfaces |
| CLI-R15 — graph dataset | R27 | Complete coherent node/edge export including isolated/retired records and Refines |

R25 supplies cross-cutting verification evidence, not a fabricated Refines assertion to
an operational goal. CLI-R1–CLI-R7 are the higher-level outcomes; their lower-level
children are partial contributions, not an exhaustive decomposition. No product
requirement is moved into or replaced by this task.

## Bounded reconciliation

Added discovery and graph data are read-only projections, not a new service or authority.
D32 selects JSON from a captured validated catalog, HEAD default or explicit working
state, with deterministic ordering and explicit pending metadata. No filters, staged
or arbitrary-historical graph export, layout, viewer, subscription, pagination, semantic
search, inferred edges, write-back, or new persistent graph store. The complete-export
case satisfies this task allocation; optional filtered-output rules are not exercised
because filtering is not offered. Historical proposition retrieval remains R20's domain.

Refines is a sixth authored kind, unpinned and requirement-only; detect cycles only in
that subgraph. Do not conflate dependency cycles with illegal refinement cycles, or
convert refinement into freshness/approval. Existing graph/index contracts retain their
logical identity projection; consumers preserve kind and direction.

## Materiality and decision review

- R19@2 adds Refines validation; R24@2 adds discovery/export and their interface scope;
  R25@2 adds corresponding independent-consumer acceptance obligations.
- R20–R23 retain revision 1: added Refines traceability explains existing meaning, not
  new behavior. Their criteria still apply. R26/R27 are new revision-1 requirements.
- D25's shared catalog, D26's retained-history strategy, D28's publication mechanism,
  and D29's judgment boundary remain applicable. D27's existing query/write roles
  remain; D32 adds complementary read projections rather than silently replacing it.
  D30's real-Git strategy applies to added scenarios without selecting a new mechanism.
- D32's D25/D27 dependencies were inspected for compatibility but remain unpinned
  because those definitions have pending explanatory edits. D31@1 is committed and
  non-pending and is pinned. Non-material context edits do not imply durable freshness.
- Existing task Addresses assertions remain unpinned/unassessed. Applicable design
  reasoning is not a substitute for publishing a review basis; changed/new targets
  must be committed and non-pending before explicit pin reconciliation.

No protocol changes, live-model approval, parser implementation, or test execution
results are claimed. Freeze query/JSON fields, capture semantics, preview-token/conflict
inputs and historical-adoption detection in the execution plan before coding. Preserve
preexisting unresolved/adverse edges rather than treating completion as their approval.
