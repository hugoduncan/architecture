# Systura family

Systura has two independent protocols. The family name supplies orientation, not
shared storage rules, identity, authority, or lifecycle.

- **Systura Decisions** records requirements, decisions, qualities, and reasoning
  relationships. Read the [protocol](../systura-decisions-protocol.md) for its rules
  and the [development description](decisions/INDEX.md) for requirements and choices.
  Decisions catalogs and model descriptions are stored under `systura/decisions/`.
- **Systura Entities** describes independently maintained entity models. Read the
  [standalone specification](../systura-entities-protocol.md) for its rules and the
  [model catalog](entities/models-index.tsv) for authored models. The
  [DCLI trial](entities/decisions-cli/model.md) describes all three Decisions CLI
  entry points and their shared services at its recorded source baseline, not the
  current runtime. **Historical scope:** DCLI revision 2 predates task 022. Its
  saved-preview, token, and `systura_request` descriptions do not describe the
  current CLI. Task 022 removed that transport and uses optional preview with
  direct `--apply`. The recorded model and its revision remain unchanged; this
  notice is orientation, not a new Entities model revision. Use the maintained
  [CLI guide](decisions/systura-decisions-protocol/revision-tooling.md) for current
  commands. The independent
  [SCLI trial](entities/cli-boundary/model.md) retains its narrower shared-boundary
  purpose. Initial recorded revisions are DCLI 2 and SCLI 1; neither imports the other's entities.
  The independent [UCLI model](entities/unified-cli-routing/model.md) describes
  unified routing at its recorded source baseline. Its presence does not establish
  runtime conformance.
  The [development description](decisions/entity-model-protocol/INDEX.md) uses
  Decisions; it is not Entities model data. [Task 018](../munera/closed/018-independent-entity-model-protocol/design.md)
  has completed specification coverage and review; see its
  [closure review](../munera/closed/018-independent-entity-model-protocol/closure-review.md).
  Task 018 is closed as completed. No Entities tooling implementation or runtime
  conformance is claimed.

Equal model names across protocols do not establish identity or links. Decisions
records about Entities remain in the Decisions branch because storage follows the
protocol used, not the subject described.

[D38](decisions/systura-decisions-protocol/decisions/D38-separate-protocol-paths-within-the-systura-family.md)
records the family-path choice. D34 naming and D35 terminology remain earlier,
separately scoped choices; they did not select this path migration.
