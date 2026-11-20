# DCLI-recovery Roll back an unfinished journal

## Definition

Under the caller-held lock, reads the journal, decodes before/after bytes, checks safe
paths, and requires every current affected file to equal either its recorded before
or after state. Only then restores all before states and removes the journal. Returns
sorted restored paths. Missing journal, malformed data, unsafe paths, or later edits
fail rather than silently guessing a rollback.

## Boundary

Not redo, a semantic repair, or full catalog validation. It does not accept a saved
preview or require a fresh proposal. It cannot claim rollback safety against arbitrary
concurrent writers outside the advisory lock.

## Identity rationale

Identifies the recovery-only path that normal journal admission must not block.

## Kind labels

- operation

## Source locators

- scripts/systura_publish.py — recover, safe_path, atomic_write

## Relationships

### part-of DCLI-publisher responsibilities

Supplies this responsibility within DCLI-publisher.

### uses DCLI-coordination

Requires the operation lock while intentionally handling the journal that blocks normal work.
