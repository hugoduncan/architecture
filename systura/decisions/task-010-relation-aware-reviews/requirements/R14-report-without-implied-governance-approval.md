# R14 Report Without Implied Governance Approval

Revision: 1

## Subject

Reporting boundaries and treatment of unresolved lifecycle policy.

## Required outcome or constraint

Expose both review kinds separately, with endpoint lifecycle status, current basis,
review evidence, and outstanding needs. Preserve indirect affected dependency paths
only for Depends on. Addresses results are direct and imply neither transitive
impact nor semantic invalidity. Do not introduce a combined current-governance clean
verdict or silently exclude retired sources. Make evidence durability explicit.

## Rationale/source

Task 010 operationalizes the selected D16 design (D16 at Git commit `d493bf33810c2a7fa7dbdfccc39491dcdc1e5e0a`;
this predates numbered revisions) for R10,
without changing its governing semantics. This is an implementation obligation
allocated to task 010, not a new general Systura protocol rule.

## Satisfaction criterion

- Reports distinguish unassessed, pending, changed basis, conflict, affirmative, and adverse outcomes.
- A shared-endpoint pair exposes independent results for both relations.
- Dependency paths remain cycle-safe; Addresses does not enter their traversal.
- A working-tree review addition is visibly non-durable even if its endpoints match.
- Retired-source needs remain visible without deciding whether they block governance.
- A dependency-only success is labelled as such and cannot be mistaken for R10 satisfaction.

## Baseline review status

Reviewed pins use committed target baseline 1; unpinned reviewable links remain
unassessed. See [scoped findings](../../baseline-adoption/INDEX.md).
No material source change or archived-choice reactivation is implied.

## Relationships

- Depends on: [D16@1 — Provide Relation-aware Review Tooling](../../systura-decisions-protocol/decisions/archived/D16-provide-relation-aware-review-tooling.md)
- Related to: [R10 — Identify Decisions Needing Reconsideration](../../systura-decisions-protocol/requirements/R10-identify-decisions-needing-reconsideration.md)
