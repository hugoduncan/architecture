# Semantic presentation: Priority, hooks, and skill application

Part of [semantic presentation](../semantic-presentation.md).

## Priority (separate from representation)

A separate function maps domain status to priority:

- `high`: failed read, structural `error`, freshness `stale` or `pending`, evidence
  disagreement. With the current CLI, a structural `error` diagnostic occurs only in
  a failed read (see [catalog errors](../read-boundary.md#catalog-errors)).
- `medium`: `unassessed`, structural `incomplete`, stale-labeled data.
- `low`: `fresh`, non-reviewable relationships, other content.

Priority sets the `data-priority` hook and the order inside a findings list: high,
then medium, then low, in CLI order inside each group. Each item always shows its
status and reason as text. Priority never changes status, meaning, identity, or
available controls. Tests check that a different priority map leaves all meaning
fields unchanged.

## Styling hooks

Use `data-intent`, `data-priority`, `data-role`, `data-state`, and `data-fallback`.
CSS reads these hooks. Color is never the only signal. Semantics stay in the
presentation and render modules, not in CSS.

Each hook carries one value set. `data-state` carries only the load-state frame.
Each observation block (see
[read-state label](representation-selection.md#read-state-label)) sets it, and
no other element does. A failure display in the place of a block is that block.
The value is the frame of the latest read of that block:

- `loading`: the read is in progress.
- `failed`: the read failed. A kept earlier result shows only with its stale label.
- `stale`: the read succeeded, but its result is marked stale and is not read
  again, for example a loaded history list after Refresh, or a kept basis when
  read 4 does not run.
- `ready`: the read succeeded, and its result is not marked stale.

A part with no observation block sets no `data-state` (see
[read-state label](representation-selection.md#read-state-label)).

No hook carries the read state (`working`, `head`, `retained`). It is visible text
in the block only. The hooks add no meaning; the visible text keeps all of it.

## Skill application

| Skill principle | Application |
|---|---|
| Stable domain API | Proposition ID and edge key in all regions |
| Set high, act low | Region default intents; local representation selection |
| Separate representation and emphasis | Separate representation and priority functions |
| Small explicit vocabulary | Four intents, three priorities, one frame (load state) |
| Prefer simple props when simpler | Direct inputs; no context store |
| Expose debug on no match | Fallback text and `data-fallback` |
| Grow from real use cases | No capability or space context or review-step frame until needed |
