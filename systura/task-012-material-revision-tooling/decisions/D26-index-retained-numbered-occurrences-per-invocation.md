# D26 Index Retained Numbered Occurrences Per Invocation

Revision: 1

## Subject

Git retrieval strategy, exact provenance, and allocation discovery.

## Alternatives

- Continue first-parent latest-change lookup.
- Enumerate retained commit occurrences with per-invocation caches.
- Add a persistent revision database or snapshot store.

## Chosen alternative

Enumerate commits reachable from refs and HEAD, not only first-parent history. Cache
catalogs/content within one captured operation; use indexed paths at each commit.
Build an in-memory ID/number-to-occurrences projection and retained-allocation set.
Return all occurrences or groups retaining every commit identity; exact selection is
separate. Preserve same-number exact differences without declaring semantic equivalence.
Treat structurally unnumbered ancestry before a lineage's numbered adoption as outside
the numbered catalog, not a fallback identity source. Do not globally validate irrelevant
old relationship grammar as current pin syntax. Once a lineage has numbered records,
missing/malformed markers in a relevant numbered catalog are errors, not silently skipped
prehistory. Mixing new-numbered and old-unconverted definitions is not valid adoption.
No hard-coded repository SHA or migration adapter. Missing states and known caller-
reported material conflicts fail closed; unknown semantic conflicts remain a review duty.

## Rationale

Git already retains multiple exact states and the actual repository has pre-numbering ancestry. A bounded in-process projection avoids a second authority or premature persistent cache while supporting material identity independently of topology.

## Consequences

Enumeration can be expensive; measure runtime but do not invent a performance target. Refs must be recaptured for write validation. Tests must distinguish pre-adoption ancestry from damaged numbered history and histories rewritten without old SHAs.

These are task-012 implementation choices, not implemented behavior. Addresses links
to the new task requirements remain unpinned/unassessed until those target definitions
are committed and non-pending; the intended contribution is explicit, not approval.
Dependencies on committed general decisions are reconciled within this task's scope.

## Relationships

- Addresses: [R20 — Retrieve Material Revisions and Exact Historical Occurrences](../requirements/R20-retrieve-material-revisions-and-exact-historical-occurrences.md)
- Addresses: [R22 — Record Explicit Revision and Pin Judgments Safely](../requirements/R22-record-explicit-revision-and-pin-judgments-safely.md)
- Depends on: [D21@1 — Use Per-proposition Revision Numbers](../../systura/decisions/D21-use-per-proposition-revision-numbers.md)
