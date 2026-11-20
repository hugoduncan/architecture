# UCLI-admission Command admission and help

## Definition

Compose explicit decisions, capability-group, and operation selectors from capability parser registrations. Validate execution arguments before repository lookup. Select informational help from the leading recognized path, consuming global values and stopping at the first broken path or delimiter.

## Boundary

Includes command_tree, arguments, and help_text, with shared global definitions. Help flags before -- request help; later tokens are operands. Excludes repository admission and operation execution.

## Identity rationale

Makes early no-repository admission independently referable from guarded execution.

## Kind labels

- responsibility

## Source locators

- Baseline `f83d8a04e6636849c244dccc638dd9ae5514d6b4`: `scripts/systura.py::command_tree, arguments, help_text; scripts/systura_cli.py::parser, decisions_parser, GLOBAL_OPTIONS`.

## Relationships

### uses UCLI-review

Compose review operations and apply its argument validation.

### uses UCLI-maintain

Compose maintenance operations and apply its argument validation, including recovery --apply.

### uses UCLI-relationships

Compose check/build arguments; no separate semantic validator is registered.
