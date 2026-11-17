# Semantic presentation

Apply the [semantic-UI skill](../../../../.psi/skills/semantic-ui/SKILL.md) within
VIEW-D8: direct semantic inputs, no inherited context framework. This document gives
the defaults, overrides, precedence, and fallback that VIEW-D8 left open.

## Vocabulary

Keep the vocabulary small and explicit.

- **Intent:** `overview`, `list-item`, `detail`, `review`.
- **Priority:** `high`, `medium`, `low`.
- **Frame:** load state `loading`, `ready`, `stale`, `failed`; review step `inspect`.

Available space is handled only by CSS layout rules. Interaction mode is handled by
native controls. A capability context is not modeled: with no write actions, it has
no use. Add a context only when an actual workflow needs it.

## Regions (set high)

Each region declares its default intent as a constant and passes it explicitly to
its renderers. A nested region can pass an explicit override.

| Region | Default intent | Nested override |
|---|---|---|
| Model summary | `overview` | — |
| Proposition list | `list-item` | — |
| Detail | `detail` | neighborhood diagram: `overview` |
| Findings | `list-item` | — |
| Evidence | `review` | source, basis, and current panes: `detail` with a role |

## Representation selection (act low)

One function selects the representation from the entity kind and the resolved intent.
Resolved intent = explicit override, else the region default. Supported pairs:

| Entity | Intents |
|---|---|
| Proposition | overview, list-item, detail, review |
| Relationship | overview, list-item, detail, review |
| Finding | list-item, detail |
| Occurrence | list-item, detail |

For an unsupported pair, render the entity's `list-item` representation. Add visible
text: “Unsupported representation: INTENT for KIND; list item shown.” Set
`data-fallback`. Never show an empty region without a reason.

All representations of an entity show the same identity fields. For a proposition,
these are ID, revision, lifecycle, and pending state. For a relationship, these are
the edge key and pin. Representations differ in the fields they add, not in the
values of shared fields.

## Priority (separate from representation)

A separate function maps domain status to priority:

- `high`: structural `error`, freshness `stale` or `pending`, failed read, evidence
  disagreement.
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
