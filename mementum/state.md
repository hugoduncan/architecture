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

## EventStorming viewer requirements

[Draft requirements](../ramora/event-storming-viewer/requirements.md) applies
`skills/problem-frames` to desired viewer behavior, not the example business.
Linked context and frame-analysis documents define domains, controlling/shared
phenomena, assumptions, proposed world requirements, subproblems,
interface specifications, counterexamples, and composition obligations. Requirements
are not stakeholder-approved; existing implementation and tests are evidence of
behavior, not proof of need or satisfaction of the new requirements. No new tests
were run. User confirmed inspection plus approval, excluding board editing.
No task or code changes were made for this document-only skill application.

## Approval scope

The user confirmed inspection-only board handling plus approval capability.
[Approval analysis](../ramora/event-storming-viewer/requirements/approval.md) adds
proposed R9–R13, D7/P9–P11/A6, SP5, and CO5–CO7: separate review records, explicit
confirmation, exact snapshot/scope binding, attribution limits, withdrawal/history,
and export/reload. Board assertions remain immutable. Approval is not implemented.
The user confirmed authoritative approval without authentication or identity
verification (S6). Authority derives from trusted review policy, not verified
attribution. Snapshot/scope binding still matters; no identity assurance or
non-repudiation is promised. Other detailed policies remain proposals: approval
scope/meaning, withdrawal, conflicting records, and retention need agreement.
Requirements, context, frame analysis, and design index reflect the confirmed
scope. This is documentation work only; no runtime tests or code changes.

## KAOS analysis

[KAOS model](../ramora/event-storming-viewer/requirements/kaos.md) refines R1–R13
without replacing the Problem Frames records. Linked documents cover domain/agent
models, operations/evidence, and obstacles/decisions. KG4–KG12 are software leaves
assigned to the viewer; KE1–KE4 explicitly assign browser, reviewer, and policy
expectations. Authority without identity checks remains confirmed; no authentication
alternative is reintroduced. Approval remains unimplemented.

First unresolved decision: whole-board versus explicit partial approval scope and
its meaning. Both are unselected alternatives. Withdrawal/conflict rules, retention,
and operating-envelope targets also need agreement. Checks found all requirement
traces and software-leaf operation/check links; all documents are below 1,000 words
and relative links resolve. No runtime tests, formal proof, or stakeholder
validation performed. No tasks/code changed.

## Viewer domain vocabulary

[Domain vocabulary](../ramora/event-storming-viewer/domain-vocabulary.md) consolidates
board/inspection concepts, EventStorming constructs, evidence/review distinctions,
and approval/handoff terms with source codes and requirement traces. It links from
the viewer index and requirements. Use it to distinguish accepted from approved,
source review from approval status, event type from occurrence, and approval scope
from filtering. It preserves authoritative approval without identity checks and
leaves scope, withdrawal/conflict policy, binding algorithm, and retention open.
Documentation only; no implementation changes or runtime tests.

## Proposed usability redesign

[Redesign](../ramora/event-storming-viewer/design.md) is separate from the current
implementation description in the viewer index. It responds to the user's usability
concern with synchronized board/list/inspector views, explicit search results,
orientation and navigation history, readable detail, keyboard/narrow-screen flows,
and deliberate authoritative approval. Linked inspection, approval/state, and
validation documents detail the proposal. Source-observed UI limits are distinct
from hypothesized user effects; no new browser measurements or user study ran.

Approval scope/meaning remains open; whole-board-first and a versioned review
package are recommendations, not accepted policies. Authentication remains excluded.
Candidate six-part usability scenarios include unaccepted targets and proposed
checks. Implement inspection improvements before approval policy-dependent work.
No code or task changes; this is a documentation-only proposal.

## Viewer overview location

The viewer overview now lives at
[ramora/event-storming-viewer.md](../ramora/event-storming-viewer.md), with supporting
documents remaining in `ramora/event-storming-viewer/`. Incoming and outgoing
relative links were updated. Earlier task implementation notes retain their
historical creation paths.

## Redesign implementation task

[Task 004](../munera/open/004-event-storming-viewer-redesign/design.md) plans the
inspection/usability redesign and authoritative approval implementation, guided by
system-design purpose/context → decisions → responsibilities → quality evidence.
All four Munera artifacts exist; execution checklist is entirely open. It is first
in munera/plan.md; tasks 001–003 remain unchanged, awaiting review.

Inspection work can proceed first. G1–G3 require approval scope/meaning,
withdrawal/conflicts, and retention/package policy; G4 requires a reviewed snapshot
identity and versioned review contract. These gate approval implementation. G5
requires agreement on usability targets and supported environments. Neither task
creation nor the recommended whole-board-first design settles those decisions.
No implementation or runtime tests performed during task creation.

Design follow-up: G5 blocks formal AC7 acceptance evaluation, not inspection
implementation or exploratory checks. Prior provisional results require applicability
review against agreed criteria, affected reruns, and missing evidence before acceptance.
Stakeholder targets remain unselected; no runtime implementation changed.
Both design follow-ups are complete: task and approval/state proposal retain
structural/schema and explicit-reference admission checks, not business-truth
validation. The task implementation notes record the existing validator's boundary
and lack of snapshot freezing/copying for the next implementation pass.
