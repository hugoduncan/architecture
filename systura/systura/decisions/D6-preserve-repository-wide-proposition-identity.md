# D6 Preserve Repository-wide Proposition Identity

## Subject

Identity of propositions across entities, types, and retirement/restoration.

## Alternatives

- IDs local to an entity or type, resolved with additional qualifiers.
- Repository-wide unique IDs that are never reassigned.

## Chosen alternative

Use repository-wide unique IDs across active and archived propositions. Restore
only the same proposition under its original ID; replacements get new IDs.

## Rationale

A single ID can identify a relationship endpoint or search result without an
entity/type qualifier. Non-reuse prevents a historical reference from silently
identifying a different proposition.

## Consequences

Authors must check IDs across the repository, including archives, and resolve
concurrent allocation collisions. IDs do not eliminate path/title maintenance
or define whether a changed proposition retains its meaning;
[D7](D7-retain-retired-propositions-and-replace-material-changes.md) supplies that
boundary. No distributed allocation mechanism is introduced.

## Relationships

- Addresses: [R1 — Relevant Propositions are Discoverable](../requirements/R1-relevant-propositions-are-discoverable.md)
- Addresses: [R4 — Preserve Relationship Integrity](../requirements/R4-preserve-relationship-integrity.md)
- Affects: [Q2 — Maintenance Cost](../qualities/Q2-maintenance-cost.md)
