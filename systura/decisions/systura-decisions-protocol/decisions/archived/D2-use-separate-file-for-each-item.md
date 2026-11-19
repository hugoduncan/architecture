# D2 Use Separate File for each Proposition

Revision: 2

## Subject

The retrieval unit for Systura proposition definitions.

## Alternatives

- Multiple propositions per file.
- Single proposition per file.

## Chosen alternative

Use one Markdown definition per proposition at
`systura/<model>/<type>/<ID>-<title-slug>.md`, where type is `requirements`,
`decisions`, or `qualities`. Retired definitions live in an `archived/` directory
within that type directory. The slug is a readable label, not identity; no exact
title-to-slug conversion is required. Paths contain no spaces, parentheses, query
strings, or fragments. Each proposition has exactly one definition.

## Rationale

Each proposition can be read independently, supporting R2's selective retrieval.

## Consequences

Readers can avoid unrelated definitions, but related propositions may require
multiple reads and repeated navigation. More files and index entries must be
maintained. Net context savings have not been measured.

## Commitment

Medium.

## Confidence

High for independent retrieval, not a measured context-efficiency claim.

## Baseline review status

Reviewed pins use committed target baseline 1; unpinned reviewable links remain
unassessed. See [scoped findings](../../../baseline-adoption/INDEX.md).
No material source change or archived-choice reactivation is implied.

## Relationships

- Addresses: [R2@1 — Sip Decision and Requirement Details](../../requirements/R2-sip-proposition-details.md)
- Affects: [Q1 — LLM Context Usage](../../qualities/Q1-llm-context-usage.md)
- Affects: [Q2 — Maintenance Cost](../../qualities/Q2-maintenance-cost.md)
