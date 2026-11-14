# R3 Discover Incoming and Outgoing Relationships

Revision: 1

## Subject

Discovery of explicit relationships between Systura propositions.

## Required outcome or constraint

Given a proposition ID, a reader must be able to discover its incoming and
outgoing explicit relationships, including their types and endpoint IDs, without
reading unrelated proposition definitions.

## Rationale/source

The user accepted typed links with a derived relationship index to make
connections discoverable in either direction without manually maintained backlinks.

## Satisfaction criterion

- Given D2 addresses R2, querying D2 as source returns that assertion; querying
  R2 as target returns the same assertion without a reverse assertion in R2.
- Discovery needs only the relationship index; endpoint paths and status can be
  resolved through active and archived proposition indexes.
- No inferred inverse or transitive edges appear as explicit assertions.

## Relationships

- Related to: [R1 — Relevant Propositions are Discoverable](R1-relevant-propositions-are-discoverable.md)
- Affects: [Q1 — LLM Context Usage](../qualities/Q1-llm-context-usage.md)
