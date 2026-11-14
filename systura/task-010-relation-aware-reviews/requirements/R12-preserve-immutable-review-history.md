# R12 Preserve Immutable Review History

## Subject

Persistence and compatibility of mixed-schema review history.

## Required outcome or constraint

Read existing schema-1 events as dependency reviews without changing their bytes.
Write schema-2 events with explicit relation and D16's fields and outcomes. Preserve
full endpoint identities, append-only corrections, typed predecessor ordering,
conflict detection, atomic non-overwriting publication, cooperating-writer locking,
and unchanged retention across all HEAD ancestors including merge parents.

## Rationale/source

Task 010 operationalizes the selected D16 design (`D16@d493bf3`) for R10,
without changing its governing semantics. This is an implementation obligation
allocated to task 010, not a new general Systura protocol rule.

## Satisfaction criterion

- Schema-2 dependency review may supersede schema-1 dependency tips in the same stream.
- Schema-2 Addresses cannot supersede those tips; reject missing, cyclic, or cross-stream predecessors.
- Concurrent tips remain conflicting until explicitly superseded in their own stream.
- Rewritten/deleted committed events and merge-dropped evidence fail closed.
- Interrupted publication cannot overwrite a prior event; contention fails safely.
- Reading, reporting, and recording do not migrate old events or stage/commit anything.

## Relationships

- Depends on: [D16 — Provide Relation-aware Review Tooling](../../systura/decisions/archived/D16-provide-relation-aware-review-tooling.md)
- Related to: [R10 — Identify Decisions Needing Reconsideration](../../systura/requirements/R10-identify-decisions-needing-reconsideration.md)
