# DCLI-catalog-parser Decisions catalog interpretation

## Definition

Interprets selected-layout type indexes and Markdown definitions, validates IDs,
locations, revision markers, grouping declarations, and typed relationships, and
constructs a numbered catalog. Checks Refines cycles and endpoint rules. Missing
reviewable pins become diagnostics, not fabricated assessments. Separate preparation
paths admit bounded unnumbered initialization or reindex drift before strict output
validation. Current writes require the Decisions layout.

## Boundary

Does not validate relationship-index byte equality, infer material meaning, validate
retained pin existence, or parse Entities models. Historical input layout is selected
from that state, not reinterpreted through today's paths.

## Identity rationale

Centralizes the grammar and invariants used by every command family.

## Kind labels

- service

## Source locators

- scripts/systura_catalog.py — parse_catalog, load_records, load_edges, prepare_init, prepare_reindex, require_write_layout

## Relationships

### part-of DCLI-cli responsibilities

Supplies this responsibility within DCLI-cli.

### uses DCLI-snapshot

Interprets captured or proposed bytes and their state context.

### uses DCLI-catalog

Constructs records, edges, and diagnostics; preparation views are not validated catalogs.
