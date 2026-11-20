# UCLI-review Decisions review capability

## Definition

Register and validate review arguments and execute the selected review operation, including its existing authoring operations. Return the operation result.

## Boundary

Uses args.command. Includes the direct parser/handler boundary, not an inventory of review operations or their implementation internals.

## Identity rationale

Preserves the review group as a distinct capability reached by routing.

## Kind labels

- responsibility

## Source locators

- Baseline `f83d8a04e6636849c244dccc638dd9ae5514d6b4`: `scripts/systura_review.py::register_commands, validate_arguments, run`.

## Relationships

### accepts UCLI-handler-input

Accept review arguments and repository context.

### returns UCLI-result

Return the selected review operation result; failures may raise to shared dispatch.
