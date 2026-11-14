# Working state

## Systura protocol and self-description

The user clarified the README/protocol boundary after the standalone rewrite
(`5ceebb3`). [systure-README.md](../systure-README.md) (exact requested spelling)
now holds adoption, orientation, optional tooling, maturity/AI disclosure, and Systura
evaluation guidance. It is outside the protocol and must not supply operational rules.
[R17](../systura/systura/requirements/R17-make-protocol-standalone-and-mechanistic.md)
and [D9](../systura/systura/decisions/D9-keep-protocol-and-development-description-independent.md)
now explicitly require adopter-only operational content and context-efficient,
task-directed loading. This clarifies the documentation boundary, not runtime behavior.

[systura.md](../systura.md) is now a short record/discovery entry point with operation
links. [Lifecycle](../systura-protocol/lifecycle.md) holds lifecycle/authority detail.
Fields, attachments, relationships, and reviews are condensed without dropping
operational obligations. Removed protocol-maintainer standalone-specification and
evolution-requirements overview pages; README retains maintainer/evaluation guidance,
and version/review/maintenance rules retain operational obligations. D9's implementation
status reflects this clarification. Protocol word count falls from 7,726 to 5,381;
entry point from 808 to 295. These are word counts, not measured LLM token savings.
Isolated-copy validation: 12 files, 45 resolving internal links, all below 1,000 words,
no README/script dependencies. 131 relationships and 14 structural tests pass; fresh
adopting-repository smoke test passes build/check/current/report/reindex using copied
protocol and six modules only. Pre-commit report showed D9/R17 pending, 11 unchanged events,
and no pending assessment changes. Independent review found one ambiguity: attachment
editing must remain permitted; immutability applies to committed review events. Fixed
that wording; reviewer found no other concrete operational omissions or isolation gaps.

The prior standalone rewrite passed 103 tests, 131 relationship checks, and independent
review after fixing recovery/current-result drift and restoring evaluation measures.
Its prototype history remains [development evidence](../systura/systura/protocol-prototype-background.md).
The user authorized committing the README/context pass, which changes no runtime code
or assessment events. R17 and D9 will need review against committed versions; no
judgments were authored. Retired-source governance blocking, normative-support tracking, and
abbreviation repair remain explicitly unspecified.

Task [010](../munera/closed/010-systura-relation-aware-review-tooling/design.md) is
accepted and closed at the user’s request on 2026-11-13; implementation commit
`b250f5d`. No live judgments were authored. [Acceptance matrix](../munera/closed/010-systura-relation-aware-review-tooling/acceptance-matrix.md)
maps every R11–R16 criterion. 103 unittest cases pass (89 existing + 14 real-Git
relation-aware cases); 129 relationships validate. All 11 live assessment JSON
files are byte-identical to the pre-pass SHA-256 manifest.

`scripts/systura_review.py assess` now writes schema 2, with explicit
`--relation depends-on|addresses` defaulting to depends-on. Schema 1 loads as
Depends on without modifying bytes or returned objects. Typed predecessor streams
isolate validity and appropriateness. `check` retains dependency-only fields and
0/1/2 exits plus `scope: "depends-on"`; all-event integrity/durability guards remain.
`report` exposes dependencies and direct reconsiderations, current refs, lifecycle,
tip/uncommitted-tip IDs, typed inactive edges, and unresolved retired-source blocking.
It has no `clean`, and exits 0 for a valid report even with outstanding needs, 2 on
errors. Historical inactive report edges include never-assessed assertions from HEAD
ancestry; check retains its legacy inactive-pair projection. Retention now compares
raw Git blob hashes (newline normalization must not hide byte mutations).

Both usage representations and D16 implementation status are updated. Older tools
do not support schema-2 events. Retired-source governance blocking, normative-support
tracking, abbreviation repair, and semantic validation remain unresolved/outside scope.
Pre-commit live read-only report: 28 dependencies, 50 reconsiderations, 11 committed
events; pending D10/D12/D13/D16/R10 includes parent-reviewed implementation-status
corrections, not new live judgments. Independent runtime review found no actionable issues. Report exit 0 is not clean; dependency check exits 1.
No universal satisfaction or measured benefit is claimed. Task closure does not approve review streams or resolve deferred policy; do not
bulk-assess to make reports clean.

