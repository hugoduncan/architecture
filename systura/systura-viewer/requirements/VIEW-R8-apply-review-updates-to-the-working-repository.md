# VIEW-R8 Apply Review Updates to the Working Repository

Revision: 2

## Subject

Writing a reviewed pin update to the developer's selected working repository.

## Required outcome or constraint

The explicit confirmation in VIEW-R7 requests the selected pin update. Do not add a
separate permission or approval step. Show the affected repository, selected edge,
and old-to-new target revision before confirmation. Leave file diffs, staging, and
commits to the developer's normal Git tooling; do not require an in-viewer diff
preview or implement a separate commit-authorization workflow.

Bind the write to the reviewed repository, source/target states, selected edge,
target revision, and captured inputs. Recheck inputs before publication; reject
changes since review and require renewed inspection and confirmation rather than
silently retrying. Internal CLI preview/apply operations may prepare and validate
the write without adding a user-facing diff or approval step.

Use validated, serialized, recoverable publication that preserves unrelated edits.
Report validation, write, lock, and recovery failures without claiming success.
After apply, refresh affected data and label the pin update pending until committed
through normal Git tooling. Do not stage or commit. A download or local UI mark is
not a repository update.

## Rationale/source

Safe publication refines VIEW-R7. The user clarified that this is a local development
tool, not an access-management system, and that diffs belong in normal Git tooling.
The viewer retains stale-input, data-preservation, recovery, and pending-state
safeguards without imposing a second review or Git workflow.

## Satisfaction criterion

- Confirm one eligible link without a separate permission prompt or diff-review step;
  inspect the result with Git and verify only the selected pin changes and unrelated
  edits remain intact. Cancel before confirmation and verify unchanged files.
- Modify an input after review but before publication; the write fails without
  publishing the stale judgment.
- Interrupt a write; recovery state is explicit and new writes are blocked until resolved.
- Applied-but-uncommitted and committed results are visibly different; the viewer
  neither stages nor commits changes.

These are proposed acceptance checks, not implementation or evaluation evidence.

## Relationships

- Refines: [VIEW-R7 — Confirm No Source Change for One Outdated Link](VIEW-R7-confirm-no-source-change-for-one-outdated-link.md)
