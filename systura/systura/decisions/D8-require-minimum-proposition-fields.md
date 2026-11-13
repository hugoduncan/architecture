# D8 Require Minimum Proposition Fields

## Subject

The minimum content and identity convention of proposition definitions.

## Alternatives

- Unstructured prose with no required fields.
- A small required field set by proposition type.
- A comprehensive schema covering workflow state, evidence, and approvals.

## Chosen alternative

Require the fields specified in systura.md for each type, with explicit Unknown
values and open questions for unresolved required content. Require the first line
to be exactly `# <ID> <Title>` matching the index; derive entity from the directory.

## Rationale

Identity and type-specific fields make a record interpretable without earlier
conversation. Obligations and satisfaction criteria, choices and trade-offs,
and characteristics and assessment methods serve different purposes. A canonical
heading aligns authoring with the existing checker without expanding its parser.

## Consequences

Older records need field migration. Explicit unknowns expose incompleteness but
do not resolve it. Additional headings and explanations increase record size.
Field presence alone does not establish content quality; the relationship checker
does not validate these type-specific fields. No approval workflow is introduced.

## Relationships

- Addresses: [R0 — Record System Develepmont as First Class Entities](../requirements/R0-record-system-develepmont-as-first-class-entities.md)
- Affects: [Q1 — LLM Context Usage](../qualities/Q1-llm-context-usage.md)
