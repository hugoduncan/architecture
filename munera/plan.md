# Plan

## Design ready for review

- [015 — Systura viewer read-only inspection](open/015-systura-viewer-read-only-inspection/design.md)
  — completes the read-only viewer: state selection, facet filters, overview,
  separate structural and freshness findings, history, and link evidence with an
  agreement check. Writes stay deferred. Start after the task-014 implementation
  review. Needs design review, then plan.md and steps.md.

## Implementation ready for review

- [014 — Systura viewer skeleton](open/014-systura-viewer-skeleton/design.md)
  — read-only browser/local-service slice implemented; bounded offline acceptance
  and the task checklist are complete. Browser-background investigation and spoken
  screen-reader checks are outside scope. Decision and orientation handoff is
  complete. Spatial graph layout, review operations, and writes are deferred.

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
