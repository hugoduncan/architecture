# Working state

## Systura protocol and self-description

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
lengthen only using verified original-commit evidence. No production resolver added.

D12 restates the unchanged version/lifecycle obligations: every requirement content
change and every Unknown resolution requires a new recorded version; continuing
requirements retain logical IDs. Material established decision/quality changes still
require replacements. Git retains prior states; uncommitted changes are pending.
D8's fields remain unchanged. Document authority remains selected by D10.

The protocol's [version procedure](../systura-protocol/versioning.md) and independent
[development procedure](../systura/systura/working-with-versions.md) now use compact
references. Relationship grammar remains unchanged; assessment references belong
outside Relationships. Navigation title/path duplication, assessment storage, and
automatic currency detection remain gaps. No prototype ledger was adopted.

Task [007](../munera/open/007-systura-revision-prototype/design.md) remains open for
review. Its isolated [prototype](../experiments/systura_revisions/USAGE.md) compares
document/graph authority: ten paired scenarios produced identical ledgers. See
[results](../systura/systura/revision-prototype.md). Both avoid incoming-link edits;
there is no measured human-maintenance or retrieval saving. The prototype ledger is
retained history, not a cache. Single-writer checkpoints and arbitrary prose links
remain limitations. The attempted delegated review was interrupted.

Latest compact-reference validation: 30/30 tests, 65 relationships, 35 Systura
Markdown files below 1,000 words, 114 resolving relative links, matching independent
procedure/relationship copies, clean diff whitespace. Read-only Git checks resolved
D7 at pre/post-retirement commits using historical indexes, without an authored path.
These checks do not implement or prove full resolver behavior. Run
`python3 scripts/systura_relationships.py build`, then `check`; no automatic hook.
Task [006](../munera/open/006-systura-relationship-discovery/design.md) remains open;
these changes do not replace its implementation evidence. Q1/Q2 still have no full
measurement results or numeric targets.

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
