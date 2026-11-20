# UCLI-maintain Decisions maintenance capability

## Definition

Register and validate maintenance arguments and execute the selected maintenance operation. Recovery requires explicit --apply. Return the operation result.

## Boundary

Uses args.operation, including recover for journal admission. Excludes publication, recovery algorithm, and catalog internals.

## Identity rationale

Separates maintenance selection and its recovery exception from review and relationship capabilities.

## Kind labels

- responsibility

## Source locators

- Baseline `f83d8a04e6636849c244dccc638dd9ae5514d6b4`: `scripts/systura_maintain.py::register_commands, validate_arguments, run`.

## Relationships

### accepts UCLI-handler-input

Accept maintenance arguments and repository context.

### returns UCLI-result

Return the selected maintenance result; failures may raise to shared dispatch.
