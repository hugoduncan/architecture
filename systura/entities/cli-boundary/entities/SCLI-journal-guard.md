# SCLI-journal-guard Unfinished-journal guard

## Definition

Checks whether the repository maintenance journal exists. If it does, raises a
recovery-required catalog error with the journal location; otherwise returns normally.

## Boundary

Detects the journal, but does not read its content, validate recovery data, recover,
or remove it. The caller, not this guard, applies the recovery-operation exemption.

## Identity rationale

Separates interrupted-work exclusion from both lock acquisition and recovery.

## Kind labels

- operation
- collaborator

## Source locators

- scripts/systura_publish.py — refuse_journal
