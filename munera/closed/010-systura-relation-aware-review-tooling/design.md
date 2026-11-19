# Implement relation-aware Systura reviews

## Intent

Readers need to discover and record reconsideration of decisions when addressed
requirements change, without confusing appropriateness with dependency validity or
losing historical review evidence. Success is a working, backward-compatible review
interface implementing D16 and demonstrating the task requirements below.

## Governing context and ownership

[D16](../../../systura/decisions/systura-decisions-protocol/decisions/archived/D16-provide-relation-aware-review-tooling.md)
(`D16@d493bf3`) selects typed streams, schema-2 events, and separate judgments;
[R10](../../../systura/decisions/systura-decisions-protocol/requirements/R10-identify-decisions-needing-reconsideration.md)
requires reconsideration for every Addresses edge. D12's Git version policy and
D10's document authority remain unchanged. D13 is historical, not the governing
choice for this implementation.

The pre-task commands resolved versions, retained schema-1 events, and reported
Depends on currency only. Implemented commands and limits are documented in [usage](../../../systura/decisions/systura-decisions-protocol/revision-tooling.md).
Production boundaries are catalog/version resolution, authored relationship parsing,
immutable event persistence, review derivation, and the JSON command interface.

This task owns implementation obligations and choices under the Systura entity
`task-010-relation-aware-reviews`. The records below are canonical, repository-indexed
propositions, not copies of general protocol requirements. Their globally unique IDs
allow independent retrieval and review. Task closure does not itself retire them.

## Task requirements

- [R11 — Preserve Typed Review Identity](../../../systura/decisions/task-010-relation-aware-reviews/requirements/R11-preserve-typed-review-identity.md)
- [R12 — Preserve Immutable Review History](../../../systura/decisions/task-010-relation-aware-reviews/requirements/R12-preserve-immutable-review-history.md)
- [R13 — Detect Relation-specific Review Needs](../../../systura/decisions/task-010-relation-aware-reviews/requirements/R13-detect-relation-specific-review-needs.md)
- [R14 — Report Without Implied Governance Approval](../../../systura/decisions/task-010-relation-aware-reviews/requirements/R14-report-without-implied-governance-approval.md)
- [R15 — Preserve Existing Tooling Contracts](../../../systura/decisions/task-010-relation-aware-reviews/requirements/R15-preserve-existing-tooling-contracts.md)
- [R16 — Demonstrate Review Behavior and Document Limits](../../../systura/decisions/task-010-relation-aware-reviews/requirements/R16-demonstrate-review-behavior-and-document-limits.md)

## Implementation decisions

- [D17 — Normalize Typed Streams Without Migrating Events](../../../systura/decisions/task-010-relation-aware-reviews/decisions/D17-normalize-typed-streams-without-migrating-events.md)
- [D18 — Extend Assess With Explicit Relation Selection](../../../systura/decisions/task-010-relation-aware-reviews/decisions/D18-extend-assess-with-explicit-relation-selection.md)
- [D19 — Separate Review Report From Dependency Check](../../../systura/decisions/task-010-relation-aware-reviews/decisions/D19-separate-review-report-from-dependency-check.md)
- [D20 — Verify With Real Git Acceptance Fixtures](../../../systura/decisions/task-010-relation-aware-reviews/decisions/D20-verify-with-real-git-acceptance-fixtures.md)

These decisions select a typed shared review model, backward-compatible assess
extension, a separate non-governance report, and real-Git verification. They refine
D16 rather than replacing it. Revisit them explicitly if implementation evidence
invalidates the choices; do not silently change governing protocol semantics.

## Scope and invariants

Implement both relation kinds through the existing Git-backed architecture; validate
mixed historical schemas without rewriting committed events. Expose current and
historical review bases, lifecycle state, pending changes, conflicts, and direct
reconsideration needs. Keep transitive dependency reporting separate. Preserve
existing dependency invocation and check semantics, fail-closed persistence, and
explicit worktree targeting. No automatic approvals, definition edits, stages, or
commits are consequences of recording a review.

Update independently complete protocol/development instructions and selected-design
implementation status after verification. Retain old events and exact citations;
make unsupported older-tool behavior explicit when schema-2 events are introduced.

## Acceptance and evidence

Every R11–R16 criterion must have a named test or documented verification in a task
acceptance matrix. D20 defines real-Git verification; no live successful assessments
are needed for acceptance. Exercise shared-endpoint dual relations, multiple
addressing decisions, Unknown and wording changes, decision changes, retired sources,
restoration, unrelated changes, removed edges, adverse outcomes, and concurrent tips.

Demonstrate mixed-schema retention and CLI JSON/exit behavior, rerun existing version,
review, structural, and navigation suites, and validate indexes/links. Record exact
commands, results, remaining limitations, and any deviations. A successful report
command is not a clean governance verdict or proof of semantic correctness.

## Non-goals and unresolved policy

Do not resolve retired-source governance blocking; visibility is required, but a
combined clean verdict remains undefined. No normative-support tracking, abbreviation
repair, evidence monitoring, reviewer authentication, graph authority, automatic
replacement, general Markdown repair, inferred relationships, or transitive Addresses
impact. No historical schema migration or bulk assessment of live propositions.
No universal satisfaction or measured maintenance benefit claim.

## Risks and readiness

Main risks are cross-relation supersession, accidental schema-1 rewriting, hidden
retired edges, evidence-pending reports mistaken for durable approval, and breaking
legacy check consumers. R11–R16 and D17–D20 specify their acceptance boundaries.
Performance follows existing Git-history costs; this task introduces no performance
target or new service.

Implementation and verification are complete for this scope. The user accepted
closure on 2026-11-13; task 010 is closed. See [acceptance evidence](acceptance-matrix.md),
[steps](steps.md), and the append-only [implementation record](implementation.md).
Implementation is retained in commit `b250f5d`. No live judgments were authored;
task acceptance does not approve proposition review streams or resolve deferred policy.
