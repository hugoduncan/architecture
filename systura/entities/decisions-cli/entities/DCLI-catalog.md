# DCLI-catalog Numbered Decisions catalog

## Definition

A selected-state collection of proposition records, typed outgoing edges, and
diagnostics. Record includes exact definition bytes and indexed metadata for pending
comparison. Edge includes source location, target, kind, and any revision pin, with
reviewability and JSON projection behavior. Catalog derives sorted, unpinned,
three-column relationship TSV from its authored edges.

## Boundary

Groups Catalog, Record, and Edge with their operations. Not a graph of Entities,
not a historical occurrence set, and not evidence of approval. Relationships are
parsed from definitions; the stored relationship TSV is not authoritative input.

## Identity rationale

Provides a cohesive data/behavior contract shared by projections and proposed-change validation.

## Kind labels

- value-contract

## Source locators

- scripts/systura_catalog.py — Catalog, Record, Edge, pending

## Relationships

### part-of DCLI-catalog-parser responsibilities

Supplies this responsibility within DCLI-catalog-parser.
