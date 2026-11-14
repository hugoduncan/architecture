# D3 Use Markdown for Proposition Definitions

Revision: 1

## Subject

The authoring format for Systura proposition definitions.

## Alternatives

- Markdown.
- EDN.
- YAML.
- JSON.

## Chosen alternative

Markdown.

## Rationale

Headings, prose, lists, and links express the required fields without wrapping
narrative text in a data serialization format. This is expected to support human
and LLM reading; superiority over other formats has not been demonstrated.

## Consequences

Definitions remain readable as plain text. Flexible prose needs explicit field
conventions and separate validation; valid Markdown alone does not establish
protocol conformance. Formatting and explanatory prose consume context, with no
comparative token measurements yet.

## Baseline review status

Initial numbered baseline, not historical renumbering. Links are unassessed without
pins pending committed targets. See [review findings](../../baseline-adoption/INDEX.md).
No approval or current support is inferred, including for archived assertions.

## Relationships

- Addresses: [R0 — Record System Develepmont as First Class Entities](../requirements/R0-record-system-develepmont-as-first-class-entities.md)
- Affects: [Q1 — LLM Context Usage](../qualities/Q1-llm-context-usage.md)
- Affects: [Q2 — Maintenance Cost](../qualities/Q2-maintenance-cost.md)
