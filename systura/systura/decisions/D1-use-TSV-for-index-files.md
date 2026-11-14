# D1 Use TSV for index files

Revision: 1

## Subject

Serialization of Systura proposition indexes.

## Alternatives

TSV, CSV, EDN, JSON, YAML.

## Chosen alternative

Use headerless TSV with literal tabs separating four columns in order: ID, entity
of interest, title, and repository-root-relative definition path. Fields contain
no tabs or newlines. Maintain `systura/<type>-index.tsv` for each of `requirements`,
`decisions`, and `qualities`; archived indexes live under `systura/archived/`.
Each proposition has exactly one entry, active or archived, matching its
definition's ID, entity, title, and path.

## Rationale

Entries have uniform fields containing simple strings. One line per proposition
supports grep; literal tabs allow field selection with ordinary CLI tools.
TSV avoids additional quoting syntax for the permitted field contents. No
comparative claim of maximal compactness or parsing efficiency is established.

## Consequences

Fields cannot contain tabs or newlines. Headerless rows require readers to know
the schema, and manual edits can break column alignment. Low syntax overhead is
expected to help context use, but token savings have not been measured.

## Baseline review status

Initial numbered baseline, not historical renumbering. Links are unassessed without
pins pending committed targets. See [review findings](../../baseline-adoption/INDEX.md).
No approval or current support is inferred, including for archived assertions.

## Relationships

- Addresses: [R1 — Relevant Propositions are Discoverable](../requirements/R1-relevant-propositions-are-discoverable.md)
- Affects: [Q1 — LLM Context Usage](../qualities/Q1-llm-context-usage.md)
- Affects: [Q2 — Maintenance Cost](../qualities/Q2-maintenance-cost.md)
