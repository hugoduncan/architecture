# DCLI-freshness Direct pin freshness reporting

## Definition

For selected Depends on and Addresses edges, checks scoped caller conflicts and pin
provenance, including the explicit prepared pending-target case. Reports endpoint
pending state before unassessed, stale, or fresh comparison against committed target
revision. Separates lifecycle, selected revisions, committed revisions, and comparison
reason. Status can select one source or all sources.

## Boundary

No transitive freshness or approval. Errors precede normal statuses. A matching pin
is not proof that the relationship remains appropriate; a pending target can supply
a prepared pin basis without becoming a committed reference.

## Identity rationale

Isolates the review-attention calculation from graph discovery and semantic judgment.

## Kind labels

- service

## Source locators

- scripts/systura_review.py — edge_conflict, freshness_entry, freshness

## Relationships

### part-of DCLI-review-command responsibilities

Supplies this responsibility within DCLI-review-command.

### uses DCLI-catalog

Reads selected and committed endpoints and direct reviewable edges.

### uses DCLI-retained-history

Checks numbered revision availability for pin bases.

### uses DCLI-conflicts

Checks selected/committed endpoints and the pin at the relevant identity/revision scope.
