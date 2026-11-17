# Semantic presentation: Vocabulary and regions

Part of [semantic presentation](../semantic-presentation.md).

## Vocabulary

Keep the vocabulary small and explicit.

- **Intent:** `overview`, `list-item`, `detail`, `review`.
- **Priority:** `high`, `medium`, `low`.
- **Frame:** load state `loading`, `ready`, `stale`, `failed`. This is the only frame.

Available space is handled only by CSS layout rules. Interaction mode is handled by
native controls. A capability context is not modeled: with no write actions, it has
no use. A review-step frame is not modeled: no region sets it and no rule reads it.
Add a context or a frame only when an actual workflow needs it, for example review
steps in the write task.

## Regions (set high)

Each region declares its default intent as a constant and passes it explicitly to
its renderers. A nested region can pass an explicit override.

| Region | Default intent | Nested override |
|---|---|---|
| Model summary | `overview` | — |
| Proposition list | `list-item` | — |
| Detail | `detail` | neighborhood diagram: `overview`; retained-history occurrence list: `list-item` |
| Findings | `list-item` | — |
| Evidence | `review` | edge facts: `detail`; basis occurrence list: `list-item`; source, basis, and current panes: `detail` with a role |

A status entry is a Finding in every region: in findings, in detail freshness, and
in evidence edge facts. With these overrides, every entity in normal display has a
supported pair. The fallback is only for a real unsupported pair.
