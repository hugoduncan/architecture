# R12 Preserve Immutable Review History

Revision: 1

## Subject

Persistence and compatibility of mixed-schema review history.

## Required outcome or constraint

Read existing schema-1 events as dependency reviews without changing their bytes.
Write schema-2 events with explicit relation and D16's fields and outcomes. Preserve
full endpoint identities, append-only corrections, typed predecessor ordering,
conflict detection, atomic non-overwriting publication, cooperating-writer locking,
and unchanged retention across all HEAD ancestors including merge parents.

## Rationale/source

Task 010 operationalizes the selected D16 design (D16 at Git commit `d493bf33810c2a7fa7dbdfccc39491dcdc1e5e0a`;
this predates numbered revisions) for R10,
without changing its governing semantics. This is an implementation obligation
allocated to task 010, not a new general Systura protocol rule.

## Satisfaction criterion

- Schema-2 dependency review may supersede schema-1 dependency tips in the same stream.
- Schema-2 Addresses cannot supersede those tips; reject missing, cyclic, or cross-stream predecessors.
- Concurrent tips remain conflicting until explicitly superseded in their own stream.
- Rewritten/deleted committed events and merge-dropped evidence fail closed.
- Interrupted publication cannot overwrite a prior event; contention fails safely.
- Reading, reporting, and recording do not migrate old events or stage/commit anything.

## Baseline review status

Reviewed pins use committed target baseline 1; unpinned reviewable links remain
unassessed. See [scoped findings](../../baseline-adoption/INDEX.md).
No material source change or archived-choice reactivation is implied.

## Relationships

- Depends on: [D16@1 — Provide Relation-aware Review Tooling](../../systura-decisions-protocol/decisions/archived/D16-provide-relation-aware-review-tooling.md)
- Related to: [R10 — Identify Decisions Needing Reconsideration](../../systura-decisions-protocol/requirements/R10-identify-decisions-needing-reconsideration.md)
