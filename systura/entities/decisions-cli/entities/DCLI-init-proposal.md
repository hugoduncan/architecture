# DCLI-init-proposal Prepare new-definition numbering

## Definition

Admits a bounded new ID with no committed or retained identity, subject to staged
revision/path constraints. Inserts Revision: 1 and required derived rows into a prepared
draft, or accepts an already initialized active pending revision-1 record at the exact
path as a no-op. Validates proposed output and binds the required writes.

## Boundary

Not migration, resurrection of retained IDs, or generation of definition meaning.
Requires an authored draft. Conflicts for any revision of the ID block initialization.

## Identity rationale

Identifies the new-definition admission boundary separately from revision advancement.

## Kind labels

- operation

## Source locators

- scripts/systura_authoring.py — init_files, init_proposal
- scripts/systura_catalog.py — prepare_init

## Relationships

### part-of DCLI-authoring responsibilities

Supplies this responsibility within DCLI-authoring.

### returns DCLI-proposal

Returns the initial-numbering proposal and diagnostics without publication.
