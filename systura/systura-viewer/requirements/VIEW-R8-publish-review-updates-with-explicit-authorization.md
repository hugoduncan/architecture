# VIEW-R8 Publish Review Updates with Explicit Authorization

Revision: 1

## Subject

Writing a reviewed pin update to the selected repository.

## Required outcome or constraint

Preview the changed files and exact diff before explicit apply authorization. Bind
apply to the reviewed repository, source/target states, selected edge, target revision,
and captured inputs. Recheck inputs before publication; reject changes since review
and require renewed inspection and confirmation rather than silently retrying.

Use validated, serialized, recoverable publication that preserves unrelated edits.
Report validation, write, lock, and recovery failures without claiming success.
After apply, refresh affected data and label the pin update pending. Do not stage or
commit automatically; durable reconciliation requires a separately authorized commit.
A download or local UI mark is not a repository update.

## Rationale/source

Safe publication refines VIEW-R7. The user’s requested write must retain Systura preview, concurrency, recovery, and pending-state safeguards.

## Satisfaction criterion

- Cancel a preview and verify unchanged files; apply it and verify only the selected
  pin changes and unrelated edits remain intact.
- Modify an input after preview; apply fails without publishing the stale judgment.
- Interrupt a write; recovery state is explicit and new writes are blocked until resolved.
- Applied-but-uncommitted and committed results are visibly different; no automatic
  staging or commit occurs.

These are proposed acceptance checks, not implementation or evaluation evidence.

## Relationships

- Refines: [VIEW-R7 — Confirm No Source Change for One Outdated Link](VIEW-R7-confirm-no-source-change-for-one-outdated-link.md)
