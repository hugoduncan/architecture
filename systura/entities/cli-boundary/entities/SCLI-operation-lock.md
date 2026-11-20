# SCLI-operation-lock Repository operation lock

## Definition

A context-managed operation that acquires an exclusive, nonblocking advisory file
lock at the repository journal-derived lock path. Lock contention raises a writer-busy
catalog error. The context releases the lock on exit and keeps the lock file in place.

## Boundary

Coordinates participating CLI operations, not arbitrary editors or Git commands.
Does not span separate invocations or human review, and does not by itself guarantee
transactional publication. Describes the operation, not a lock handle or file instance.

## Identity rationale

The duration and cooperation limit of mutual exclusion need an independent boundary reference.

## Kind labels

- operation
- collaborator

## Source locators

- scripts/systura_publish.py — operation_lock
