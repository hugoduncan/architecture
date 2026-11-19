# VIEW-R8 Apply Review Updates to the Working Repository

Revision: 3

## Subject

Writing a reviewed pin update to the developer's selected working repository.

## Required outcome or constraint

The explicit confirmation in VIEW-R7 requests the selected pin update. Do not add a
separate permission or approval step. Show the affected repository, selected edge,
and old-to-new target revision before confirmation. Leave file diffs, staging, and
commits to the developer's normal Git tooling; do not require an in-viewer diff
preview or implement a separate commit-authorization workflow.

Before applying the confirmation, use public CLI operations to check the selected
repository/worktree and the values retained during review: source ID and material
revision, relationship kind, target ID, existing pin, and current target material
revision. Require the same edge with the same pin, matching source and target
revisions, and both endpoints still committed and non-pending. Unavailable evidence
or known identity conflicts block the update. On mismatch, refuse the write and ask
the developer to refresh, inspect, and confirm again; do not silently adopt new values.

If these checks pass and the developer has affirmed reconciliation, update only the
selected pin to the reviewed target revision. Agreement across the review interval
is at material-revision and pin level, not exact-text level. Same-revision committed
edits are not by themselves a reason to reject that agreement.

Keep the CLI's exact-input rechecks, lock, validation, and recovery safeguards for
the publication operation itself. The agreement check must cover the state used for
that operation, not an earlier unrelated read. Internal preview/apply operations
must not add a user-facing diff or second approval step. No viewer session token
or general snapshot API is required.

Use validated, serialized, recoverable publication that preserves unrelated edits.
Report validation, write, lock, and recovery failures without claiming success.
After apply, refresh affected data and label the pin update pending until committed
through normal Git tooling. Do not stage or commit. A download or local UI mark is
not a repository update.

## Rationale/source

Safe publication refines VIEW-R7. The user clarified that this is a local development
tool, not an access-management system, and that diffs belong in normal Git tooling.
The user selected revision-and-pin agreement for the review interval instead of
exact captured-input agreement. Publication safeguards remain in force without
imposing a second review or Git workflow.

## Satisfaction criterion

- Confirm one eligible link without a separate permission prompt or diff-review step;
  inspect the result with Git and verify only the selected pin changes and unrelated
  edits remain intact. Cancel before confirmation and verify unchanged files.
- Change the source revision, target revision, selected pin, edge identity, or selected
  repository after review; refuse the update and request renewed review.
- Make either endpoint pending, including a staged-only edit; refuse the update.
- Commit a non-material edit with unchanged endpoint revisions and selected pin;
  the agreement check passes if other preconditions hold, without claiming text identity.
- Change an input during CLI publication; retain the CLI's refusal and recovery behavior.
- Interrupt a write; recovery state is explicit and new writes are blocked until resolved.
- Applied-but-uncommitted and committed results are visibly different; the viewer
  neither stages nor commits changes.

These are proposed acceptance checks, not implementation or evaluation evidence.

## Relationships

- Refines: [VIEW-R7 — Confirm No Source Change for One Outdated Link](VIEW-R7-confirm-no-source-change-for-one-outdated-link.md)
