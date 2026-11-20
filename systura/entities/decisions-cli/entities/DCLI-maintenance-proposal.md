# DCLI-maintenance-proposal Prepare navigation and lifecycle edits

## Definition

Captures managed content and Markdown navigation, prepares prior rows/definitions,
and computes change, retire, restore, or reindex output. Explicit retire/restore
operations require HEAD/index/working lifecycle and revision agreement and allocate
above retained/current numbers. Reindex rejects missing indexed/committed identities,
model/type changes, and lifecycle differences between a working definition and its
working index row. That lifecycle check does not compare against HEAD: coordinated
manual lifecycle changes to both the working definition and its row can pass without
a revision advance. New additions must be genuinely new revision-1 definitions.
Rewrites supported navigation, derives indexes, validates output, applies scoped
conflict checks, and binds changed paths.

## Boundary

Proposes rather than publishes. Reindex cannot silently discard disappeared records;
change/reindex rely on explicit non-material assertions. Retirement/restoration concern
individual Decisions records. Preview pending context describes pre-repair inputs.

## Identity rationale

Combines coordinated file/index/navigation changes under one proposal boundary.

## Kind labels

- operation

## Source locators

- scripts/systura_maintain.py — proposal, propose, reindex_admission, lifecycle_revision, block_conflicts

## Relationships

### part-of DCLI-maintain-command responsibilities

Supplies this responsibility within DCLI-maintain-command.

### uses DCLI-capture

Binds current bytes and repository inputs; reindex defers strict working catalog parsing.

### uses DCLI-repository-io

Discovers the bounded Markdown navigation inventory.

### uses DCLI-catalog-parser

Prepares drift-aware definitions and validates final catalog output.

### uses DCLI-retained-history

Checks lifecycle allocations and whether reindex additions have retained identities.

### uses DCLI-conflicts

Blocks lifecycle allocations or rewritten current identities according to operation scope.

### uses DCLI-navigation

Rewrites supported affected links in the proposed byte set.

### uses DCLI-publisher

Binds navigation inventory, allocations, inputs, and changed output paths.

### returns DCLI-proposal

Returns a named proposal with pre-write pending context and proposed-catalog diagnostics.
