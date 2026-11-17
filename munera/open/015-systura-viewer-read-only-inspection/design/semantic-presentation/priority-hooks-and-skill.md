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

## Skill application

| Skill principle | Application |
|---|---|
| Stable domain API | Proposition ID and edge key in all regions |
| Set high, act low | Region default intents; local representation selection |
| Separate representation and emphasis | Separate representation and priority functions |
| Small explicit vocabulary | Four intents, three priorities, two frames |
| Prefer simple props when simpler | Direct inputs; no context store |
| Expose debug on no match | Fallback text and `data-fallback` |
| Grow from real use cases | No capability or space context until needed |
