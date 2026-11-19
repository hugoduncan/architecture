# D30 Verify With Real Git and Fault-oriented Acceptance Cases

Revision: 1

## Subject

Task verification strategy and live-model safety.

## Alternatives

- Preserve only old mock/unit expectations.
- Use real temporary Git repositories, filesystem publication, and subprocess CLI cases.
- Validate by bulk-reconciling live model relationships.

## Chosen alternative

Select real-Git fixtures plus pure parser/report unit cases and actual CLI round trips.
Keep setup helpers small and behavior-focused; do not mock Git or filesystem semantics.
Exercise branches/merges/rewrites, pre-numbering ancestry, retained refs, staged/worktree
differences, pending source reviews, numbering collisions, locks and interrupted journals.
Use deterministic subprocess coordination or bounded fault injection at publication
boundaries for failure tests, never production auto-approval paths. Acceptance includes
read-only real-repository smoke checks and byte comparisons for historical evidence.
Map the allocated requirement criteria to completed evidence. Rewrite incompatible SHA/event tests,
retain applicable safety regressions, and distinguish unsupported historical semantics
from new protocol failures. Report killed/time-limited suites as incomplete, not passing.

## Rationale

Real repository state and recoverable file operations are the risky boundaries; fixture success without those behaviors would not demonstrate the selected contracts.

## Consequences

The existing real-Git/consumer strategy also applies to R26/R27 discovery/export and
R19's refinement checks. This allocation adds scenarios, not a new testing mechanism.

Fixtures must not leak state or alter live pins. Documentation updates remain independent from protocol rules. No measured performance or maintenance benefit is claimed without a separate evaluation.

These are task-012 implementation choices, not implemented behavior. Addresses links
remain unpinned/unassessed until their bases receive explicit review; revised targets
are pending. Intended contribution is not approval.
Dependencies on committed general decisions are reconciled within this task's scope.

## Relationships

- Addresses: [R19 — Parse Numbered Definitions and Pinned Relationships](../requirements/R19-parse-numbered-definitions-and-pinned-relationships.md)
- Addresses: [R20 — Retrieve Material Revisions and Exact Historical Occurrences](../requirements/R20-retrieve-material-revisions-and-exact-historical-occurrences.md)
- Addresses: [R21 — Report Direct Pin Freshness Without Approval](../requirements/R21-report-direct-pin-freshness-without-approval.md)
- Addresses: [R22 — Record Explicit Revision and Pin Judgments Safely](../requirements/R22-record-explicit-revision-and-pin-judgments-safely.md)
- Addresses: [R23 — Preserve Pins Through Navigation and Lifecycle Maintenance](../requirements/R23-preserve-pins-through-navigation-and-lifecycle-maintenance.md)
- Addresses: [R24 — Replace SHA and Event Interfaces Without Compatibility Layers](../requirements/R24-replace-sha-and-event-interfaces-without-compatibility-layers.md)
- Addresses: [R25 — Demonstrate Protocol Conformance With Real Git Fixtures](../requirements/R25-demonstrate-protocol-conformance-with-real-git-fixtures.md)
- Depends on: [D21@1 — Use Per-proposition Revision Numbers](../../systura-decisions-protocol/decisions/D21-use-per-proposition-revision-numbers.md)
- Depends on: [D22@1 — Use Revision-pinned Links for Local Review](../../systura-decisions-protocol/decisions/D22-use-revision-pinned-links-for-local-review.md)
- Depends on: [D23@1 — Require Proposition Fields and Revision Metadata](../../systura-decisions-protocol/decisions/D23-require-proposition-fields-and-revision-metadata.md)
- Depends on: [D24@1 — Pin Reviewable Relationship Target Revisions](../../systura-decisions-protocol/decisions/D24-pin-reviewable-relationship-target-revisions.md)
