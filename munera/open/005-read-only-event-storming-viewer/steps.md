# Execution checklist

This is a new scope assessment, not a copy of task 004's completed steps. Existing
implementation and historical tests may satisfy items after verification.

- [ ] Assess current implementation against AC1–AC7; record demonstrated gaps and reusable evidence.
- [ ] Verify immutable board values and source qualification; confirm no approval UI, records, status computation, or review-package behavior (AC4).
- [ ] Verify startup, staged admission, overlapping reads, renderer recovery, and local data-only operation (AC1/AC6).
- [ ] Verify synchronized results/board/inspector, full text/relationships, counts, and context preservation (AC2).
- [ ] Verify orientation, viewport/history/reset behavior, keyboard focus, and narrow-screen access; fix demonstrated gaps (AC3).
- [ ] Verify complete version-1/custom-field round trips, filter-independent export, honest download notices, and ephemeral-state lifecycle (AC5).
- [ ] Run model/browser regressions; record environments, failures, and unsupported coverage.
- [ ] Gather concrete failed user tasks and agree G5 targets, workloads, and supported accessibility/browser environments.
- [ ] Collect or reassess U1–U6 evidence against agreed criteria; include representative-user review and dense-workload measurements (AC7).
- [ ] Synchronize usage, architecture, contracts, requirement/evidence references, and working state with verified behavior.
- [ ] Review traceability and obtain human acceptance; close only after obligations are met or explicitly renegotiated.

G5 gates formal acceptance, not independent engineering. There are no approval
policy, review-contract, approval-study, or view-persistence decision blockers.
