# R11 Preserve Typed Review Identity

Revision: 1

## Subject

Review identity, judgments, and historical meaning in task 010's implementation.

## Required outcome or constraint

Maintain separate review streams for each source ID, relation, and target ID.
Support Depends on validity and Addresses appropriateness without inferring
satisfaction. Validate each historical event against the relation declared by its
source version. Missing review is unassessed, never implicitly approved.

## Rationale/source

Task 010 operationalizes the selected D16 design (D16 at Git commit `d493bf33810c2a7fa7dbdfccc39491dcdc1e5e0a`;
this predates numbered revisions) for R10,
without changing its governing semantics. This is an implementation obligation
allocated to task 010, not a new general Systura protocol rule.

## Satisfaction criterion

- A decision declaring both relations to one requirement has two independent streams.
- Dependency review cannot satisfy or supersede Addresses review, or conversely.
- Reject unsupported relations, incompatible outcomes, and absent historical assertions.
- New events retain both endpoint versions, explanation, and explicit outcome.

## Baseline review status

Reviewed pins use committed target baseline 1; unpinned reviewable links remain
unassessed. See [scoped findings](../../baseline-adoption/INDEX.md).
No material source change or archived-choice reactivation is implied.

## Relationships

- Depends on: [D16@1 — Provide Relation-aware Review Tooling](../../systura-decisions-protocol/decisions/archived/D16-provide-relation-aware-review-tooling.md)
- Related to: [R10 — Identify Decisions Needing Reconsideration](../../systura-decisions-protocol/requirements/R10-identify-decisions-needing-reconsideration.md)
