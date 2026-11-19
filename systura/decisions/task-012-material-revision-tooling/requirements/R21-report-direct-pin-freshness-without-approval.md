# R21 Report Direct Pin Freshness Without Approval

Revision: 1

## Subject

Observable report status for authored Depends on and Addresses relationships.

## Required outcome or constraint

Compare valid retained pins with current target markers. Report errors before any
fresh claim, then pending endpoint, missing pin/unassessed, mismatch/stale, match/fresh.
Include both relation kinds, archived endpoints, lifecycle, source/current-target
revision, pin, pending flags, captured HEAD, and scope relationship-freshness.
Compare exact staged/working catalogs separately with HEAD; metadata and non-material
pin edits are pending too. Use authored definitions, not the pin-free TSV or old events.
Return report exit 0 for valid results including outstanding needs and 2 for errors.
No overall clean/approval verdict, transitive staleness, or automatic prose judgment.

## Rationale/source

Its concrete status/exit contract specializes direct review-basis reporting.

Task 012 implements the material-revision/pinned-link protocol selected by D21–D24.
This is a task-owned implementation obligation, not a new general protocol rule.
The cited committed decision bases were inspected for this allocation; the task
record is implementation design, not conformance evidence. Changed records remain
pending until committed; product traceability does not imply parent satisfaction.

## Satisfaction criterion

- B depends on A, C on B: advancing A stales B's pin, not C's. Reconcile B without
  material change; C remains fresh after commit. Materially revise B and C becomes stale.
- Test dual relation kinds, all missing pins, retired sources/targets, future-number
  mismatch, current-marker rollback, cycles, source/target pending and missing history.
- Matching pins never produce reviewed/approved/valid/appropriate statuses or infer
  outgoing source review completion; adverse prose remains outside machine interpretation.
- A malformed/unavailable basis returns an edge-identifying error, not empty success.
- No mutation or assessment-directory access is needed to compute freshness.

## Relationships

- Depends on: [D21@1 — Use Per-proposition Revision Numbers](../../systura-decisions-protocol/decisions/D21-use-per-proposition-revision-numbers.md)
- Depends on: [D22@1 — Use Revision-pinned Links for Local Review](../../systura-decisions-protocol/decisions/D22-use-revision-pinned-links-for-local-review.md)
- Depends on: [D24@1 — Pin Reviewable Relationship Target Revisions](../../systura-decisions-protocol/decisions/D24-pin-reviewable-relationship-target-revisions.md)
- Refines: [CLI-R13 — Report and Reconcile Direct Relationship Bases](../../systura-cli/requirements/CLI-R13-report-and-reconcile-direct-relationship-bases.md)
