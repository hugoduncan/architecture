# D20 Verify With Real Git Acceptance Fixtures

Revision: 1

## Subject

Task validation and evidence ownership.

## Alternatives

- Mock Git and persistence for fast isolated coverage.
- Use real temporary Git repositories and CLI round trips.

## Chosen alternative

Extend real temporary-repository fixtures with actual decision and requirement
records, both edge kinds on one pair, independent sources, and retired records.
Use genuinely committed schema-1 events for compatibility, then schema-2 events;
verify retained bytes as well as interpreted results. Exercise the command surface
through subprocesses and explicit JSON/exit assertions. Use real branches/merges
and filesystem operations for history, conflicts, pending state, and retention cases.
Keep structural and navigation suites as regression boundaries.

Retain acceptance commands, results, and requirement-to-case mapping in task artifacts.
Update both usage representations only when behavior is implemented and verified.
Tests may author hypothetical judgments in isolated fixtures; do not create or
approve live assessments as part of implementation acceptance.

## Rationale

The critical risks are historical identity, relation confusion, and durable evidence; real Git fixtures exercise those boundaries rather than assumed responses.

## Consequences

Tests cost more than mocked unit tests and require Git availability. They establish bounded behavior, not semantic truth or measured maintenance benefit.

These are task-010 implementation choices, not claims of implemented behavior.

## Baseline review status

Reviewed pins use committed target baseline 1; unpinned reviewable links remain
unassessed. See [scoped findings](../../baseline-adoption/INDEX.md).
No material source change or archived-choice reactivation is implied.

## Relationships

- Addresses: [R12@1 — Preserve Immutable Review History](../requirements/R12-preserve-immutable-review-history.md)
- Addresses: [R13@1 — Detect Relation-specific Review Needs](../requirements/R13-detect-relation-specific-review-needs.md)
- Addresses: [R14@1 — Report Without Implied Governance Approval](../requirements/R14-report-without-implied-governance-approval.md)
- Addresses: [R15@1 — Preserve Existing Tooling Contracts](../requirements/R15-preserve-existing-tooling-contracts.md)
- Addresses: [R16@1 — Demonstrate Review Behavior and Document Limits](../requirements/R16-demonstrate-review-behavior-and-document-limits.md)
- Depends on: [D16@1 — Provide Relation-aware Review Tooling](../../systura-decisions-protocol/decisions/archived/D16-provide-relation-aware-review-tooling.md)
