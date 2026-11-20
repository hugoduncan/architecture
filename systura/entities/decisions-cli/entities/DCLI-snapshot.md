# DCLI-snapshot Captured repository content

## Definition

A state-tagged mapping from root-relative paths to exact bytes, with observed symlink
paths, optional commit provenance, and working inventory observations. Snapshot values
can describe captured or proposed content; their existence does not imply validation.

## Boundary

Not a live filesystem or a catalog. Working inventory supports capture checks and is
not logical record identity. No path, field, file instance, or byte becomes an entity.

## Identity rationale

Makes the unvalidated byte boundary distinct from parsed catalog structure.

## Kind labels

- value-contract

## Source locators

- scripts/systura_catalog.py — Snapshot

## Relationships

### part-of DCLI-repository-io responsibilities

Supplies this responsibility within DCLI-repository-io.
