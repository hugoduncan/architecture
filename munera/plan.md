# Plan

## Implementation in progress

- [014 — Systura viewer skeleton](open/014-systura-viewer-skeleton/design.md)
  — read-only browser/local-service slice using public CLI graph and definition
  reads; read-only application implemented. Offline acceptance
  remains open; spoken screen-reader checks are outside task scope; decision and orientation handoff is complete. Spatial graph layout, review, and writes
  are deferred.

## Implementation ready for review

- [013 — CLI-owned operation coordination](open/013-systura-cli-operation-lock/design.md)
  — implemented: one shared operation lock and protocol/CLI boundary separation;
  263 tests passed, final history/lock regression 30 passed; human acceptance pending.

## Bounded acceptance review

- [012 — Systura material-revision and pinned-link tooling](open/012-systura-material-revision-tooling/acceptance-review.md)
  — implemented; docs, test-shaper and code-shaper reviews complete.
  The sole documentation blocker and authorized code-shaper cleanup are resolved;
  see the task review results.
  No automatic fix/review loop; human acceptance pending.

## Awaiting review

- [001 — Browser-based EventStorming viewer](open/001-event-storming-viewer/design.md)
  — implemented and tested; awaiting human review.

- [002 — Ramora subject organization](open/002-ramora-subject-organization/design.md)
  — implemented and verified; awaiting human review.

- [003 — EventStorming viewer design](open/003-event-storming-viewer-design/design.md)
  — documented and checked; awaiting human review.

- [006 — Systura relationship discovery](open/006-systura-relationship-discovery/design.md)
  — implemented and tested; awaiting human review.

- [007 — Revision-aware Systura prototype](open/007-systura-revision-prototype/design.md)
  — implemented and compared; awaiting review, no production migration adopted.

- [008 — Git-backed revision and assessment tooling](open/008-systura-revision-assessment-tooling/design.md)
  — implemented and reviewed; awaiting human acceptance.

- [009 — Dependency assessment and navigation maintenance](open/009-systura-navigation-maintenance/design.md)
  — existing dependencies assessed; maintenance implemented and tested, awaiting acceptance.
