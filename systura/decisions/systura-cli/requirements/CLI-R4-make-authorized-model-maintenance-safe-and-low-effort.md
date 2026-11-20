# CLI-R4 Make Authorized Model Maintenance Safe and Low Effort

Revision: 2

## Subject

CLI assistance for authoring, metadata/navigation maintenance, and lifecycle changes.

## Required outcome or constraint

Apply a caller's explicit supported modeling change with mechanically implied
bookkeeping handled consistently, rather than requiring repeated manual edits to
indexes and navigation. Preserve logical targets, review pins, historical evidence,
and unrelated work unless the caller explicitly authorizes the relevant change.

Offer a non-mutating preview of intended effects. Require explicit `--apply` to
compute, validate, and publish against current inputs in one invocation, without a
saved preview or token. A prior preview does not bind a later application. Refuse
inputs that change during execution, unsafe destinations, or ambiguous changes
rather than overwrite or guess. Interrupted changes must leave
an inspectable, recoverable state. Ordinary reads and mechanical maintenance must
not perform semantic reviews, choose replacements, or stage/commit without authorization.
Materiality remains an explicit caller judgment, not an inference from file differences.

## Rationale/source

The user requested a persistent systura-cli model starting with big-picture CLI goals.
This candidate product requirement is derived from the current command responsibilities
and intended protocol behavior, not an assertion that observed implementation choices
are mandatory. See [tooling observations](../tooling-observations.md) for the bounded
inspection and current gaps. Task-012 implementation obligations are separately scoped.

## Satisfaction criterion

- Preview a title/path or lifecycle change affecting active and archived references;
  apply only with authorization and verify consistent metadata/navigation afterward.
- Confirm that mechanical repairs preserve pins and logical identities, and that
  unrelated edits survive. Lifecycle changes retain distinct recorded revisions.
- Change valid inputs after an optional preview: application uses the current inputs.
  Change captured inputs during execution: refuse publication. Exercise interruption
  and recovery without silently overwriting subsequent edits.
- A non-material correction or reconciled basis update does not force an unwarranted
  material revision or downstream review cascade.

These are proposed acceptance scenarios, not executed evidence or measured benefits.

## Relationships

- Related to: [CLI-R1 — Operate Systura Models Reliably from the Command Line](CLI-R1-operate-systura-models-reliably-from-the-command-line.md)
