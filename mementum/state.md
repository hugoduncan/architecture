# Working state

## Start here

- [Systura rules](../systura.md): required for system development.
- [Development model](../systura/INDEX.md): requirements, decisions, and qualities.
- [Munera plan](../munera/plan.md): task status, review limits, and next work.
- [Ramora index](../ramora/INDEX.md): subject documentation; the architecture model
  is under `ramora/system-design/`.
- [Skill vocabulary](../skills/terminology.md): shared terminology and method mappings.

## Systura

The standalone [`extract-task-decisions`](../.psi/workflows/extract-task-decisions.md)
workflow records evidenced project choices from Munera tasks in Systura. It checks
for duplicates and conflicts, leaves model edits pending and uncommitted, and does
not change `task-lifecycle` or imply approval.

[R28](../systura/systura/requirements/R28-scope-the-protocol-to-single-developer-use.md)
adds the protocol model's operating context: one developer on a non-shared computer,
with no expected multi-user writes. Local editors, Git, and automation may still
act on the repository. D33 now leaves concurrency behavior to implementations; the
standalone protocol no longer mandates locks, serialization, exact-input race checks,
or journals. Identity, review judgments, pending state, and valid-result rules remain.

The [Python CLI](../systura/systura/revision-tooling.md) implements material
revisions, pinned local review, unpinned Refines links, relationship discovery,
maintenance, and read-only graph export. Its
[product model](../systura/systura-cli/INDEX.md) requires prototype maturity.
Structural validity and pin freshness do not establish approval; graph export
alone does not provide review evidence.

The [Systura viewer](../systura/systura-viewer/INDEX.md) has an implemented
[read-only prototype](../viewer/README.md): local Python service, packaged browser
assets, search, literal detail, relationship traversal, and manual refresh through
public CLI graph/node reads. VIEW-D4–D10 and VIEW-D12 record stack, transport, lifecycle, CLI,
presentation, rendering, HTTP safety, and Chromium choices; Addresses links remain
unassessed. Task 014 records real-process/browser evidence and preservation checks.
VIEW-R11 revision 2 requires basic accessibility only; VIEW-D12 replaces retired
VIEW-D11. Spoken screen-reader checks are not required. Bounded offline acceptance
passes: operation without external networking, packaged assets, local CLI reads,
and repository preservation. Task 014 is ready for implementation review. Browser
background requests and resolver probes are outside task scope. No full viewer
conformance is claimed.

Review and writes remain deferred. VIEW-D2 selects same repository/worktree and
edge, unchanged old pin and endpoint revisions, and committed non-pending endpoints
before confirmation. Public-interface binding of those checks still needs work.
VIEW-D3 selects a secret write-request token and localhost by default; token delivery
and lifetime remain open. Git tools retain diff, staging, and commit work.

[Task 013](../munera/open/013-systura-cli-operation-lock/design.md) implements
[CLI-D1](../systura/systura-cli/decisions/CLI-D1-use-one-operation-lock-and-atomic-file-replacement.md):
all repository CLI operations share the existing stable worktree lock, including
reads and previews. Busy operations return `writer-busy`; unfinished journals block
all operations except recovery. Atomic replacement and multi-file recovery remain.
Locks do not span human review or coordinate editors/Git/other worktrees. Changes
and test evidence are recorded in the task, not a new protocol concurrency mandate.

## EventStorming viewer

The [implemented viewer](../skills/event-storming/viewer/README.md) opens locally
in a browser without a build or server. It supports read-only board/list/detail
inspection, filtering, navigation, JSON import, and unchanged-board export.
It has no approval workflow or persistence across reloads. It is separate from
the Systura viewer. See its [architecture](../ramora/event-storming-viewer.md)
and [data format](../skills/event-storming/viewer/data-format.md).

## KAOS

The [Systura KAOS model](../systura/kaos-skill/INDEX.md) is authoritative; the
[KAOS analysis view](../ramora/kaos-skill-kaos-analysis/INDEX.md) is an independent
draft. Findings require a separately requested reconciliation pass before model
updates. See the [output boundary](../skills/kaos/output-boundary.md) and
[reconciliation status](../systura/kaos-skill/reconciliation-status.md) for the
unresolved KAOS-D3 conflict. The skill's
[five-case evaluation](../skills/kaos/evaluation.md) remains unexecuted.
