# Working state

## Systura

Task 012 implementation and R1–R33 follow-ups are complete; human acceptance is
pending. The user directed a bounded finish after repeated reviews failed to
converge. All three requested reviews are complete. The sole R25 documentation blocker is resolved: model indexes now distinguish
implemented tooling from pending human acceptance. Other findings are non-blocking.
See [review results](../munera/open/012-systura-material-revision-tooling/acceptance-review-results.md). Do not start automatic fixes or general re-review.
[Acceptance review](../munera/open/012-systura-material-revision-tooling/acceptance-review.md)
owns the baseline and stopping rule. Existing requirements are not waived.
The user authorized both code-shaper cleanups. Named proposal results now cover
authoring, maintenance and relationship build; navigation transformations return
consumed spans explicitly for separate residual validation. Focused tests: 55 passed.
Full suite: 257 passed in 275.586 s, exit 0; existing tests unchanged. No test-shaper cleanup or
Markdown scope expansion is authorized by this change. Human acceptance is pending.
Execution history and evidence stay in the task, not this bootloader.

- Operational rules: [systura.md](../systura.md).
- Model: [development index](../systura/INDEX.md).
- Task status: [Munera plan](../munera/plan.md).

### Systura CLI maturity

The user requested **prototype** maturity. New product requirement
[CLI-R16](../systura/systura-cli/requirements/CLI-R16-maintain-prototype-maturity.md)
starts at revision 1; the CLI product index declares this constraint. Prototype
means controlled use/evaluation, not production readiness; task acceptance and
passing tests do not advance maturity. Existing safety obligations remain intact.
No task-012 expansion, runtime change or satisfaction claim. User-facing usage
alignment remains an obligation, not a completed implementation claim.
Indexes were regenerated through preview/apply. Working validation and relationship
check passed at addition: 109 nodes, 286 edges, 46 existing incomplete pins.
CLI-R16 is committed in `251ece6`.

### Systura viewer — browser delivery selected

The user selected browser-based delivery. New
[VIEW-D1](../systura/systura-viewer/decisions/VIEW-D1-use-browser-based-local-delivery.md)
at revision 1 records a browser UI connected to a service on the same machine for
public CLI operations. Assets and repository content stay local. The service must
reject writes from unrelated websites; no login or roles are added. Frameworks,
connection protocol, service lifecycle, request protection, and evidence coherence
remain open. The viewer index and integration questions now reflect this choice.
No requirement revisions or pins changed; three Related to links make no reviewed
basis or satisfaction claim. No runtime implementation. The user authorized committing
this delivery decision and its supporting index and documentation changes.

Initialization used CLI preview/apply. Working validation and relationship check
pass: 117 nodes, 297 edges, 46 existing incomplete pins. All 54 viewer links resolve,
viewer documents remain below 1,000 words, and `git diff --check` passes. The init
command requires a draft without a revision marker; it adds revision 1 and indexes
when applied. Earlier delivery-open statements below are historical.

### Systura viewer — expanded operating context

The user accepted the context-guide proposals, including offline local operation.
[Viewer index](../systura/systura-viewer/INDEX.md) now includes VIEW-R16–R20 at revision 1:
CLI model operations, repository authority, coexistence with editors/Git, explicit CLI
compatibility/availability, and offline operation with repository content kept local.
VIEW-R1 advances to revision 3 for the explicit editor/terminal workflow obligation;
VIEW-R5/R7 retain revision 1 after human-responsibility rationale clarification.
Relationships remain appropriate; no pins advanced or incoming reviewable links to
VIEW-R1. Supported CLI versions/platforms, model size, and transport remain undecided.
Integration detail moved to the linked `INDEX/integration-boundary.md` to keep viewer
documents below 1,000 words. CLI/protocol requirements and runtime code are unchanged.
Working validation and relationship check pass: 116 nodes, 294 edges, 46 existing
incomplete pins. All 49 viewer links resolve. The user authorized committing these
changes; no implementation or satisfaction claim. Earlier count/revision statements
below describe prior changes.

### Systura viewer maturity

