# D1 Use TSV for index files

## Subject

Serialization of Systura proposition indexes.

## Alternatives

TSV, CSV, EDN, JSON, YAML.

## Chosen alternative

Use TSV.

## Rationale

Entries have uniform fields containing simple strings. One line per proposition
supports grep; literal tabs allow field selection with ordinary CLI tools.
TSV avoids additional quoting syntax for the permitted field contents. No
comparative claim of maximal compactness or parsing efficiency is established.

## Consequences

Fields cannot contain tabs or newlines. Headerless rows require readers to know
the schema, and manual edits can break column alignment. Low syntax overhead is
expected to help context use, but token savings have not been measured.

## Relationships

- Addresses: [R1 — Relevant Propositions are Discoverable](../requirements/R1-relevant-propositions-are-discoverable.md)
- Affects: [Q1 — LLM Context Usage](../qualities/Q1-llm-context-usage.md)
