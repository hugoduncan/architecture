# R2 Sip Decision and Requirement Details

Revision: 1

## Subject

Selective retrieval of Systura decision and requirement details.

## Required outcome or constraint

Readers must be able to discover candidate decisions and requirements through
indexes and retrieve each selected definition independently of unrelated definitions.

## Rationale/source

Minimise context usage when reading requirements and decisions and maximise
specificity of information search results. Selective retrieval supports these
goals but does not establish optimal token usage or search precision.

## Satisfaction criterion

- Given an indexed decision or requirement, the reader can obtain its ID, entity,
  title, and path from the index without loading its definition.
- Given a selected entry, reading its path retrieves that proposition's definition
  without loading another proposition's definition.
- Given a definition that references other propositions, the reader can choose
  whether to follow those references; retrieving the selected definition does
  not require retrieving the referenced definitions.

These cases check independent retrieval. Quantitative context-usage and search
precision targets remain unspecified, not achieved.

## Relationships

- Affects: [Q1 — LLM Context Usage](../qualities/Q1-llm-context-usage.md)
