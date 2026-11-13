# Working state

## Systura protocol and self-description

The protocol is [systura.md](../systura.md) plus supporting field and relationship
specifications under `systura-protocol/`. The independent development description
starts at [systura/INDEX.md](../systura/INDEX.md). Neither representation depends on
the other for completeness or takes precedence; reconcile discrepancies explicitly.
[R5](../systura/systura/requirements/R5-preserve-independent-completeness.md)
now requires independent completeness; D9 addresses it without changing its choice.
[R6](../systura/systura/requirements/R6-detect-outdated-information.md) now requires
outdated-information/dependency-review detection, including Unknown resolution.
[R7](../systura/systura/requirements/R7-minimize-mechanical-maintenance.md) requires
avoiding repeated manual bookkeeping. Both are independently stated in the protocol's
[evolution requirements](../systura-protocol/evolution-requirements.md); current
rules explicitly do not yet meet them.
The [evaluation](../systura/systura/evolution-evaluation.md) recommends stable logical
IDs with distinguishable revisions and dependency assessments, prototyping document
and graph-authoritative variants before adoption. A temporary fixture confirmed
Unknown completion passes the unchanged structural checker without changing edges;
a title change requires incoming-label repair. This is not a Q2 benchmark or a
measured savings claim. No replacement identity policy or graph architecture has
been adopted. Validation: 39 relationships, 14/14 tests, 64 resolving relative links,
27 Markdown files below 1,000 words, R0–R7 required headings, clean diff whitespace.
Task [007](../munera/open/007-systura-revision-prototype/design.md) now implements an
isolated [revision prototype](../experiments/systura_revisions/USAGE.md). Read its
[results](../systura/systura/revision-prototype.md): ten paired scenarios produced
identical ledgers for document and graph authority. Navigation links follow logical
IDs; assessment links pin both source and target revisions. Review outcomes live
outside proposition revisions. Document authority avoided incoming-link edits too;
[D10](../systura/systura/decisions/D10-maintain-document-authority.md) now records the
user's decision to maintain document authority. Proposition content and declared
relationships stay authoritative in Markdown definitions; graphs and navigation
views remain derived. The protocol independently states this choice. Production
revision formats, assessment persistence, and identity changes remain undecided;
this does not adopt the prototype ledger or establish R6/R7 satisfaction.
Authority-decision validation: 45 relationships, 28/28 tests, 30 Systura Markdown
files under 1,000 words, 79 resolving relative links, D10 mandatory fields, clean
`git diff --check`. The ledger is retained history, not a rebuildable cache. Checkpoint gaps, single-writer persistence,
arbitrary prose links, and conservative title invalidation remain limitations.
Validation: 28/28 tests (14 new), CLI smoke, reproducible comparison JSON, 39 production
relationships; 34 reviewed Markdown files below 1,000 words and 70 resolving links.
A delegated review attempt was interrupted; no independent review claim. Task 007
is open for review. Production identity rules remain unchanged.
D1, D2, D7, and D8 now spell out storage, lifecycle, and
fields rather than relying on the protocol for missing content. Relationship
specifications are intentionally separate copies; review both when rules change.

Resolving `Unknown` retains identity, including initially unknown choices,
obligations, and assessment methods. A simultaneous material change to an already
established value still requires replacement. This clarifies D7/D8 without retiring
them. Repository-wide IDs, archive/replacement rules, and exact first-line identity
remain unchanged. Active means only not retired; Git preserves historical text.

Q1 assesses retrieval tool-response tokens conditional on answer adequacy.
[Q2](../systura/systura/qualities/Q2-maintenance-cost.md) assesses maintenance time,
coordinated edits, validation failures, and repair iterations for rename,
Unknown-resolution, retirement, replacement, restoration, and dual-representation
changes. Neither quality has measured results or numeric targets.

Regenerate relationships with `python3 scripts/systura_relationships.py build`,
then `check`; no automatic hook exists. This documentation update validated 34
relationships, 14/14 tests, required headings in 16 definitions, and 50 resolving
relative file links outside fenced examples. All 22 Systura Markdown files are
under 1,000 words. Structural checks do not establish semantics or satisfaction.
No tooling changes were made. Task [006](../munera/open/006-systura-relationship-discovery/design.md)
remains implemented and open for review; these later documentation changes do not
replace its original implementation evidence.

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
