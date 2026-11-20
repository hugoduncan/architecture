# Working state

## Start here

- [Systura Decisions rules](../systura-decisions-protocol.md): required for system development.
- [Systura family](../systura/INDEX.md): independent protocol boundaries and model entry points.
- [Decisions models](../systura/decisions/INDEX.md): requirements, decisions, and qualities.
  Current storage is `systura/decisions/`; the protocol model is
  `systura-decisions-protocol`. Retained states keep original paths, model metadata,
  and exact content; current writes use only the new root.
- [Munera plan](../munera/plan.md): task status and next work.
- [Ramora index](../ramora/INDEX.md): subject documentation; the architecture model
  is under `ramora/system-design/`.
- [Skill vocabulary](../skills/terminology.md): shared terminology and method mappings.

## Systura Entities

[Task 018](../munera/open/018-independent-entity-model-protocol/design.md) designs
Systura Entities, independent of Systura Decisions within the Systura family. Several purpose-bounded models can
coexist for one subject and evolve independently of decision models. Selected:
short semantic model IDs and full prefixed entity IDs (e.g. SYSFCA-publication),
model-local links/vocabulary, and explicit membership. Whole-model material revisions
cover the header, entities, links, and local vocabulary (EM-D4). EM-D5 selects
Decisions-style revision numbers: non-material edits may retain a number, edits
are pending until committed, and retained Git commits identify exact occurrences.
No independent entity revisions or separate publication operation are introduced.
The [development description](../systura/decisions/entity-model-protocol/INDEX.md) records
EM-R1–R3 and EM-D1/EM-D3–D22. EM-D6 makes changed assertions, membership, or
interpretation material, with separate identity checks. R29 and the UUID choice
EM-D2 are retired. EM-D7 selects whole-model retirement/restoration with revision
advances, separate Git commits, and no independent entity retirement. Retired models
remain discoverable and editable. EM-D8 matches Decisions retrieval at model scope:
current/history/resolve, exact commit selection, and failure on incomplete history.
EM-D9 requires explicit replica review and stops on identity/material allocation
conflicts without automatic repair. EM-D10 selects ID-at-model-revision citations
with separate exact-commit context; model-local links remain bare full IDs. EM-D11
selects Markdown definitions, local vocabulary, derived TSV indexes, and whole-model
archive placement under `systura/entities/`. EM-D12 selects fixed-column headerless
UTF-8 TSV indexes, including relationship decomposition-key fields. EM-D13 selects
fixed model/entity fields with substantive prose and model-only revisions. EM-D14
selects typed model-local vocabulary sections. EM-D15 selects headed relationship
entries with optional scope/condition prose. EM-D16 selects ASCII token grammar and
exact managed paths, without silent normalization. EM-D17 requires explicit external
repository context with consumer-selected packaging and no implied access permission.
EM-D18 closes the initial six-relation set and rejects unknown tokens. EM-D19 selects
scoped read-only discovery with explicit state and no silent catalog repair. EM-D20
selects preview/apply maintenance with explicit semantic review, safe reindexing,
and bounded navigation repair. EM-D21 separates structural, change/history, and
semantic validation with scoped evidence and incomplete outcomes. EM-D22 selects
standalone modular publication. The [specification](../systura-entities-protocol.md)
and examples now exist; requirement coverage and publication review remain open.
The [DCLI model](../systura/entities/decisions-cli/model.md) describes all
three Decisions CLI entry points and shared services: 29 entities, 90 relationships.
Revision 2 corrects reindex lifecycle and symlink-capture claims from review;
see [correction evidence](../munera/open/018-independent-entity-model-protocol/implementation/whole-cli-model-corrections.md).
The independent [SCLI model](../systura/entities/cli-boundary/model.md) retains its
shared-boundary scope: 14 entities, 21 relationships. DCLI does not import SCLI entities.
See [whole-CLI evidence](../munera/open/018-independent-entity-model-protocol/implementation/whole-cli-model-trial.md)
and [boundary evidence](../munera/open/018-independent-entity-model-protocol/implementation/cli-model-trial.md)
for scoped validation and limits. The initial recorded models are DCLI revision 2 and SCLI revision 1.
No Entities tooling implementation is claimed. Task 017 closed as superseded.

## Systura Decisions

[D38](../systura/decisions/systura-decisions-protocol/decisions/D38-separate-protocol-paths-within-the-systura-family.md)
records the family-path migration in [task 020](../munera/closed/020-decisions-family-storage-layout/design.md).
D36/D37 replace D1/D2 storage choices; D1/D2 are retired. Incoming D2 pins are
unchanged and need review. Full regression and migration checks pass; see the
task verification record for evidence. Task 020 is closed; relationship review
is separate from implementation publication.

[D35](../systura/decisions/systura-decisions-protocol/decisions/D35-call-the-decisions-grouping-scope-a-model.md)
selects model rather than entity for the Decisions grouping scope. CLI results now
use `systura/2` and `model`; bundled viewer consumers and filters agree. [Task 019](../munera/closed/019-decisions-model-scope-terminology/design.md)
has implemented optional legacy/preferred declarations, the coordinated result
boundary, and maintained guidance. Preservation and integration checks pass; the
implementation review is complete and the task is closed. Same-named scopes
in Decisions and Entities are not implicitly linked.

