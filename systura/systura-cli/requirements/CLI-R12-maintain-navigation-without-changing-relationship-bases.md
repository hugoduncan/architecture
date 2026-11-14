# CLI-R12 Maintain Navigation Without Changing Relationship Bases

Revision: 1

## Subject

Title/path repair, retirement/restoration, and their effects on references.

## Required outcome or constraint

For supported title, location, or lifecycle changes, update mechanically derivable
index entries and ordinary navigation references, including archived sources, while
preserving logical targets and existing target pins. Preserve absent pins; do not
silently fill them. Reject affected unsupported syntax rather than guessing.

Retirement and restoration retain logical identity but record distinct lifecycle
revisions. Do not advance revisions of other sources merely for non-material
navigation repairs or redirect references to a replacement without explicit review.

## Rationale/source

Concrete navigation and lifecycle invariants refine the parent low-bookkeeping maintenance outcome.
The user requested a small lower-level set for the CLI goals. This is a product
obligation, not a task-012 allocation or a claim of current tool support.

## Satisfaction criterion

- Rename/move a target with active and archived incoming links: labels/paths resolve
  correctly, while pins, missing bases, and logical targets remain unchanged.
- Retire and restore identical text in separate recorded states: lifecycle revisions
  differ and incoming old pins remain visible for review, not automatically reconciled.
- Unsupported affected references produce an explicit error, not partial silent repair.

These are proposed checks, not recorded implementation evidence or complete coverage
of the parent goal.

## Relationships

- Refines: [CLI-R4 — Make Authorized Model Maintenance Safe and Low Effort](CLI-R4-make-authorized-model-maintenance-safe-and-low-effort.md)
