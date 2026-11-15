# Working state

## Start here

- [Systura rules](../systura.md): required for system development.
- [Development model](../systura/INDEX.md): requirements, decisions, and qualities.
- [Munera plan](../munera/plan.md): task status, review limits, and next work.
- [Ramora index](../ramora/INDEX.md): subject documentation; the architecture model
  is under `ramora/system-design/`.
- [Skill vocabulary](../skills/terminology.md): shared terminology and method mappings.

## Systura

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

The [Systura viewer](../systura/systura-viewer/INDEX.md) is modeled but not
implemented. It targets prototype, offline local use through a browser and a
service on the same machine. It uses public CLI operations and graph output,
not independent repository parsing. Scope includes exploration and explicit
stale-pin reconciliation; Git tools retain diff, staging, and commit work.
[VIEW-D2](../systura/systura-viewer/decisions/VIEW-D2-check-material-revisions-and-pins-before-confirmation.md)
selects revision-and-pin checks instead of a general evidence-session mechanism:
same repository/worktree and edge, same old pin and endpoint revisions, committed
non-pending endpoints. Committed same-revision text changes may pass. VIEW-R4/R12/R16/R18
advance to revision 2; VIEW-R8 advances to 3. CLI publication safeguards remain.
The protocol no longer mandates exact-input checks across review. Public-interface
binding of the viewer's expected revision/pin checks still needs implementation;
no viewer conformance claim.
[VIEW-D3](../systura/systura-viewer/decisions/VIEW-D3-use-a-request-token-and-localhost-by-default.md)
selects a secret request token for repository writes and localhost-only listening by
default. Token delivery and lifetime remain open; remote access stays outside scope.
Framework, transport, and service lifecycle also remain open.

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
