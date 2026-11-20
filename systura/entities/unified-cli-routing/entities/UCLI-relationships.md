# UCLI-relationships Decisions relationships capability

## Definition

Register check/build arguments and execute relationship discovery or index construction through the selected operation. Return its result.

## Boundary

Uses args.command. Excludes relation parsing internals and semantic approval judgments.

## Identity rationale

Keeps relationship operations distinct despite the common public entry.

## Kind labels

- responsibility

## Source locators

- Baseline `f83d8a04e6636849c244dccc638dd9ae5514d6b4`: `scripts/systura_relationships.py::register_commands, run`.

## Relationships

### accepts UCLI-handler-input

Accept relationship arguments and repository context.

### returns UCLI-result

Return the selected relationship result; failures may raise to shared dispatch.
