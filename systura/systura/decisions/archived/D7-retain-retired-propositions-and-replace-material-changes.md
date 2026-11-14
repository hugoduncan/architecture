# D7 Retain Retired Propositions and Replace Material Changes

Revision: 1

Retired: superseded by
[D11](D11-version-requirement-changes-and-unknown-resolution.md). The choice below
is retained as historical rationale, not current governing version policy.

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

Resolving `Unknown` retains the same ID, including an initially unknown chosen
alternative, obligation, or assessment method. Resolution completes the same
proposition. A simultaneous change to an already established choice, obligation,
scope, applicability, or assessment meaning remains a separate material change
requiring replacement.

Retirement moves the definition to
`systura/<entity>/<type>/archived/<ID>-<title-slug>.md` and its entry to
`systura/archived/<type>-index.tsv`. Exactly one definition and index entry remain.
Update incoming paths in repository documents and indexes, retaining references
to the retired ID unless explicitly reviewed and changed to a replacement.
Replacements receive new IDs and explicit Replaces links to their predecessors;
old relationships do not automatically support the replacement.

Restoration moves the same proposition and index entry back to their active
locations under the original ID and updates references. It does not automatically
retire replacements; review conflicts, applicability, and relationships explicitly.
New evidence undermining a choice requires review, not automatic replacement.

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

## Baseline review status

Initial numbered baseline, not historical renumbering. Links are unassessed without
pins pending committed targets. See [review findings](../../../baseline-adoption/INDEX.md).
No approval or current support is inferred, including for archived assertions.

## Relationships

- Addresses: [R1 — Relevant Propositions are Discoverable](../../requirements/R1-relevant-propositions-are-discoverable.md)
- Addresses: [R4 — Preserve Relationship Integrity](../../requirements/R4-preserve-relationship-integrity.md)
- Depends on: [D6 — Preserve Repository-wide Proposition Identity](../D6-preserve-repository-wide-proposition-identity.md)
- Affects: [Q2 — Maintenance Cost](../../qualities/Q2-maintenance-cost.md)
