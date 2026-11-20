# CLI-R11 Apply Explicit Changes Against Reviewed Inputs

Revision: 2

## Subject

Authorization, input freshness, and recoverability of CLI writes.

## Required outcome or constraint

Without `--apply`, return a non-mutating preview of affected files and intended
changes. With explicit `--apply`, compute, validate, and publish against current
inputs in one invocation. Require no saved-preview file, token, or separate approval
exchange. A preview is optional and does not reserve or bind a later application.
Refuse captured inputs that change during execution rather than overwrite them.

Require caller materiality or reconciliation decisions where the operation needs
them. The caller must review the actual source and target basis and avoid external
edits between semantic review and apply. For a pending source, affirmation concerns
the exact proposed source state used by that invocation. The CLI does not authenticate
review or prove its completion. Preserve unrelated work and do not stage or commit.

When a multi-file operation fails or is interrupted, retain sufficient information
to inspect and recover its effects. Recovery must refuse overwriting later edits.
No read or index regeneration may choose a replacement, allocate a revision, or
advance a relationship pin as an inferred semantic action.

## Rationale/source

Optional preview, explicit direct application, execution-time input checks, and
guarded recovery refine safe authorized maintenance without prescribing a transaction
implementation. Task 022 changes the interaction after D39 separates authorization
policy from protocol semantics. Task 012 retains its historical preview-bound
allocation; its evidence does not establish this revised interaction.
The user requested a small lower-level set for the CLI goals. This is a product
obligation, not a task-012 allocation or a claim of current tool support.

## Satisfaction criterion

- Preview is non-mutating. Direct explicit apply needs no prior preview and changes
  only the requested files. An edit after preview is evaluated as current input; a
  change during capture or publication causes refusal without overwriting that edit.
- Missing or invalid semantic judgments fail without writes. Command success and
  matching revisions do not establish review or permission.
- Simultaneous cooperating writes cannot silently overwrite each other. An interrupted
  change is recoverable, while subsequent conflicting edits prevent unsafe recovery.
- Non-material basis updates can retain source revision; semantic decisions are never
  supplied merely by a successful validation or equality of numbers.

These are proposed checks, not recorded implementation evidence or complete coverage
of the parent goal.

## Relationships

- Refines: [CLI-R4 — Make Authorized Model Maintenance Safe and Low Effort](CLI-R4-make-authorized-model-maintenance-safe-and-low-effort.md)
