# CLI-R11 Apply Explicit Changes Against Reviewed Inputs

Revision: 1

## Subject

Authorization, input freshness, and recoverability of CLI writes.

## Required outcome or constraint

Preview affected files and intended changes before explicit apply. Bind application
to the inspected repository state; refuse changed inputs instead of applying a stale
judgment. Require caller materiality or reconciliation decisions where the operation
needs them. Preserve unrelated work and do not implicitly stage or commit.

When a multi-file operation fails or is interrupted, retain sufficient information
to inspect and recover its effects. Recovery must refuse overwriting later edits.
No read or index regeneration may choose a replacement, allocate a revision, or
advance a relationship pin as an inferred semantic action.

## Rationale/source

Preview, input binding, and guarded recovery refine safe authorized maintenance without prescribing a transaction implementation.
The user requested a small lower-level set for the CLI goals. This is a product
obligation, not a task-012 allocation or a claim of current tool support.

## Satisfaction criterion

- Preview is non-mutating. Explicit apply changes only the authorized files; changing
  an inspected input first causes refusal without overwriting that change.
- Simultaneous cooperating writes cannot silently overwrite each other. An interrupted
  change is recoverable, while subsequent conflicting edits prevent unsafe recovery.
- Non-material basis updates can retain source revision; semantic decisions are never
  supplied merely by a successful validation or equality of numbers.

These are proposed checks, not recorded implementation evidence or complete coverage
of the parent goal.

## Relationships

- Refines: [CLI-R4 — Make Authorized Model Maintenance Safe and Low Effort](CLI-R4-make-authorized-model-maintenance-safe-and-low-effort.md)
