# DCLI-coordination Operation locking and journal admission

## Definition

Supplies one exclusive nonblocking advisory worktree lock for reads, previews, writes,
and recovery. Contention yields writer-busy. The stable lock file stays in place; the
OS lock releases on exit. Normal operations refuse an unfinished maintenance journal
with recovery-required; recovery is the explicit exception at invocation admission.

## Boundary

Does not coordinate arbitrary editors/Git or span human review between invocations.
Lock/journal presence is local implementation policy, not protocol approval or a
repository-wide transaction guarantee. The lock file is separate from the journal.

## Identity rationale

Explains shared operation admission independently of proposal computation and rollback.

## Kind labels

- service

## Source locators

- scripts/systura_publish.py — operation_lock, refuse_journal, journal_path

## Relationships

### part-of DCLI-cli responsibilities

Supplies this responsibility within DCLI-cli.