The user requested **prototype** maturity for the Systura viewer. New requirement
[VIEW-R14](../systura/systura-viewer/requirements/VIEW-R14-maintain-prototype-maturity.md)
starts at revision 1 and is linked from the viewer product index. Controlled use
and evaluation do not imply production readiness; existing local safety and explicit link-confirmation
obligations remain intact. No viewer implementation or satisfaction claim is made.
Indexes were regenerated through preview/apply. Working validation and relationship
check pass: 110 nodes, 287 edges, 46 existing incomplete pins; VIEW-R14 is pending.
Changed viewer-document links resolve. Earlier viewer counts below describe its
initial requirement proposal, not current totals.

### Systura viewer — graph provider context

The user requested an explicit context requirement that the Systura CLI provides
the graph. New [VIEW-R15](../systura/systura-viewer/requirements/VIEW-R15-use-the-systura-cli-as-the-graph-provider.md)
at revision 1 names the CLI public machine-readable graph output as the viewer's
source, not independent Markdown/index parsing or private CLI imports. It refines
VIEW-R1 and relates to CLI-R15 without inventing a reviewed dependency pin. Transport
remains undecided; graph output alone does not supply complete review evidence.
Indexes regenerated through preview/apply. Working validation and relationship check
pass: 111 nodes, 289 edges, 46 existing incomplete pins. Viewer links resolve and
`git diff --check` is clean. The user authorized committing the viewer requirement
changes and graph-provider context; no implementation or satisfaction claim.

### Systura viewer — local developer scope

The user clarified local developer use and requested simpler write requirements,
with file diffs left to normal Git tooling. VIEW-R1, VIEW-R8, and VIEW-R13 now have
revision 2: no viewer login, roles, access grants, built-in diff-review gate,
or separate commit-authorization workflow. Existing OS/repository permissions apply;
remote/shared multi-user operation is outside scope. One explicit link confirmation
requests the update. Keep stale-input checks, recoverable publication, unrelated-edit
preservation, repository/path limits, and safe content handling. A local web service,
if selected, must reject write requests from unrelated websites.
VIEW-R7/R12/R14 have non-material terminology alignment; their revisions remain 1.
Refinement contributions remain appropriate; no pins changed. CLI and protocol
requirements are unchanged. The user authorized committing these changes; no
implementation or satisfaction is claimed.
Working validation and relationship check pass: 110 nodes, 287 edges, 46 existing
incomplete pins. All 32 viewer-document links resolve; `git diff --check` is clean.
No direct incoming reviewable links target the three materially revised requirements.

### Systura viewer — proposed requirements

[Viewer model](../systura/systura-viewer/INDEX.md) adds VIEW-R1–R13 at revision 1,
with 12 unpinned Refines edges. Separate from the CLI and EventStorming viewer.
Scope: graph/list/detail exploration, structural and direct-freshness inspection,
and explicit no-source-change reconciliation of one stale Depends on/Addresses pin.
Initial confirmation requires committed non-pending endpoints and an affirmative
local judgment. The confirmation requests the pin update; file diffs, staging, and
commits belong in normal Git tooling. Internal CLI preview/apply remains available
without a viewer diff display or a second approval step.
Semantic-UI principles govern context, representation, priority, accessibility,
loading/failure states, and capability boundaries. Local delivery, coherent
cross-command capture, and review-prose authoring remain open.
No viewer code, decisions, implementation task, or acceptance claim. The user authorized
committing this requirement proposal; this does not establish requirement satisfaction.

Verification: working catalog validates (108 nodes, 285 edges); relationship index
matches; viewer has 13 nodes/12 edges and no diagnostics. Existing 46 incomplete-pin
diagnostics remain. All 30 local links in the 14 new Markdown files resolve.

Current CLI inspection supersedes the older tooling-pending statements below:
`systura_review.py graph` exists and successfully exported HEAD (95 nodes/273 edges)
before this addition; working export includes the new viewer records. Graph contains
no freshness, so viewer review needs separate coherent evidence. See current
[commands](../systura/systura/revision-tooling.md); this is not a new full conformance claim.

### Systura tooling and product model

Protocol/model use material revisions, pinned local review, and unpinned Refines.
Task 012 implements these in the Python CLI, including discovery and complete
read-only graph export. Acceptance is pending, not implementation planning.
[CLI product requirements](../systura/systura-cli/INDEX.md) allocate to R19–R27;
see task `product-allocation.md`, `acceptance-matrix.md`, and `implementation.md`.
No compatibility adapter, viewer, graph filtering/write-back, or live-issue
reconciliation. Existing unresolved bases and assessment history are preserved;
structural validity and freshness do not establish approval.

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
