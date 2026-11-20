# SCLI-result Common CLI result value

## Definition

A mapping that carries format systura/2 and repository, head, state, scope, effect,
pending, and diagnostics metadata. Repository/head/state/scope may be absent as null
at early failure. Pending and diagnostics are lists. Error results additionally carry
code, message, and detail under error; successful handlers can add operation payloads.
The invocation boundary expects diagnostics to be sortable and the result to be JSON
serializable. The constructor alone does not enforce this expectation.

## Boundary

Describes the common value contract, not a particular dictionary, full operation
payload schema, JSON wire string, or exit code. No field or individual diagnostic is
modeled separately. Help is plain documentation output rather than this value.

## Identity rationale

Distinguishes values supplied by constructors and handlers from operations that print them.

## Kind labels

- value-contract

## Source locators

- scripts/systura_cli.py — envelope, error_result, main

## Relationships

### part-of SCLI-boundary responsibilities

Supplies this responsibility within the shared CLI boundary.
