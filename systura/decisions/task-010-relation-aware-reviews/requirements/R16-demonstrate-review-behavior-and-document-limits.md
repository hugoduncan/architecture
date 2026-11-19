# R16 Demonstrate Review Behavior and Document Limits

Revision: 1

## Subject

Acceptance evidence and independent documentation for task 010.

## Required outcome or constraint

Demonstrate the task requirements with reproducible real-Git and filesystem tests,
including CLI behavior and mixed-schema history. Update protocol and development
usage independently, distinguishing implemented behavior from remaining gaps.
Do not populate the live repository with invented successful reviews to make reports clean.

## Rationale/source

Task 010 operationalizes the selected D16 design (D16 at Git commit `d493bf33810c2a7fa7dbdfccc39491dcdc1e5e0a`;
this predates numbered revisions) for R10,
without changing its governing semantics. This is an implementation obligation
allocated to task 010, not a new general Systura protocol rule.

## Satisfaction criterion

- An acceptance matrix maps R11–R15 to automated cases and records commands/results.
- Exercise real commits, staged/worktree edits, archives, branches/merges, conflicting events, and CLI exit/output contracts without mocked Git results.
- Existing version, review, relationship, and navigation suites remain passing.
- Both representations describe relations, schema compatibility, invocation, statuses, durability, and exit scope without relying on the other.
- Links, indexes, and relationship output validate; each Markdown document stays below 1,000 words.
- Completion leaves retired-source blocking, normative-support tracking, and abbreviation repair explicitly unresolved; no universal R6/R7/R8/R10 or measured-benefit claim follows solely from tests.

## Baseline review status

Reviewed pins use committed target baseline 1; unpinned reviewable links remain
unassessed. See [scoped findings](../../baseline-adoption/INDEX.md).
No material source change or archived-choice reactivation is implied.

## Relationships

- Depends on: [D16@1 — Provide Relation-aware Review Tooling](../../systura-decisions-protocol/decisions/archived/D16-provide-relation-aware-review-tooling.md)
- Related to: [R10 — Identify Decisions Needing Reconsideration](../../systura-decisions-protocol/requirements/R10-identify-decisions-needing-reconsideration.md)
