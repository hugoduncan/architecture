# CLI-R10 Validate Records and Rebuild Derived Indexes

Revision: 1

## Subject

Structural diagnostics and authoritative-to-derived consistency.

## Required outcome or constraint

Check definition/index identity, revision metadata, canonical locations, typed
relationship endpoints, pins, and duplicate assertions. Validate Refines endpoints
as requirements and reject self-refinement or refinement cycles. Identify defects
by record or relationship and location. Report permitted missing review pins as
incomplete/unassessed rather than malformed or approved.

Rebuild indexes only from validated definitions, preserving logical-edge direction
and kind. Validation and index checks do not change authoritative content; failed
builds leave existing output intact.

## Rationale/source

Named structural checks and controlled index rebuilding make the parent defect-detection goal directly testable.
The user requested a small lower-level set for the CLI goals. This is a product
obligation, not a task-012 allocation or a claim of current tool support.

## Satisfaction criterion

- Fixtures with an invalid marker, missing target, wrong type, duplicate edge, and
  refinement cycle produce specific diagnostics; a missing review pin is distinguishable.
- A stale index is detectable. Successful repeated generation yields equivalent
  output; failed generation and read-only checks leave prior content unchanged.

These are proposed checks, not recorded implementation evidence or complete coverage
of the parent goal.

## Relationships

- Refines: [CLI-R3 — Expose Structural Defects Without Damaging the Model](CLI-R3-expose-structural-defects-without-damaging-the-model.md)
