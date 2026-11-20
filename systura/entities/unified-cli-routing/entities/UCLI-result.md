# UCLI-result CLI result contract

## Definition

Describe systura/2 result dictionaries with repository, head, state, scope, effect, pending, and diagnostics fields plus operation payload or error. Shared output sorts diagnostics and emits one JSON object for non-help calls. Success exits 0; tool-produced errors exit 2.

## Boundary

Help is stdout text and exit 0, not this dictionary. Command grouping does not change operation scopes or payloads. Handler results are built under ownership; JSON serialization is outside it. Excludes proof of approval from structural results.

## Identity rationale

Supplies one shared reference for handler outputs and invocation serialization without enumerating payload fields for every operation.

## Kind labels

- contract

## Source locators

- Baseline `f83d8a04e6636849c244dccc638dd9ae5514d6b4`: `scripts/systura_cli.py::envelope, error_result, main; systura/decisions/systura-cli/result-contract.md`.
