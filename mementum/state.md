# Working state

## Systura

- Adoption and orientation: [systure-README.md](../systure-README.md).
- Operational rules: [systura.md](../systura.md); load task-specific details from there.
- Requirements, decisions, and qualities: [development index](../systura/INDEX.md).
- Task status and history: [Munera plan](../munera/plan.md).

Keep execution history and verification evidence in Munera, not this bootloader.

### Systura tooling design

Model/protocol select material revisions and local pin review. Stored baseline
`33f57a7` and pin publication `cd97456` record 63 definitions, 90 pins, and 22
unresolved/adverse bases; no automated approval or archived reactivation. Tools still
use SHA/event semantics and must not be treated as pin-aware validators.

[Task 012](../munera/open/012-systura-material-revision-tooling/design.md) now designs
Python tooling replacement, with task-owned R19–R25 and D25–D30 under
`systura/task-012-material-revision-tooling/`. No execution plan/code yet. New task
requirements depend on committed D21–D24@1; task decisions' Addresses targets are
pending and remain unpinned. Do not silently publish those bases before target commit.
No backward compatibility, general migration, or live outstanding-issue reconciliation.
[Adoption findings](../systura/baseline-adoption/INDEX.md) retain existing issue scope.
The protocol and development description remain independently complete.

### Systura CLI product model

[systura-cli](../systura/systura-cli/INDEX.md) contains candidate
requirements CLI-R1–CLI-R7, separate from protocol and task-012 records.
Current command/source inspection informed goals; the CLI cannot generate requirement
meaning and real-root reindex/check still reject `D16@1`. Existing tools generated and
checked this new entity's indexes in an isolated repository; only its catalog and Related to rows were merged. No pins, task choices, or tool code changed.
See [observations](../systura/systura-cli/tooling-observations.md) for evidence limits.
Review these product goals before detailed refinement or task-012 reconciliation.

## KAOS view and authoritative model

[Systura model](../systura/kaos-skill/INDEX.md) remains authoritative. The
[independent KAOS architectural description view](../ramora/kaos-skill-kaos-analysis/INDEX.md)
contains local goal statements, checks, agents, operations, refinements, obstacles,
and findings. Neither representation supplies missing meaning to the other.
The user clarified this separation after the earlier coupled self-model.

Apply the skill's [output boundary](../skills/kaos/output-boundary.md): analyze and
report candidate findings first; compare and update the authoritative model only
in a separately requested reconciliation pass. No substantive Systura proposition
was changed by the separation. KAOS-D3 conflicts with the clarified direction;
[reconciliation status](../systura/kaos-skill/reconciliation-status.md) identifies
that issue without silently replacing the decision or adopting other findings.
The view remains draft: boundary, minimality, owner agreement, and measured skill
effectiveness remain open. Prior structural results are historical, not new proof.

The skill separates [local completion policy](../skills/kaos/completion.md) from
[informal reasoning checks](../skills/kaos/reasoning-checks.md). The
[five-case comparison](../skills/kaos/evaluation.md) remains unexecuted. These are
local workflow procedures, not additions to KAOS semantics.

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

## EventStorming browser viewer — initial baseline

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
Task 001 recorded seven passing tests; optional Playwright/Chrome smoke tests passed on file://,
including import safety, export round trip, keyboard interaction, mobile width,
and no network requests. At that baseline, other browsers/assistive technologies were unverified.
See task 005 below for current evidence.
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

## Read-only redesign accepted

[Task 005](../munera/closed/005-read-only-event-storming-viewer/design.md) is closed:
the user accepted the implementation as “good enough for me” on 2026-11-12.
G5 is resolved for current use, explicitly waiving additional studies as closure
prerequisites, not claiming their results. Tasks 001–003 remain open for review.
Task 004 remains closed as superseded, not completed.

The viewer now includes deliberate startup, immutable admission/indexes, shared
board/list/inspector projections, results/filter chips, full relationship details,
viewport and selection-history controls, keyboard/narrow-screen access, renderer
recovery, unchanged export, and honest download/reload notices. Restored previous
boards remain exportable; unavailable/start fallback clears acceptance and disables
export. Unknown fields are preserved, not generically displayed or interpreted.

Recorded task 005 evidence: 36/36 model tests; all seven browser suites passing
on Chrome 157.0.8103.51, Chromium 158.0.8127.18, Firefox 159.0, and Playwright
WebKit 27.2 (file://; Playwright 1.65.0, Node 26.12.0). Actual Safari,
assistive technologies, representative-user comprehension, and quantitative
performance remain unverified. U1–U6 are candidate targets, not achieved results.
See the [implementation record](../munera/closed/005-read-only-event-storming-viewer/implementation.md).
The architecture overview and README now reflect task 005; no runtime change or
new runtime-test claim accompanies acceptance closure.
