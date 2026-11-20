# DCLI-publish-files Journal and publish working bytes

## Definition

Computes changed paths, exclusively creates and flushes a journal containing before
and after bytes, runs the immediate input recheck, checks allowed path types, and writes
or removes files. File replacements use a temporary file, fsync, and os.replace.
Verifies resulting bytes before deleting the journal. Failure after writes can leave
the journal for recovery; a pre-write recheck/path-check failure removes it.

## Boundary

Caller holds the operation lock. Atomic replacement applies per file, not to the whole
set. No changes means recheck without a journal. Does not supply semantic validation,
Git commits, or complete protection from non-cooperating writers.

## Identity rationale

Makes interruption handling and the physical write boundary independently referable.

## Kind labels

- operation

## Source locators

- scripts/systura_publish.py — publish, atomic_write, safe_path

## Relationships

### part-of DCLI-publisher responsibilities

Supplies this responsibility within DCLI-publisher.
