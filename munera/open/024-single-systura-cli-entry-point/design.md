# Combine the Decisions tools under one Systura CLI entry point

## Intent

People and automated callers use one public command entry to discover and invoke
Decisions capabilities. Existing operation groups remain explicit, while operation
meaning, results, repository safety, and viewer behavior remain unchanged.

## Design sections

The following sections together define this task's design:

- [Context and governing propositions](design/context.md)
- [Selected public interface](design/public-interface.md): command grammar, help
  selection, rejection, execution ownership, and retirement of old interfaces.
- [Boundaries and model obligations](design/boundaries-and-model-obligations.md):
  inclusions, exclusions, modeling obligations, and alternatives.
- [Acceptance criteria](design/acceptance-criteria.md)
