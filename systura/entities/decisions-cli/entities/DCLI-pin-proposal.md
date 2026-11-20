# DCLI-pin-proposal Prepare one relationship pin

## Definition

Checks an existing working Depends on or Addresses edge and the caller's source
classification. The target revision must be the current committed revision with no
pending target changes and retained provenance. Replaces the selected authored pin
line while preserving its line terminator, validates output, and returns a bound proposal.

## Boundary

Requires caller affirmation at argument admission; it cannot establish semantic
reconciliation. Does not create an absent edge, change the target revision, or publish.
Source may be new, non-material, or explicitly prepared-material under distinct checks.

## Identity rationale

Target readiness and source classification make pin preparation independently useful.

## Kind labels

- operation

## Source locators

- scripts/systura_authoring.py — pin_proposal, check_target, check_source

## Relationships

### part-of DCLI-authoring responsibilities

Supplies this responsibility within DCLI-authoring.

### returns DCLI-proposal

Returns named Proposal containing request, before/after bytes, pending IDs, and proposed diagnostics.
