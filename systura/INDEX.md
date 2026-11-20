# Systura family

Systura has two independent protocols. The family name supplies orientation, not
shared storage rules, identity, authority, or lifecycle.

- **Systura Decisions** records requirements, decisions, qualities, and reasoning
  relationships. Read the [protocol](../systura-decisions-protocol.md) for its rules
  and the [development description](decisions/INDEX.md) for requirements and choices.
  Decisions catalogs and model descriptions are stored under `systura/decisions/`.
- **Systura Entities** is being designed for independently maintained entity models.
  Its [development description](decisions/entity-model-protocol/INDEX.md) uses the
  Decisions protocol; it is not an Entities data store. [Task 018](../munera/open/018-independent-entity-model-protocol/design.md)
  owns the unfinished protocol design. EM-D11 selects `systura/entities/` with Markdown
  definitions, local vocabulary, derived TSV indexes, and whole-directory retirement.
  EM-D12 selects fixed-column TSV encoding; EM-D13 selects model/entity fields.
  EM-D14 selects typed vocabulary sections and EM-D15 selects headed relationship
  entries. EM-D16 selects token/path grammar; EM-D17 selects explicit external
  repository context with consumer-selected packaging. EM-D18 closes the initial
  six-relation set; EM-D19 selects scoped read-only discovery and EM-D20 selects
  preview/apply maintenance. EM-D21 separates validation categories and evidence;
  standalone publication remains open;
  no store or tooling is created.

Equal model names across protocols do not establish identity or links. Decisions
records about Entities remain in the Decisions branch because storage follows the
protocol used, not the subject described.

[D38](decisions/systura-decisions-protocol/decisions/D38-separate-protocol-paths-within-the-systura-family.md)
records the family-path choice. D34 naming and D35 terminology remain earlier,
separately scoped choices; they did not select this path migration.
