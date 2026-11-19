# R15 Preserve Existing Tooling Contracts

Revision: 1

## Subject

Compatibility and operational boundaries of the expanded command surface.

## Required outcome or constraint

Retain existing current, resolve, history, assess, and dependency-check use cases;
existing dependency assessment invocation must remain valid. Keep Git version
semantics, JSON output, Python 3.10+ standard-library operation, explicit worktree
selection, fail-closed validation, and non-mutating read commands. Do not weaken
retained-history, lock, or pending-state checks to accommodate the new review kind.

## Rationale/source

Task 010 operationalizes the selected D16 design (D16 at Git commit `d493bf33810c2a7fa7dbdfccc39491dcdc1e5e0a`;
this predates numbered revisions) for R10,
without changing its governing semantics. This is an implementation obligation
allocated to task 010, not a new general Systura protocol rule.

## Satisfaction criterion

- Existing dependency invocations and regression tests continue to work, with new writes explicitly schema 2.
- Existing check retains its dependency-only clean field and 0/1/2 exit semantics.
- Old event objects returned through history retain their schema and fields.
- Invalid schema/relation/outcome requests fail before publishing an event.
- current/resolve continue rejecting ambiguous/non-commit references and unavailable/inconsistent history.
- No new dependency package, database, automatic hook, stage, commit, or approval is introduced.

## Baseline review status

Reviewed pins use committed target baseline 1; unpinned reviewable links remain
unassessed. See [scoped findings](../../baseline-adoption/INDEX.md).
No material source change or archived-choice reactivation is implied.

## Relationships

- Depends on: [D16@1 — Provide Relation-aware Review Tooling](../../systura-decisions-protocol/decisions/archived/D16-provide-relation-aware-review-tooling.md)
- Related to: [R10 — Identify Decisions Needing Reconsideration](../../systura-decisions-protocol/requirements/R10-identify-decisions-needing-reconsideration.md)
