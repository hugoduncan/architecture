# DCLI-request Caller-carried publication request

## Definition

Version-1 value contract binding repository, operation name/arguments/conflict paths,
captured inputs, allocation evidence, and changed-path before/after hashes. The capture
includes HEAD/ref identities, index storage/entries, history configuration, exact file
observations, directories, path inventories, and conflict documents/digests. A SHA-256
token of canonical JSON binds this request for the preview/apply comparison.

## Boundary

Not a secret credential, lock, proof of semantic judgment, or stored server session.
It does not carry every proposed output byte; apply recomputes them. No individual
field or capture entry is an entity. This format is separate from the systura/2 result.

## Identity rationale

The exact round-trip contract needs a reference independent of proposal computation.

## Kind labels

- value-contract

## Source locators

- scripts/systura_publish.py — request, token, load_preview
- scripts/systura_request.py — validate

## Relationships

### part-of DCLI-publisher responsibilities

Supplies this responsibility within DCLI-publisher.
