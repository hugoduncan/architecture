# D8 Require Minimum Proposition Fields

Revision: 1

## Subject

The minimum content and identity convention of proposition definitions.

## Alternatives

- Unstructured prose with no required fields.
- A small required field set by proposition type.
- A comprehensive schema covering workflow state, evidence, and approvals.

## Chosen alternative

Require known identity fields: ID, entity of interest, and informative searchable
title. The first line is exactly `# <ID> <Title>`, matching the index. IDs contain
no whitespace or square brackets. Derive entity from the directory; any entity
stated in the content must agree.

Use identifiable Markdown headings or labelled fields for these required values:

- **Requirement:** subject (what must satisfy it within the entity), required
  outcome or constraint (the obligation), rationale/source (why and, when known,
  where it comes from), and satisfaction criterion (an observable condition or
  check). Assumptions and related propositions are optional.
- **Decision:** subject (what the choice governs), alternatives considered,
  chosen alternative, rationale for selection, and consequences (expected benefits,
  costs, limitations, and trade-offs, distinguishing expectations from observations).
  Commitment, confidence, affected qualities, assumptions, and conditional
  dependencies are optional.
- **Quality:** subject (what is evaluated), characteristic (the property of
  interest), and assessment method (conditions, measures, units, or qualitative
  rubric). Preferred direction, related requirements or decisions, and evidence
  are optional. Quality definitions neither impose targets nor claim achievement;
  required thresholds belong in requirements.

An unresolved required value says `Unknown` and identifies the open question;
optional fields may be omitted. Unknowns do not establish satisfaction, results,
or a settled choice. Resolving them retains the same proposition ID, including
selection of an initially unknown alternative. Logical ID retention does not exempt
completion from the new-version obligation in
[D12](D12-use-compact-git-version-references.md).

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

## Baseline review status

Initial numbered baseline, not historical renumbering. Links are unassessed without
pins pending committed targets. See [review findings](../../../baseline-adoption/INDEX.md).
No approval or current support is inferred, including for archived assertions.

## Relationships

- Addresses: [R0 — Record System Develepmont as First Class Entities](../../requirements/R0-record-system-develepmont-as-first-class-entities.md)
- Affects: [Q1 — LLM Context Usage](../../qualities/Q1-llm-context-usage.md)
- Affects: [Q2 — Maintenance Cost](../../qualities/Q2-maintenance-cost.md)
