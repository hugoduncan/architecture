# Working state

## Systura

Task 012 R33 is complete. Inline-code openers respect backslash parity;
backslashes inside actual code remain literal. Pure and real-Git tests cover
incoming/outgoing repair and exact code preservation through change, lifecycle
and prepared reindex. Full Systura suite: 257 passed. Human acceptance remains
pending.

Task 012 R32 is complete. Navigation repair preserves escaped delimiters and
literal examples while repairing genuine links after even backslash runs.
Real-Git preview/apply tests cover change, lifecycle and prepared reindex,
including incoming/outgoing links and exact literal-byte preservation.
Full Systura suite: 255 passed. Human acceptance remains pending.

Task 012 R31 is complete. Reference definitions inside block quotes and lists
now trigger unsupported-navigation refusal. Real-Git preview/apply cases cover
incoming/outgoing references across change, lifecycle and prepared reindex, with
no mutation or journals on refusal. Code examples remain preserved. Full Systura
suite: 253 passed. Human acceptance remains pending.

Task 012 R30 is complete. Unsupported-destination checks use navigation contexts,
not arbitrary prose tokens. Real-Git preview/apply cases preserve punctuation and
Markdown escapes through title/path change, retire, restore and prepared reindex.
R28/R29 rejection cases still pass. Full Systura suite: 251 passed. Human
acceptance remains pending.

Task 012 R29 is complete. Unsupported local encoded/query destination tokens
now fail without a literal-path fallback. Real-Git image/reference/HTML cases
cover change, retire, restore and reindex preview/apply revalidation, with no
mutation or journals. External URLs and code examples remain preserved.
Full Systura suite: 249 passed. Human acceptance remains pending.

Task 012 R28 is complete. Unsupported navigation destinations are checked by
resolved local path, including equivalent dot segments. Real-Git preview/apply
regressions cover change, retire, restore and reindex without mutation or journals.
External URLs and code examples remain preserved. Full Systura suite: 247 passed.
Human acceptance remains pending.

Task 012 R27 is complete. Revision inputs use an explicit 100-digit limit
across markers, pins, selectors, CLI options, saved requests and conflict entries.
Real-Git subprocess tests verify structured rejection, nonmutation, maximum-value
JSON output and allocation overflow at Python's minimum conversion limit.
Full Systura suite: 245 passed. Human acceptance remains pending.

Task 012 R26 is complete. Reindex enforces new-revision and retained-ID checks
for IDs absent from HEAD even when working index rows exist. Real-Git preview
and apply revalidation reject both cases without mutation or journals; valid
new IDs and existing prepared revisions remain supported. Full Systura suite:
243 passed. Human acceptance remains pending.

Task 012 R25 is complete. Navigation rewriting detects HTML and nested labels
before consuming embedded links. Real-Git preview/apply revalidation rejects
affected incoming and moved-definition cases without mutation or journals.
Supported links and code examples retain their behavior. Full Systura suite:
240 passed. Human acceptance remains pending.

Task 012 R24 is complete. Pin and marker edits preserve parser-accepted line
terminators; init preserves the heading line style. Real-Git CLI coverage checks
all accepted separators, mixed endings, exact edits, no-ops, init and lifecycle.
Full Systura suite: 237 passed. Human acceptance remains pending.

Task 012 R23 is complete. Refines cycle errors identify the detected closing
edge. Real-Git multiple-parent tests verify consistent diagnostic attribution,
no partial graph and nonmutation; deep-chain coverage remains. Full Systura
suite: 235 passed. Human acceptance remains pending.

Task 012 R22 is complete. Refines cycle validation uses an explicit traversal
stack and constant-time active membership. Real-Git 1,101-node chain/cycle tests
verify complete graph export, attributed errors and nonmutation. Full Systura
suite: 234 passed. Human acceptance remains pending.


Task 012 R21 is complete. Git snapshots validate scan-ancestor modes before
leaf filtering and retained adoption classification. Real-Git regressions cover
staged, HEAD, repaired retained history and independent roots, with read and
revision preview/apply refusal without mutation. Full Systura suite: 233 passed.
Human acceptance remains pending.

Task 012 R20 is complete. Shared validation rejects symlinked model indexes
before current absence and retained adoption classification. Real-Git regressions
cover all seven index paths and independent symlink-only retained roots, including
read and revision preview/apply refusal without mutation. Full Systura suite:
232 tests passed. Human acceptance remains pending.

