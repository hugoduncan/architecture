# Working state

## Skill vocabulary

The six non-ISO skills now apply the local ISO 29148:2018 and DIS 42024
terminology paraphrases. Start with [shared vocabulary](../skills/terminology.md);
each method skill links its own `terminology.md` for cross-method mappings.
Workflows and report templates distinguish requirement sources, allocation scope,
method constructs, architecture representations, and evidence claims.

Preserve KAOS requirement/expectation, Problem Frames constraint links, FCA
formal context/attribute/intent, and QAW scenario field meanings. These are
explicit mappings, not interchangeable ISO terms or conformance claims.
The ISO reference skills were left unchanged.

Checks: all 43 skill Markdown files below 1,000 words; 53 relative Markdown links
resolve; skill frontmatter fields present; `git diff --check` clean.
No normative standards verification was performed.

## EventStorming browser viewer

A dependency-free local viewer now lives at
[skills/event-storming/viewer/index.html](../skills/event-storming/viewer/index.html).
Open directly in a browser (no build/server). Start with the hypothetical example,
or import a version-1 JSON board. It supports all eight note types, columns/lanes,
labeled links, evidence/owner inspection, search/type filtering, zoom, and export.
Read [usage](../skills/event-storming/viewer/README.md) and
[format](../skills/event-storming/viewer/data-format.md) before changing it or
producing compatible artifacts. It is read-only, not a collaborative editor;
current/proposed behavior belongs in separate boards. No automatic persistence.

Model tests: `node --test skills/event-storming/viewer/tests/model.test.cjs`.
Seven tests pass; optional Playwright/Chrome smoke tests passed on file://,
including import safety, export round trip, keyboard interaction, mobile width,
and no network requests. Other browsers/assistive technologies are unverified.
Task [001](../munera/open/001-event-storming-viewer/design.md) is implemented,
open for human review. No new dependencies were installed.

## Ramora subject organization

[ramora/INDEX.md](../ramora/INDEX.md) is now a cross-subject entry point. All 120
previous documents, including their architecture index, moved unchanged under
[ramora/system-design/](../ramora/system-design/INDEX.md). Add future subjects as
sibling directories and link their indexes from the root index. The existing
relative-link hierarchy is preserved; all 186 local Markdown file links resolved
after relocation. Task [002](../munera/open/002-ramora-subject-organization/design.md)
is implemented and verified, open for human review.

## EventStorming viewer architecture

[Design](../ramora/event-storming-viewer.md) applies the system-design model
to the current viewer: purpose/context, decisions, embodiment, ownership, trust
boundaries, evidence-scoped qualities, and evolution. It is linked from the root
Ramora index and viewer README. Read before changing the viewer architecture;
keep observed behavior distinct from intended benefits and unverified qualities.
Task [003](../munera/open/003-event-storming-viewer-design/design.md) is documented,
open for human review.

## Current viewer scope: read-only, no approval

The user replaced inspection-plus-approval with completely read-only inspection
(S7). [Redesign](../ramora/event-storming-viewer/design.md),
[state boundaries](../ramora/event-storming-viewer/design/state-boundaries.md),
[requirements](../ramora/event-storming-viewer/requirements.md), vocabulary, and
validation now exclude all approval actions, records, computed status, withdrawal,
review packages, and approval-save guards. Source `session.review` and evidence
remain qualified author claims. Navigation changes ephemeral view state only;
local import and complete unchanged-board/custom-field export remain supported.
No persistence across reloads. Approval gates G1–G4 are removed, not pending.
The prior approval and mixed KAOS analyses are explicitly historical/superseded.

## Read-only redesign task

[Task 005](../munera/open/005-read-only-event-storming-viewer/design.md) is the
current task; all four artifacts exist and it heads munera/plan.md. Task 004 was
[closed as superseded](../munera/closed/004-event-storming-viewer-redesign/design.md),
not completed, because the scope changed. Its implementation/checklist preserve
historical evidence by reference, not merged task contents.

Task 004 delivered substantial inspection changes: deliberate start state,
immutable admission/indexes, shared view/projection state, results/filter chips,
relationship details, viewport/history controls, keyboard navigation, and renderer
recovery. Its last recorded checks were 34 model tests plus two Chrome browser
suites passing (Node 26.12.0, Playwright 1.65.0, Chrome 157.0.8103.51). These are
historical results, not rerun or treated as usability acceptance in this revision.
Task 005 starts with assessment against the read-only AC1–AC7, not a rebuild.

G5 still gates formal acceptance: agree supported environments, workloads, study
coverage, and targets; gather representative-user/accessibility/performance evidence.
It does not block independent inspection engineering. No approval policy, review
contract, approval-study, or view-persistence decision is required. The implemented
architecture overview still describes much of the task 001 baseline and is marked
as needing synchronization during task 005 verification.

This scope revision changes documentation/task organization only; no runtime code
changes, tests, or full acceptance claims. Tasks 001–003 remain open for review.

Task 005's renderer-recovery design follow-up is resolved: successful restoration
keeps the previous accepted board exportable; unavailable/start fallback has no
accepted board and disables export. Task design and linked state/inspection
contracts agree. See its implementation handoff for code/test entry points and
remaining recovery-export verification gaps; this was documentation-only.

Task 005's custom-field plan-review ambiguity is resolved in plan.md/steps.md:
unknown fields require unchanged preservation and noninterpretation, not a generic
field inspector. Known `session.review` still requires qualified display. Follow-up
completion is tracked in steps.md; design/review artifacts are unchanged. Runtime
AC4 checks remain pending; this clarification adds no test or acceptance evidence.
