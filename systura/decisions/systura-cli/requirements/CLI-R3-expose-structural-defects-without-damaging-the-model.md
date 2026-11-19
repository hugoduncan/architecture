# CLI-R3 Expose Structural Defects Without Damaging the Model

Revision: 1

## Subject

CLI validation and derived-view consistency for repository-backed Systura records.

## Required outcome or constraint

Detect mechanically checkable inconsistencies between definitions, metadata,
relationships, and derived indexes, with enough location and identity information
for a caller to repair them. Derive discovery views from authoritative records,
not independent edits or inferred meaning. Separate malformed structure from a
structurally permitted but incomplete review basis.

Validation must not silently repair semantic intent, invent missing pins, redirect
replacements, or discard invalid records to make a model appear complete. Failed
validation must preserve existing authoritative content and previously valid output.

## Rationale/source

The user requested a persistent systura-cli model starting with big-picture CLI goals.
This candidate product requirement is derived from the current command responsibilities
and intended protocol behavior, not an assertion that observed implementation choices
are mandatory. See [tooling observations](../tooling-observations.md) for the bounded
inspection and current gaps. Task-012 implementation obligations are separately scoped.

## Satisfaction criterion

- Introduce an invalid target, mismatched heading/index, duplicate identity, or stale
  derived index; identify the affected record/relationship and kind of defect.
- Distinguish a missing review basis from malformed syntax and from a valid empty graph.
- Failed generation leaves prior output intact; repeat generation on unchanged valid
  input yields equivalent output. Checking alone does not mutate repository files.
- Successful structural validation makes no claim of semantic consistency or approval.

These are proposed acceptance scenarios, not executed evidence or measured benefits.

## Relationships

- Related to: [CLI-R1 — Operate Systura Models Reliably from the Command Line](CLI-R1-operate-systura-models-reliably-from-the-command-line.md)
