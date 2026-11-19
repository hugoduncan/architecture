# R9 Separate Supporting Evidence from Proposition Meaning

Revision: 1

## Subject

The boundary between a proposition and its evidence attachments.

## Required outcome or constraint

Attachments must provide supporting evidence only. They must not supply omitted
obligations, choices, applicability conditions, satisfaction criteria, assessment
methods, or dependency assertions that govern the proposition.

Changing an attachment alone must not create a proposition version or require
attachment versions in proposition dependency assessments. The proposition's stated
meaning must remain interpretable without reading its attachments. Adding evidence
does not by itself establish satisfaction, validity, or approval.

If evidence requires a change to governing meaning, record that change in the
proposition and apply its version/replacement rules. If evidence undermines an
assessment without changing the proposition, record a new assessment outcome rather
than altering the proposition merely to force a version change.

## Rationale/source

The user requested that attachments remain supporting evidence, without attachment
versioning. Separate evidence from governing meaning to avoid unnecessary version
changes and repeated dependency reviews when supporting material changes.

## Satisfaction criterion

- Change, add, or remove an attachment without changing a proposition definition or
  index entry. The proposition version and declared dependency endpoints stay the same.
- Read the proposition without its evidence attachments. Its obligation, choice, or
  evaluation meaning remains stated; required fields are not supplied by attachments.
- Evidence contradicts a prior assessment. Record the new judgment explicitly; an
  unchanged version must not be presented as proof that the evidence remains valid.
- Evidence leads to a requirement edit or Unknown resolution in its definition.
  Review materiality: changes to governing meaning require revision or replacement;
  non-material wording or non-governing metadata completion may retain the revision.
  Document adverse judgments even without a revision change; a separate assessment
  event is not mandatory under the selected local-review design.
- A file that supplies governing rules is not classified as an evidence attachment
  merely because it is linked from a proposition.

This does not prohibit ordinary Git history or optional source-specific evidence
citations. It separates proposition version identity from evidence-file history.

## Relationships

- Related to: [R6 — Detect Outdated Information](R6-detect-outdated-information.md)
- Related to: [R7 — Minimize Mechanical Maintenance](R7-minimize-mechanical-maintenance.md)
- Affects: [Q2 — Maintenance Cost](../qualities/Q2-maintenance-cost.md)
