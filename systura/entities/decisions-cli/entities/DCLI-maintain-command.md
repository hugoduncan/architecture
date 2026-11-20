# DCLI-maintain-command Navigation and lifecycle commands

## Definition

Public routes: change, retire, restore, reindex, recover. Change and reindex require
an explicit non-material assertion. All ordinary operations preview by default and
apply only with saved preview/token and matching arguments. Recover requires --apply
and performs rollback, not a preview/apply round trip. Results describe working state
or recovery state; successful writes remain pending Git changes.

## Boundary

Change preserves proposition ID/model/type and cannot perform lifecycle moves.
Retire/restore operate on Decisions propositions, not Entities models. Recovery does
not supply semantic approval or re-run the failed command.

## Identity rationale

Explains the maintenance surface and the separate recovery admission path.

## Kind labels

- command-family

## Source locators

- scripts/systura_maintain.py — arguments, operation_arguments, run, main

## Relationships

### part-of DCLI-cli responsibilities

Supplies this responsibility within DCLI-cli.

### uses DCLI-invocation

Uses shared parsing/reporting and operation locking; recover is admitted despite an unfinished journal.

### uses DCLI-maintenance-proposal

Ordinary routes compute bounded, validated proposed bytes.

### uses DCLI-publisher

Uses presentation and saved-preview apply for ordinary operations.

### uses DCLI-capture

Captures post-write catalogs and pending context.

### uses DCLI-conflicts

Validates supplied conflict files even for recovery; rollback restores bytes rather than resolving identities.

### uses DCLI-recovery

The recover wrapper invokes guarded journal rollback.
