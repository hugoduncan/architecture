# UCLI-routing Capability handler routing

## Definition

Select the review, maintain, or relationships handler from the validated group and invoke it directly with arguments and repository context. Return the handler result without a second invocation boundary.

## Boundary

Includes CAPABILITIES and run. Excludes protocol inference, aliases, Entities/analysis execution, and operation implementation.

## Identity rationale

Identifies the direct delegation responsibility separately from admission and lock ownership.

## Kind labels

- responsibility

## Source locators

- Baseline `f83d8a04e6636849c244dccc638dd9ae5514d6b4`: `scripts/systura.py::CAPABILITIES, run`.

## Relationships

### calls UCLI-review

Invoke review.run when review is selected.

### calls UCLI-maintain

Invoke maintain.run when maintain is selected.

### calls UCLI-relationships

Invoke relationships.run when relationships is selected.

### accepts UCLI-handler-input

Receive validated arguments and the guarded repository context.

### returns UCLI-result

Return the selected handler result dictionary.
