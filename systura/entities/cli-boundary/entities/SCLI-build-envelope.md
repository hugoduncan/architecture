# SCLI-build-envelope Build common result envelope

## Definition

Constructs a systura/2 mapping with repository, head, state, scope, effect, pending,
and diagnostics. A truthy root is converted to text; otherwise repository is null.
Effect defaults to read. Pending and diagnostics are copied into lists.

## Boundary

Builds the common fields only, not operation payloads, schema validation, JSON text,
or exit status. It does not validate the semantic correctness of supplied values.

## Identity rationale

Provides a separately callable constructor used by both command handlers and error construction.

## Kind labels

- operation

## Source locators

- scripts/systura_cli.py — envelope

## Relationships

### part-of SCLI-boundary responsibilities

Supplies this responsibility within the shared CLI boundary.

### returns SCLI-result

Returns the common result mapping before command-specific additions.