[R10](../systura/systura/requirements/R10-identify-decisions-needing-reconsideration.md)
now requires reconsideration of every explicit Addresses relationship whenever its
requirement acquires a new version, including wording corrections and Unknown
resolution. Record both endpoint versions and outcomes; missing review is unassessed.
No Depends on assertion is necessary, and no validity, satisfaction, or transitive
impact is inferred. Retired decisions remain visible; whether their outstanding
reviews block a current-governance check is explicitly unresolved. The independent
[protocol requirement](../systura-protocol/evolution-requirements/decision-reconsideration.md)
contains the same obligations. D16 now selects relation-aware immutable reviews: streams include relation type;
schema 2 adds `relation` while schema 1 remains Depends on without rewriting.
Addresses uses appropriate/not-appropriate judgments, with review required when
either endpoint changes. D13 is retired with historical references preserved.
D4 clarifies Addresses without a grammar change; D10/D12 point to the successor.
Task 010 now implements those runtime extensions; dependency check remains scoped.
Protocol design: [relation-aware reviews](../systura-protocol/relation-aware-reviews.md).
Validation: 98 relationships and 14 structural tests pass. Decision/documentation
changes record the selected design; no assessments were written or migrated.

Protocol: [systura.md](../systura.md) and `systura-protocol/`. Independent development
representation: [systura/INDEX.md](../systura/INDEX.md). R5 requires independent
completeness; neither representation takes precedence. Review both when rules change.
D10 selects Markdown document authority; graph and navigation views remain derived.

[R8](../systura/systura/requirements/R8-keep-references-compact.md) now requires compact
references without redundant metadata or guessing.
[D12](../systura/systura/decisions/D12-use-compact-git-version-references.md) replaces
retired D11's reference encoding: author `<ID>@<commit-prefix>`, split at the final
`@`, resolve a hexadecimal unique Git object prefix to a commit internally, and
derive paths from all active/archived indexes at that commit. Full SHAs remain
permitted. Reject ambiguity, missing/non-commit objects, and inconsistent historical
indexes; do not use today's path or peel tags. Abbreviations can become ambiguous;
lengthen only using verified original-commit evidence. D13 supplies the resolver.

D12 now explicitly depends on D2's one-file-per-proposition boundary, in addition
to its indirect dependency through D10. This records an existing design assumption,
not a new version encoding. Git SHAs could support shared files, but that design
would need record-level retrieval and change detection. D12 was committed in
`d814008`; affected dependency assessments still need explicit review.

