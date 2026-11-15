# VIEW-R18 Coexist with Editors and Git Operations

Revision: 1

## Subject

The repository shared by the viewer and other local development tools.

## Required outcome or constraint

Treat editors, CLI commands, and Git tools as concurrent users of the working
repository. Do not require exclusive ownership of the worktree or assume that a
viewer session prevents external edits, commits, or branch changes.

Provide a way to refresh from the selected repository. After detecting external
changes, refresh the affected data or identify it as outdated. Before any write,
recheck the reviewed repository and inputs; reject obsolete review state and require
renewed inspection and confirmation. Preserve unrelated edits. Manual refresh is
sufficient for the prototype; automatic file watching is not required. Short-lived
coordination of supported writes does not imply control over editors or Git.

## Rationale/source

The user accepted the shared-environment context. This refines VIEW-R1 by making
external changes an expected part of development, consistent with the coherence and
publication safeguards in VIEW-R4 and VIEW-R8.

## Satisfaction criterion

- Edit a definition or change branches outside the viewer, then refresh: display the
  new state or an explicit failure, not the previous state as current.
- Change a reviewed input outside the viewer before a pin write: reject the stale
  write without losing external edits.
- Ordinary exploration does not prevent editor or Git use of the worktree.

These are proposed acceptance checks, not implementation or evaluation evidence.

## Relationships

- Refines: [VIEW-R1 — Explore and Review Systura Models](VIEW-R1-explore-and-review-systura-models.md)
