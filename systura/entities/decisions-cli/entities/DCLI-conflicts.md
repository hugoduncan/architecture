# DCLI-conflicts Caller-asserted material conflicts

## Definition

Normalizes manifest paths against process cwd, rejects duplicate paths, reads and
validates systura-conflicts/1 documents, records exact loaded digests, and rejects
duplicate ID/revision assertions across files. Conflicts groups assertions with blocked
identity and per-ID revision lookup. Consumers choose which identities to block.

## Boundary

Does not infer conflicts from prose, prove history, or automatically repair identity.
Structural graph/index operations can validate inputs without applying identity vetoes.
Omitted apply options retain saved conflict paths through the publisher.

## Identity rationale

Makes human-supplied conflict information distinct from detected structural errors.

## Kind labels

- service

## Source locators

- scripts/systura_conflicts.py — absolute, validate, read, load, Conflicts

## Relationships

### part-of DCLI-cli responsibilities

Supplies this responsibility within DCLI-cli.