[R9](../systura/systura/requirements/R9-separate-supporting-evidence-from-proposition-meaning.md)
requires evidence to remain separate from governing meaning.
[D15](../systura/systura/decisions/D15-treat-attachments-as-unversioned-supporting-evidence.md)
selects evidence-only attachments: no Systura IDs/versions or dependency endpoints,
no propagation of attachment bytes/hashes into proposition versions. Git history and
optional evidence-source citations remain permitted. Separate attachment changes do
not revise propositions; editing links/evidence inside a definition still does.
New evidence may require an explicit adverse assessment despite unchanged endpoints.
Normative specifications (such as D4's relationship grammar) are NOT attachments and
must not be reclassified to bypass review. Their automatic tracking remains separate.
Read [attachment rules](../systura-protocol/attachments.md) or the independent
[development copy](../systura/systura/attachments.md). No runtime change was needed;
two real-Git regressions verify attachment isolation and definition-change boundaries.
Validation: 89 tests, 86 relationships, 45 Markdown files under 1,000 words,
168 resolving relative links. No automatic assessments or commits were made.

D12 restates the unchanged version/lifecycle obligations: every requirement content
change and every Unknown resolution requires a new recorded version; continuing
requirements retain logical IDs. Material established decision/quality changes still
require replacements. Git retains prior states; uncommitted changes are pending.
D8's fields remain unchanged. Document authority remains selected by D10.

Retired [D13](../systura/systura/decisions/archived/D13-provide-git-backed-assessment-tooling.md)
records the historical dependency-only baseline, now extended by D16/task 010 in
`scripts/systura_review.py` plus version/assessment modules. Read [usage](../systura-protocol/revision-tooling.md) or its independently
complete [development copy](../systura/systura/revision-tooling.md). Commands:
`current ID`, `resolve ID@prefix [--content]`, `assess SOURCE@prefix TARGET@prefix
--relation depends-on|addresses --outcome VALUE --note ...`, `history`, `check`,
and `report`; optional `--root` precedes
subcommand. JSON output; check exits 0 clean, 1 outstanding/pending, 2 errors.

Current versions use first-parent state transitions, including paths/lifecycle;
merges differing from their first parent create versions. Pending staged/worktree
changes block assessments. Shallow/grafted history is rejected. Assessment events
are immutable JSON under `systura/assessments/`, with compact refs, internal full
identities, outcome/note and explicit predecessor IDs. Multiple tips are conflicts,
not timestamp winners. Publication is atomic with a cooperating-writer lock.
Historical event rewrites/deletions across all HEAD ancestors/merge parents fail;
ignored untracked evidence remains pending. Commit review events to make them durable.
Existing dependencies have now been explicitly assessed; see task 009 below.
Stable-worktree and retained-history limits apply.

Task [008](../munera/open/008-systura-revision-assessment-tooling/design.md) is implemented
and reviewed, awaiting human acceptance. Its final baseline was 62 passing tests,
including 32 real-Git tests. It does not authenticate reviewers, infer supporting-file
changes, or recover discarded ancestry.

Task [009](../munera/open/009-systura-navigation-maintenance/design.md) records explicit
valid compatibility assessments for all 11 pre-existing Depends on edges. Individual
rationales are retained under `systura/assessments/`; three retired-source edges are
historical compatibility reviews, not restored governing choices. Existing assessed
definitions were left unchanged. Events remain pending until committed.

[D14](../systura/systura/decisions/D14-automate-navigation-and-index-maintenance.md)
adds preview-first maintenance via `scripts/systura_maintain.py`: change title/path,
retire, restore, reindex, recover; explicit `--apply` writes. Read
[usage](../systura-protocol/navigation-maintenance.md) before use. Plain relative
inline links and canonical labels are repaired, outgoing links rebased, and indexes
derived from headings/locations. Exact refs and assessment JSON stay untouched.
Unsupported Markdown needs review. Uses Unix flock for apply/recover ownership and
a retained rollback journal; individual writes atomic, multi-file apply recoverable.
No automatic stage/commit, replacement selection, or reassessment.

Initial maintenance review found four defects (old-path ownership, angle destinations,
backtick literals, recovery race); fixed with regressions. Current tests pass in
separate suites: 25 maintenance + 32 review + 14 structural + 16 prototype = 87.
77 relationships validate; 41 Systura Markdown files below 1,000 words; 147 relative
links resolve outside code. Reindex was applied to live indexes and is now idempotent.
Live assessment report: 11 reviewed, two pending D14 dependencies, 11 uncommitted
assessment events. D14 cannot be assessed until its first version is committed.
No measured Q1/Q2 improvement or universal R7/R8 satisfaction is claimed.

Task [007](../munera/open/007-systura-revision-prototype/design.md) remains open for
review; its sequential ledger is historical prototype evidence, not production.
Task [006](../munera/open/006-systura-relationship-discovery/design.md) remains open.
Run `python3 scripts/systura_relationships.py build`, then `check`, for derived edges;
use the separate revision checker for assessment currency. Full R6/R7/R8 satisfaction
is not claimed beyond the implemented declared-dependency behavior.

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
