# R19 Parse Numbered Definitions and Pinned Relationships

Revision: 1

## Subject

Authoritative catalog and relationship parsing across committed, staged, and working states.

## Required outcome or constraint

Recognize exactly one positive decimal `Revision: N` below the canonical heading;
reject missing/duplicate/malformed markers in numbered catalogs. Parse final-@ target
pins for Depends on/Addresses, preserving logical ID separately from revision. Missing
pins remain explicitly unassessed, not structural success implying completeness.
Reject pins on other kinds, malformed numbers, invalid targets/titles/paths/types,
duplicate logical triples even with different pins, symlinks, and unindexed definitions.
Keep the sorted three-column relationship TSV a logical-edge projection with no pins.
Structural build/check must emit incomplete-link diagnostics and never author pins.

## Rationale/source

Task 012 implements the material-revision/pinned-link protocol selected by D21–D24.
This is a task-owned implementation obligation, not a new general protocol rule.
The cited committed decision bases were inspected for this allocation; the task
record itself remains pending until committed. No operational conformance is claimed.

## Satisfaction criterion

- Accept IDs containing @ by splitting a reviewable reference at its final @.
- Accept existing pinned and intentionally unpinned records; report every missing basis.
- Reject zero, negative, leading-zero, nondecimal, duplicate markers and malformed pins;
  reject wrong endpoint kinds, duplicate triples, and fenced pseudo-assertions as live edges.
- Preserve prior index bytes on failed build; check is non-writing and detects drift.
- Read the adopted repository without changing its 90 existing pins or 22 outstanding bases;
  account separately for new task records rather than hard-coding those counts.

## Relationships

- Depends on: [D23@1 — Require Proposition Fields and Revision Metadata](../../systura/decisions/D23-require-proposition-fields-and-revision-metadata.md)
- Depends on: [D24@1 — Pin Reviewable Relationship Target Revisions](../../systura/decisions/D24-pin-reviewable-relationship-target-revisions.md)
