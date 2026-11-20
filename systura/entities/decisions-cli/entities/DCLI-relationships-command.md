# DCLI-relationships-command Relationship index commands

## Definition

Check compares the selected catalog's derived relationship TSV to the exact stored
bytes and fails on missing or stale output. Working is the default selected state.
Build previews a working relationship-index replacement; build --apply requires a
saved preview and token. Derived rows contain source, kind, target, not revision pins.

## Boundary

Does not author relationships or assess proposition truth. Conflict inputs are
validated and bound but not resolved against record identities. Exact index equality
is stronger than the review validate command's catalog-structure check.

## Identity rationale

Keeps derived relationship maintenance distinct from authored meaning and freshness.

## Kind labels

- command-family

## Source locators

- scripts/systura_relationships.py — arguments, run, main

## Relationships

### part-of DCLI-cli responsibilities

Supplies this responsibility within DCLI-cli.

### uses DCLI-invocation

Uses the common parser, invocation boundary, and envelopes.

### uses DCLI-capture

Check uses read capture/recheck; build uses writer capture and post-write state capture.

### uses DCLI-catalog

Uses the catalog TSV projection as the expected relationship index.

### uses DCLI-graph-projection

Adds validation counts to successful check results.

### uses DCLI-conflicts

Validates and binds caller conflict files without using them as identity vetoes.

### uses DCLI-publisher

Build constructs a proposal and uses shared preview/apply publication.
