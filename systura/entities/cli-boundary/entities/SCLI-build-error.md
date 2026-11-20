# SCLI-build-error Build structured error result

## Definition

Drops detail entries whose value is None. Uses a truthy input_state detail as the
result state, otherwise uses the state from context. Builds the common envelope,
clears pending, sets diagnostics, and adds error code, message, and filtered detail.

## Boundary

Constructs a mapping without printing or choosing a process exit. Preserves other
non-None detail values, including false and empty values. The caller supplies the
error classification; this operation does not infer it.

## Identity rationale

Centralizes error shaping independently of exception detection and output.

## Kind labels

- operation

## Source locators

- scripts/systura_cli.py — error_result

## Relationships

### part-of SCLI-boundary responsibilities

Supplies this responsibility within the shared CLI boundary.

### calls SCLI-build-envelope

Builds the common fields with the selected state and supplied context.

### returns SCLI-result

Returns a common envelope extended with the error member.
