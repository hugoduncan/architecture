# DCLI-proposal Computed writer proposal

## Definition

An immutable carrier for a validated request, before/after path-to-bytes maps,
preview pending IDs, and proposed diagnostics. publication_inputs exposes the
request/before/after tuple expected by the fresh-computation callback boundary.

## Boundary

Internal carrier, not a wire schema, semantic judgment, saved response, or published
state. Frozen membership does not make nested dictionaries deeply immutable.

## Identity rationale

Distinguishes computed output bytes and preview context from caller-carried hashes.

## Kind labels

- value-contract

## Source locators

- scripts/systura_publish.py — Proposal

## Relationships

### part-of DCLI-publisher responsibilities

Supplies this responsibility within DCLI-publisher.
