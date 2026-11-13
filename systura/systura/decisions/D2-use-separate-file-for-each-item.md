# D2 Use Separate File for each Proposition

## Subject

The retrieval unit for Systura proposition definitions.

## Alternatives

- Multiple propositions per file.
- Single proposition per file.

## Chosen alternative

Single proposition per file.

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

## Relationships

- Addresses: [R2 — Sip Decision and Requirement Details](../requirements/R2-sip-proposition-details.md)
- Affects: [Q1 — LLM Context Usage](../qualities/Q1-llm-context-usage.md)
