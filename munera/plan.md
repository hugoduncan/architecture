# Plan

1. [016-systura-viewer-layout-redesign](open/016-systura-viewer-layout-redesign/design.md)
   — implementation and Systura handoff complete. Automated keyboard review and
   142-proposition layout measurements are recorded in the
   [implementation evidence](open/016-systura-viewer-layout-redesign/implementation.md).
   Implementation, test, and documentation review follow-ups are addressed:
   bounded long-ID map labels, removal of test-only product code, and
   behavior-based tests. Code-shaper review follow-ups are addressed. 123 Node
   tests pass; all 146 viewer Python tests passed in the foreground run after
   implementation review 10. Review follow-ups 49–54 have Node, renderer, and
   selected browser checks only. Open: the design-status step (prune the progress log in `design.md`),
   which needs a pass that can edit `design.md`. Next: that step, then decide
   task closure. No conformance or approval claim.

2. [017-systura-entity-definitions-and-links](open/017-systura-entity-definitions-and-links/design.md)
   — design work: extend the protocol with entity definitions, relationship-type
   descriptions, and entity-to-entity links. Entities need not be realised;
   intended/observed status is orthogonal. Decision connections are excluded.
   Selected: one common record and optional overlapping kind labels.
   Adopted: shared label meanings, explicit definition gaps, and separate structural
   and semantic validation, six relationships, source-owned links, composite link
   identity, and explicit decomposition keys. Next: entity IDs, file syntax, storage,
   and lifecycle before protocol edits. CLI/viewer support is outside this task.

Closed tasks are in [closed/](closed/).
