# SCLI-conflict-paths Conflict option preparation

## Definition

Returns None when known_conflict was omitted; otherwise delegates to the conflict
path normalizer. It prepares file locators, not the assertions contained in those files.

## Boundary

Includes lazy collaborator import and path preparation. Excludes reading, validating,
or applying conflict declarations. None and an explicitly supplied empty collection
remain distinct at this boundary.

## Identity rationale

Keeps option-presence semantics separate from conflict-content processing.

## Kind labels

- operation

## Source locators

- scripts/systura_cli.py — known_conflicts

## Relationships

### part-of SCLI-boundary responsibilities

Supplies this responsibility within the shared CLI boundary.

### calls SCLI-normalize-paths

Invokes absolute only when the option value is not None.
