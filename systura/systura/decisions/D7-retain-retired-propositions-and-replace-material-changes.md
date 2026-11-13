# D7 Retain Retired Propositions and Replace Material Changes

## Subject

Proposition lifecycle and historical relationship interpretation.

## Alternatives

- Edit governing meaning in place and rely only on Git history.
- Delete retired records and redirect references to replacements.
- Retain retired records in archive locations and give replacements new IDs.

## Chosen alternative

Use archive locations, without a separate active flag, to distinguish retired
records. Preserve their relationship assertions. Archive and replace material
changes to a decision's choice, scope, or applicability, a requirement's obligation,
or a quality's characteristic/assessment meaning. Meaning-preserving corrections,
clarifications, and added rationale/evidence may retain the ID.

## Rationale

Retired propositions remain directly retrievable without consulting Git history.
Location avoids conflicting status fields. Explicit replacement preserves what
old references identify instead of silently changing their meaning.

## Consequences

Moves and title changes require incoming-link updates, including in archives.
Git, not archive text, preserves exact historical snapshots. Active does not mean
settled, applicable, or satisfied. Dependencies on retired targets require human
or agent review, not automatic invalidation or redirection. The meaning-change
boundary requires judgment; structural checks cannot establish consistency.

## Relationships

- Addresses: [R1 — Relevant Propositions are Discoverable](../requirements/R1-relevant-propositions-are-discoverable.md)
- Addresses: [R4 — Preserve Relationship Integrity](../requirements/R4-preserve-relationship-integrity.md)
- Depends on: [D6 — Preserve Repository-wide Proposition Identity](D6-preserve-repository-wide-proposition-identity.md)
