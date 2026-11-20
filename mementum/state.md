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

[Systura Entities](../systura-entities-protocol.md) is a standalone specification for
independently maintained, purpose-bounded models. The
[development description](../systura/decisions/entity-model-protocol/INDEX.md) records
EM-R1–EM-R3 and EM-D1/EM-D3–D22. Short semantic model IDs prefix entity IDs;
links and vocabulary are model-local. Whole-model material revisions and retained
Git occurrences separate continuing identity, meaning, and exact content. Storage
is Markdown plus derived TSV under `systura/entities/`, with whole-model retirement.

[Task 018](../munera/closed/018-independent-entity-model-protocol/design.md) has published
rules and examples, clause-level coverage, and a passing independent specification
review. It is closed as completed on user instruction; see
[closure evidence](../munera/closed/018-independent-entity-model-protocol/closure-review.md).
Addresses links remain unassessed. No Entities tooling or runtime conformance is
claimed. Concrete cross-protocol citation embedding remains outside that task.

The [DCLI model](../systura/entities/decisions-cli/model.md) historically describes all three
Decisions CLI entry points and shared services: 29 entities, 90 relationships.
Revision 2 corrects reindex lifecycle and symlink-capture claims from source review.
It predates task 022; saved-preview/token responsibilities are not current runtime
evidence. See the [historical-scope notice](../systura/INDEX.md).
The independent [SCLI model](../systura/entities/cli-boundary/model.md) retains its
shared-boundary purpose: 14 entities, 21 relationships. Initial recorded revisions
are DCLI 2 and SCLI 1 at ea906f1; neither imports the other's definitions. See
[trial correction evidence](../munera/closed/018-independent-entity-model-protocol/implementation/whole-cli-model-corrections.md)
for verification limits. Trial history validation remains incomplete. Task 017 is
closed as superseded, not implemented.

## Systura Decisions

[CLI-D3](../systura/decisions/systura-cli/decisions/CLI-D3-use-one-cli-with-explicit-protocol-command-groups.md)
selects one public CLI with explicit `decisions` and `entities` command groups,
separate protocol logic, and room for later cross-protocol operations such as analysis.
Task 024 adds `scripts/systura.py` with `decisions review|maintain|relationships`
routing and hierarchical help. Legacy capability modules reject direct execution.
The viewer now uses the unified entry for all six reads; focused viewer and storage
regressions pass. Caller migration and bounded preservation verification are complete. CLI-D5/CLI-D6
record unified routing; CLI-D4 is retired at revision 2. UCLI revision 1 now models the unified route with 9 entities and 19 local links;
bounded structure/source checks pass and historical DCLI/SCLI content is unchanged.
Maintained guidance uses the unified grammar; final acceptance verification passes (358 CLI/contract tests and 24 viewer
process/preservation/launcher tests). Implementation review remains separate. Entities tooling is not implemented.
Task 023 introduced
positional `decisions` on the now-retired entry routes. That transitional interface is no longer supported.
[CLI-D4](../systura/decisions/systura-cli/decisions/archived/CLI-D4-require-explicit-decisions-selection-on-current-entry-points.md)
records this breaking transition; Entities and analysis are unsupported.

[D39](../systura/decisions/systura-decisions-protocol/decisions/D39-leave-authorization-policy-to-adopting-workflows-and-tools.md)
separates authorization policy from protocol semantics. The protocol assigns reviewer
selection, confirmation, and Git permission to adopting policies; explicit judgments,
validation, and pending-state rules remain. CLI/viewer/workflow gates are unchanged.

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

CLI-D2 selects optional preview and direct apply, replacing CLI-D1 and D14.
Task 022 now implements direct `--apply` across all three entry points; saved-token
transport is removed. Test migration and maintained guides are complete. All 331 bounded CLI/viewer-contract
tests and 18 viewer-process tests pass. Implementation acceptance review is complete;
[task 022](../munera/closed/022-simplify-cli-approval-flow/design.md) is closed as completed
on user instruction. Implementation review and knowledge extraction are complete.
The CLI retains the coordination mechanism of
[CLI-D1](../systura/decisions/systura-cli/decisions/archived/CLI-D1-use-one-operation-lock-and-atomic-file-replacement.md):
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
