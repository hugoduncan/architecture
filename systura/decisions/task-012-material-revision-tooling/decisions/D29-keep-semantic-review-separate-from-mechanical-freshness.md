# D29 Keep Semantic Review Separate From Mechanical Freshness

Revision: 1

## Subject

Classification and evidence limits in the implemented reporting and editing model.

## Alternatives

- Infer materiality or approval from hashes, pin equality, or prose.
- Require caller judgments and mechanically validate only syntax, identity, state and provenance.
- Build a new structured approval ledger or semantic classifier.

## Chosen alternative

Require explicit external review inputs for source materiality and affirmative pin
reconciliation. The program validates references, exact input capture, and allowable
operations, not truth of those judgments. Freshness compares direct target revisions;
source edits remain pending until committed and still require outgoing review even
with matching targets. Same-number different bytes are not automatically material
conflicts; a known explicitly supplied conflict must block affected resolution/writes.
Do not parse free-form adverse notes to invent machine approval states. Reports state
this boundary and preserve links/prose rather than clearing them. Retired endpoints
remain visible without deciding combined-governance blocking. Do not automatically
reconcile the repository's 22 existing unresolved relationships.

## Rationale

The simplification selected local judgment, not an implicit approval system. A mechanically complete report must remain honest about obligations it cannot observe.

## Consequences

Caller mistakes can preserve a number incorrectly; this limitation must be documented and tested without claiming semantic verification. No authentication, undeclared-edge discovery, or automatic evidence monitoring.

These are task-012 implementation choices, not implemented behavior. Addresses links
remain unpinned/unassessed until their bases receive explicit review; revised targets
are pending. Intended contribution is not approval.
Dependencies on committed general decisions are reconciled within this task's scope.

## Relationships

- Addresses: [R21 — Report Direct Pin Freshness Without Approval](../requirements/R21-report-direct-pin-freshness-without-approval.md)
- Addresses: [R22 — Record Explicit Revision and Pin Judgments Safely](../requirements/R22-record-explicit-revision-and-pin-judgments-safely.md)
- Addresses: [R25 — Demonstrate Protocol Conformance With Real Git Fixtures](../requirements/R25-demonstrate-protocol-conformance-with-real-git-fixtures.md)
- Depends on: [D21@1 — Use Per-proposition Revision Numbers](../../systura-decisions-protocol/decisions/D21-use-per-proposition-revision-numbers.md)
- Depends on: [D22@1 — Use Revision-pinned Links for Local Review](../../systura-decisions-protocol/decisions/D22-use-revision-pinned-links-for-local-review.md)
