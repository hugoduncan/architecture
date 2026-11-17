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
| Detail | `detail` | neighborhood diagram: `overview`; retained-history occurrence list: `list-item` |
| Findings | `list-item` | — |
| Evidence | `review` | edge facts: `detail`; basis occurrence list: `list-item`; source, basis, and current panes: `detail` with a role |

A status entry is a Finding in every region: in findings, in detail freshness, and
in evidence edge facts. With these overrides, every entity in normal display has a
supported pair. The fallback is only for a real unsupported pair.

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
the edge key and pin. Representations differ in the fields they add. A
representation shows each shared value as its source observation supplies it and
never changes it.

ID and edge key are the same in all representations (invariant 6). Each displayed
revision, lifecycle, pending state, and pin has one named source observation
(invariant 2). This applies to every entity kind, also occurrences and findings.
Each overview, list-item, and detail representation takes these values from one
observation: the read that supplies its region or nested part. That read has the
state given in [refresh regions](read-boundary.md#refresh-regions): selected,
`head`, `working`, or retained. The representation shows that state. For example,
with working state selected, the evidence source pane (`detail`) shows `head`, the
edge facts (`detail`) show `working` and label each revision as working or
committed, and the retained-history list (`list-item`) shows `retained`. A failed read gives no representation. Its failure display shows
the reported state beside the requested state (see
[contract validation](read-boundary.md#contract-validation)). The review
representation can take these values from more than one observation. Each value
then shows its read and state.
In link evidence, endpoint revision and lifecycle come from the head node read, and
pending flags come from the working status read (see
[link evidence](link-evidence.md#displayed-evidence)).

Values from the same state are the same when no repository change occurs between
their reads. Values from different states can differ. For example, for a pending
proposition with working state selected, the detail region shows the working
revision. The evidence region shows the committed revision from the `head` read.
Each value shows the state and provenance of its observation, so such a difference
stays traceable. Source and target labels in the neighborhood diagram are ID
labels, not proposition representations (see
[overview](exploration-and-findings/state-filters-and-overview.md#overview)).

## Priority (separate from representation)

A separate function maps domain status to priority:

- `high`: failed read, structural `error`, freshness `stale` or `pending`, evidence
  disagreement. With the current CLI, a structural `error` diagnostic occurs only in
  a failed read (see [catalog errors](read-boundary.md#catalog-errors)).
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