The standalone [`extract-task-decisions`](../.psi/workflows/extract-task-decisions.md)
workflow records evidenced project choices from Munera tasks in Systura. It checks
for duplicates and conflicts, leaves model edits pending and uncommitted, and does
not change `task-lifecycle` or imply approval.

[R28](../systura/decisions/systura-decisions-protocol/requirements/R28-scope-the-protocol-to-single-developer-use.md)
adds the protocol model's operating context: one developer on a non-shared computer,
with no expected multi-user writes. Local editors, Git, and automation may still
act on the repository. D33 leaves concurrency behavior to implementations; the
standalone protocol does not mandate locks, serialization, exact-input race checks,
or journals. It does specify identity, review judgments, pending state, and
valid-result rules.

The [Python CLI](../systura/decisions/systura-decisions-protocol/revision-tooling.md) implements material
revisions, pinned local review, unpinned Refines links, relationship discovery,
maintenance, and read-only graph export. Its
[product model](../systura/decisions/systura-cli/INDEX.md) requires prototype maturity.
Structural validity and pin freshness do not establish approval; graph export
alone does not provide review evidence.

The [Systura viewer](../systura/decisions/systura-viewer/INDEX.md) has an implemented
[read-only prototype](../viewer/README.md): local Python service, packaged browser
assets, Working/HEAD selection, facets, summary/neighborhood views, findings,
literal detail, retained history, link evidence, and manual refresh through six
fixed public CLI reads. Task 016 implements B2 independently scrolling panes, a findings drawer, type
filters, selectable neighborhoods, top-level cards, a fixed model map, and width
rails. Desktop/narrow model-scale measurements and automated keyboard checks pass;
narrow pages still require long scrolling. VIEW-D23–VIEW-D29 record these choices;
VIEW-D24 replaces retired VIEW-D18 and retains model-summary filters. Reviewable
links remain unassessed. See task 016 implementation notes for evidence limits.
Separate observations retain their own provenance; evidence
agreement is not approval. Task 015 has completed basic accessibility checks and records its eight choices
in VIEW-D13–VIEW-D20; task handoff validation is complete. VIEW-D4–D10 and VIEW-D12 record stack, transport,
lifecycle, CLI, presentation, rendering, HTTP safety, and Chromium choices; Addresses
links remain unassessed. VIEW-R11 requires basic accessibility only; spoken
screen-reader checks are not required. Offline operation is verified as: no external
networking needed, packaged assets, local CLI reads, and repository preservation.
Browser background requests are not covered. No full viewer conformance is claimed.
[VIEW-D22](../systura/decisions/systura-viewer/decisions/VIEW-D22-inject-nullable-read-infrastructure.md)
records injectable read transport and clock dependencies with explicit disabled
states; narrow driver checks supplement real transport and entry-barrier tests.
For viewer tasks after task 015,
[VIEW-D21](../systura/decisions/systura-viewer/decisions/VIEW-D21-limit-verification-of-prototype-viewer-tasks-to-a-test-budget.md)
sets a prototype test budget. Use pure logic tests, contract and HTTP-policy tests,
and a small browser smoke set. Keep direct evidence for preservation and write
safety. Do not write one browser test for each acceptance clause.

Review and writes remain deferred. VIEW-D2 selects same repository/worktree and
edge, unchanged old pin and endpoint revisions, and committed non-pending endpoints
before confirmation. Public-interface binding of those checks still needs work.
VIEW-D3 selects a secret write-request token and localhost by default; token delivery
and lifetime remain open. Git tools retain diff, staging, and commit work.

The CLI implements
[CLI-D1](../systura/decisions/systura-cli/decisions/CLI-D1-use-one-operation-lock-and-atomic-file-replacement.md):
all repository CLI operations share one stable worktree lock, including reads and
previews. Busy operations return `writer-busy`; unfinished journals block all
operations except recovery. Writes use atomic replacement and multi-file recovery.
Locks do not span human review or coordinate editors/Git/other worktrees. This is a
CLI choice, not a protocol concurrency mandate.

## EventStorming viewer

The [implemented viewer](../skills/event-storming/viewer/README.md) opens locally
in a browser without a build or server. It supports read-only board/list/detail
inspection, filtering, navigation, JSON import, and unchanged-board export.
It has no approval workflow or persistence across reloads. It is separate from
the Systura viewer. See its [architecture](../ramora/event-storming-viewer.md)
and [data format](../skills/event-storming/viewer/data-format.md).

## KAOS

The [Systura KAOS model](../systura/decisions/kaos-skill/INDEX.md) is authoritative; the
[KAOS analysis view](../ramora/kaos-skill-kaos-analysis/INDEX.md) is an independent
draft. Findings require a separately requested reconciliation pass before model
updates. See the [output boundary](../skills/kaos/output-boundary.md) and
[reconciliation status](../systura/decisions/kaos-skill/reconciliation-status.md) for the
unresolved KAOS-D3 conflict. The skill's
[five-case evaluation](../skills/kaos/evaluation.md) remains unexecuted.
