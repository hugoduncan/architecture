# D27 Expose Freshness Queries and Explicit Authoring Commands

Revision: 1

## Subject

Command/API responsibilities after removing event-ledger currency.

## Alternatives

- Adapt assess/event/check outputs to pins while retaining old command meanings.
- Use a breaking query interface and explicit revision/pin commands.
- Delegate every write to manual file editing with no authoring safeguards.

## Chosen alternative

Select a breaking interface, documented before implementation, over the existing
Python entry-point roles. Query commands are current ID, resolve ID@N with optional
full --commit/--content, history ID, and report. Report uses relationship-freshness,
dependencies and Addresses entries, no clean/approval field; valid outstanding reports
exit 0 and operational errors exit 2. Structural check remains distinct from report.
Authoring commands prepare a revision or reconcile one explicitly identified edge.
Require caller classification/materiality and exact reviewed target revision plus
explicit affirmative reconciliation; never infer them from current numbers. Omit an
automatic replacement allocator: caller supplies reviewed replacement identity/edits.
Preview returns proposed diffs and captured-state token; explicit apply binds to that
preview. A pending source is permitted only if its exact reviewed bytes are captured.
All tool-produced operation errors, including invalid input, have structured diagnostics.
Remove old assess and dependency-clean behavior, rather than aliasing them. Assessment
JSON remains untouched historical evidence; it is not read by new query derivation.
No optional transitive path reporting in this implementation; direct status is sufficient.

## Rationale

Explicit query/write roles prevent report success from becoming approval and avoid preserving obsolete interfaces for a repository-only user base.

## Consequences

D32 separately selects discovery and graph projections to meet CLI product requirements;
these complement the query/authoring roles here. No existing interface semantics are
silently reinterpreted as graph approval or traversal inference.

Call sites and tests require deliberate replacement. Command spelling/options and JSON field inventory belong in the implementation plan before coding; they must implement these selected responsibilities, not reopen protocol meaning.

These are task-012 implementation choices, not implemented behavior. Addresses links
remain unpinned/unassessed until their bases receive explicit review; revised targets
are pending. Intended contribution is not approval.
Dependencies on committed general decisions are reconciled within this task's scope.

## Relationships

- Addresses: [R21 — Report Direct Pin Freshness Without Approval](../requirements/R21-report-direct-pin-freshness-without-approval.md)
- Addresses: [R22 — Record Explicit Revision and Pin Judgments Safely](../requirements/R22-record-explicit-revision-and-pin-judgments-safely.md)
- Addresses: [R24 — Replace SHA and Event Interfaces Without Compatibility Layers](../requirements/R24-replace-sha-and-event-interfaces-without-compatibility-layers.md)
- Depends on: [D22@1 — Use Revision-pinned Links for Local Review](../../systura-decisions-protocol/decisions/D22-use-revision-pinned-links-for-local-review.md)
- Depends on: [D24@1 — Pin Reviewable Relationship Target Revisions](../../systura-decisions-protocol/decisions/D24-pin-reviewable-relationship-target-revisions.md)