Task 012 R19 recovery path-type follow-up is complete. Recovery rejects non-regular
leaves and symlink/non-directory ancestors before reading journaled files or writing
rollback bytes; absent-path rollback remains supported. Bounded real-Git regressions
pass; full Systura suite: 230 tests passed. Human acceptance remains pending.

Both R18 review follow-ups are complete: unavailable current Git blobs return
attributed errors, and non-regular working model paths/scan ancestors are rejected
without opening FIFOs. Full Systura suite: 228 tests passed. Human acceptance
remains pending. See task 012 implementation.md for evidence.

Task 012 review follow-ups T19/R14 are complete. The numbered CLI validates saved
requests before dispatch; maintenance lifecycle scopes are `retire`/`restore`.
Independent shared test-state checks and separated maintenance/navigation suites
cover 220 passing tests. See the task implementation record for evidence.
Human acceptance remains pending. Older planning/tooling-pending notes below are historical.

Implementation review 15 follow-up R15 is complete: writer requests compare the
first manifest with the final capture, bind loaded conflict digests, and use
captured ref object IDs for history. Real-Git boundary regressions cover staged-only,
ref, conflict-file and same-byte replacement races. The full suite passes 221 tests.
Human acceptance remains pending.

Implementation review 16 follow-up R16 is complete: captured writer roots reject
missing/corrupt commit and tag objects with `history-unavailable`; valid blob/tree
refs remain supported. Real-Git preview/apply regressions verify nonmutation and
no journal. The full suite passes 223 tests. Human acceptance remains pending.

R17 retained-subtree follow-up is complete: missing/corrupt independent adoption
roots fail closed for history/preview/apply. Revision/history suites pass 40 tests.
R17 raw read-ref capture is also complete: reads compare raw ref IDs and load
history from captured objects. Real-Git tag/blob/tree races are rejected. Full
Systura suite: 226 passed. Human acceptance remains pending.

- Adoption and orientation: [systure-README.md](../systure-README.md).
- Operational rules: [systura.md](../systura.md); load task-specific details from there.
- Requirements, decisions, and qualities: [development index](../systura/INDEX.md).
- Task status and history: [Munera plan](../munera/plan.md).

Keep execution history and verification evidence in Munera, not this bootloader.

### Systura viewer — proposed requirements

[Viewer model](../systura/systura-viewer/INDEX.md) adds VIEW-R1–R13 at revision 1,
with 12 unpinned Refines edges. Separate from the CLI and EventStorming viewer.
Scope: graph/list/detail exploration, structural and direct-freshness inspection,
and explicit no-source-change reconciliation of one stale Depends on/Addresses pin.
Initial confirmation requires committed non-pending endpoints, an affirmative local
judgment, preview/apply, and a separately authorized commit for durability.
Semantic-UI principles govern context, representation, priority, accessibility,
loading/failure states, and capability boundaries. Deployment, coherent cross-command
capture, authorization design, and review-prose authoring remain open.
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
Current Python tools still reject pins/Refines; don't use old checks as conformance
proof. [CLI product requirements](../systura/systura-cli/INDEX.md) CLI-R1–CLI-R15
are committed through `70ca6a6`.

[Task 012](../munera/open/012-systura-material-revision-tooling/design.md) now maps
CLI-R8–CLI-R15 to R19–R27, including discovery, complete read-only graph export and
Refines validation. R19/R24/R25 advance to revision 2; new R26/R27 and D32 start at 1.
Other trace-only edits retain revision. D32 adds captured-catalog projections without
replacing D27's query/authoring roles. Addresses links remain unassessed; don't silently
pin revised/pending targets. See task product-allocation.md for scope and review.
[Plan contracts](../munera/open/012-systura-material-revision-tooling/plan.md) now
resolve all 11 attributed plan-review follow-ups; P1 is checked, implementation S1–S7
remains unchecked. A subsequent ambiguity review added two follow-ups in
[design-steps](../munera/open/012-systura-material-revision-tooling/design-steps.md):
retained-read pending context is now frozen (required repository-wide current validation);
reindex working-only preparation and pre-/post-repair pending are also frozen.
Both P2 follow-ups are checked; their real-Git cases remain planned, not executed.
No tooling implementation or runtime conformance claim yet.
No compatibility adapter, viewer, graph filtering/write-back, or live-issue
reconciliation. Existing unresolved bases/assessment history are preserved.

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
