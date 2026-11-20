# DCLI-cli Decisions command-line system

## Definition

Command-line software for inspecting Decisions records and retained revisions,
reporting direct pin freshness, preparing explicit authoring changes, maintaining
navigation/indexes and lifecycle, and applying or recovering working-tree edits.
Its three entry points share one invocation and publication infrastructure.

## Boundary

Does not generate requirement meaning, prove semantic judgments, stage or commit
changes, implement the Entities protocol, or provide the viewer. Read-only means no
model edits; participating reads still use a filesystem operation lock.

## Identity rationale

Anchors the responsibility decomposition of the whole CLI.

## Kind labels

- system

## Source locators

- scripts/systura_review.py — main
- scripts/systura_relationships.py — main
- scripts/systura_maintain.py — main
