# DCLI-result Common CLI result contract

## Definition

The systura/2 JSON-compatible envelope carries repository, head, selected state,
scope, effect, pending IDs, and diagnostics. Commands add operation payloads; previews
add request/token/changed paths/diffs, applies report written results, and recovery
reports restored paths. Structured errors clear pending and add code/message/detail.
Diagnostics are ordered at the shared output boundary.

## Boundary

Not the publication request, internal Proposal, or integer process exit status. Help
prints documentation instead. A result's structural validity, freshness status, or
successful exit does not establish semantic approval or requirement satisfaction.

## Identity rationale

Gives the command families one common observable reporting contract.

## Kind labels

- value-contract

## Source locators

- scripts/systura_cli.py — envelope, error_result, main
- scripts/systura_review.py — run, author
- scripts/systura_relationships.py — run
- scripts/systura_maintain.py — run

## Relationships

### part-of DCLI-invocation responsibilities

Supplies this responsibility within DCLI-invocation.
