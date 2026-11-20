# DCLI-request-validation Validate a publication request

## Definition

Checks exact required keys, version, operation-specific arguments, scalar/path/hash
shapes, sorted unique collections, file-versus-absence fields, and agreement between
operation conflict paths and captured conflict entries. Rejects malformed requests
before publication dispatch.

## Boundary

Schema checks are not freshness, authorization, path-access safety, or semantic review.
Token comparison and recomputation are separate publisher responsibilities. Success
returns normally without a result payload; invalid structure raises ValueError.

## Identity rationale

Identifies the admission check on caller-carried nested data before it drives apply.

## Kind labels

- operation

## Source locators

- scripts/systura_request.py — validate, arguments, fields, rows

## Relationships

### part-of DCLI-publisher responsibilities

Supplies this responsibility within DCLI-publisher.

### accepts DCLI-request

Checks a proposed request value; not every supplied mapping satisfies the contract.
