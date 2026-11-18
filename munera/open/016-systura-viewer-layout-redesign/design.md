# Systura viewer layout redesign

## Intent

Make the Systura viewer layout efficient and coherent. A developer must see the
selected proposition, its links, and the global controls at the same time, without
long page scrolls. The layout must be a design, not a side effect of the DOM order.
Success means that one selected layout replaces the current layout, and all
current read-only behavior stays the same.

Status: **design in progress.** Round 1 compared four layouts. The user prefers
the graph-first layout (B), with a visible definition area. Round 2 refines it as
**B2** (see [mockups](mockups/index.html)). Write `plan.md` and `steps.md` after
the open questions below have answers.

## Problem

The task-014 and task-015 work added regions in DOM order. Nobody designed the
page layout. Measured on 2026-11-17, at 1440×1000 px, with VIEW-R2 selected, on
this repository (142 propositions):

1. **Width is lost.** `main` has a maximum width of 70rem (1120 px). At 1440 px,
   320 px of width stays empty.
2. **Global controls are in one column.** Graph observation, model summary, and
   facet filters are in the left column. They apply to the full page, not only
   to the list. The model summary is 417 px high.
3. **List rows are tall.** Each list row shows its fields as a vertical
   definition list. A row is approximately 214 px high. The list is
   approximately 30,400 px high.
4. **Relationship rows are tall and show no titles.** Each incoming or outgoing
   row shows source, target, direction, kind, pin, and meaning as vertical fields.
   A row is approximately 200 px high. The row shows the endpoint ID but not the
   endpoint title. The node read (`node --content`) does not supply endpoint titles.
5. **The graph is not interactive.** The neighborhood SVG is below the
   relationship lists. Its nodes cannot be selected. VIEW-D18 selected this
   behavior: "a non-interactive SVG … Navigation stays in the lists."
6. **Findings are at the bottom of a very long page.** Structural findings start
   at y ≈ 31,400 px. The page is 251,256 px high. Freshness findings use 178,153 px.
7. **Provenance blocks repeat.** Each region shows a "Read state" block and a
   provenance disclosure. These blocks use vertical space in each region.

## Context

Enclosing purposes, qualities, and decisions from the
[viewer model](../../../systura/systura-viewer/INDEX.md):

1. VIEW-R2: graph overview, searchable list, and detail; active filters and counts.
2. VIEW-R3: directed typed relationships.
3. VIEW-R4: state and per-read provenance. Each displayed value comes from one
   observation.
4. VIEW-R9: representation follows intent and context, such as available space.
5. VIEW-R10: findings priority without hidden meaning.
6. VIEW-R11: keyboard operation, visible focus, a non-spatial route, and use at
   narrow widths.
7. VIEW-D4: plain HTML, CSS, and JavaScript; no build step and no layout engine.
8. VIEW-D13/D17/D19: separate observations, separate finding streams, and one
   global state selector.
9. VIEW-D18: model summary and a non-interactive neighborhood diagram. This task
   can change the interaction part. See [project decisions](project-decisions.md).
10. VIEW-D21: prototype test budget.

**Base:** task 015 is closed. This task changes the presentation of the task-015
viewer. It keeps the six fixed CLI reads, read ordering, state rules, and
failure behavior.

## Scope

In scope:

- Page structure: global bar, filter and summary bar, panes, and findings placement.
- Graph-first center column: graph area above a visible definition area.
- Type toggles (requirements, decisions, qualities) in the list header, and a
  "needs attention" toggle.
- Clear marking of links that need attention: in the list, the graph, the links
  pane, and a findings drawer.
- Graph area modes: neighborhood, top-level propositions, and whole-model map
  (subject to open question 3).
- A strategy for large neighborhoods.
- Use of the full viewport width, with panes that scroll independently.
- One-line list rows and one-line relationship rows.
- Endpoint titles in relationship rows.
- Selectable neighborhood nodes that open the endpoint, with keyboard access.
- Compact per-region provenance: one line, with the full detail in a disclosure.
- Compact findings presentation, with category counts visible.
- Narrow-width fallback (one column) that keeps all content reachable.

Out of scope:

- New CLI reads, new CLI fields, or changes to the CLI.
- A general graph layout engine (VIEW-D4). A model map, if selected, uses a
  deterministic layout computed in plain JavaScript.
- Writes, review judgments, and pin confirmation.
- Persistent layout preferences.
- Visual theme work beyond what the layout needs.

## Constraints

- Do not change domain meaning, read routes, read order, or observation rules.
- Endpoint titles come from the graph read, not the node read. Show them as
  annotations of the graph observation. Use the same pattern as the current list
  membership annotation (`renderMembership`). When the graph read is stale,
  failed, or does not contain the endpoint, show the ID only, with a clear state.
  Do not put a graph-read title in the node-read fields.
- Keep the lists as a non-spatial route (VIEW-R11). Graph nodes are an additional
  route, not the only route.
- Graph nodes must have accessible names and keyboard focus.
- Definition text stays literal (VIEW-D9).
- Structural and freshness findings stay separate streams (VIEW-D17).
- Keep the 320 px layout check. All content must stay reachable at narrow widths.
- "Needs attention" comes from the freshness stream (`status --all`) only:
  links that are stale or that have no reviewed pin. Show it with the freshness
  observation. Do not merge it with structural findings. VIEW-D17 requires two
  streams with their own observations and no combined verdict. Note: today the 95
  structural `incomplete-pin` findings and the 95 freshness `unassessed` entries
  report the same links. Show this as two counts, not one merged count.
- Attention annotations in list rows, graph edges, and link rows also come from
  the freshness observation. When that read is stale or failed, show that state;
  do not show "no attention needed".
- Mark link status with line style and text, not color alone (VIEW-R10, VIEW-R11).
- Top-level propositions and the model map use only the graph read. The graph read
  already includes all nodes and edges; no new CLI read is necessary.

## Layout options

See [mockups/index.html](mockups/index.html).

### Round 2 — B2: graph-first with definition (current direction)

| Page | Shows |
|---|---|
| [Neighborhood](mockups/b2-neighborhood.html) | List with type toggles; graph above definition; links pane with "needs attention" first; findings drawer closed, with an attention summary bar |
| [Findings open](mockups/b2-findings-open.html) | Drawer open on "Needs attention" (freshness stream); structural findings in their own tab |
| [Large neighborhood](mockups/b2-large-neighborhood.html) | VIEW-R1, 18 incoming links: compact two-column nodes, attention-first order, kind summary |
| [Top level](mockups/b2-top-level.html) | Refinement roots for each entity, with scope size and attention counts |
| [Model map](mockups/b2-model-map.html) | All 142 propositions, grouped by entity, at fixed computed positions, with the links of the selected proposition highlighted |

Large-neighborhood strategies (answer to round-1 question 4). They can be combined:

1. **Attention first.** Order links by status: stale, no reviewed pin, fresh, not
   reviewable. Show attention links individually always.
2. **Compact wrap.** Above about 8 nodes on one side, show compact nodes (ID only,
   title on hover and focus) in two columns. Shown in the mockup.
3. **Bundle by kind.** Collapse each kind group above a threshold into one
   "+N refines" node that expands in place or filters the links pane.
4. **Follow the list toggles.** Hide types that the list hides.
5. **Scroll, do not shrink.** Keep a fixed node size; scroll the graph area.

### Round 1 — four layout options

Each round-1 mockup uses the same data: VIEW-R2 selected, with the entity filter
set to `systura-viewer`.

| Option | Shape |
|---|---|
| [A — Workbench](mockups/a-workbench.html) | Global bars; list, definition, and links with graph in three panes; findings in a bottom drawer |
| [B — Graph-first](mockups/b-graph-first.html) | Global bars; list; large graph above detail tabs; findings in a side panel |
| [C — Document with link margins](mockups/c-document-margins.html) | Explore and Findings views; list drawer; incoming links left of the definition, outgoing links right |
| [D — Table with split detail](mockups/d-table-split.html) | Sortable proposition table with counts above; detail below in two columns |

All options share these properties: full-width global bars, one-line rows,
endpoint titles, selectable graph nodes, independent pane scrolling, and compact
provenance.

Round-1 answers: (1) graph-first, with a definition area; (2) a drawer, with clear
marking of links that need attention; (3) a whole-model map is of interest, or a
toggle with top-level propositions; (4) no preference; see the strategies above.
The user also asked for type toggles in the list.

Open questions (round 2):

1. Is B2 the layout? Is the definition area large enough below the graph?
2. Graph modes: neighborhood only, or also top level, model map, or both?
   The model map is small in the center column at 1440 px. Must the map mode
   widen the graph area (for example, collapse the list or the links pane)?
3. Which large-neighborhood strategies (1–5)?
4. Type toggles: do they filter only the list, or the graph too? Do they replace
   the type facet select (they make the type facet multi-select)?
5. Top level: is "active requirement that refines nothing" the right definition?
   It gives 44 roots; many `systura` requirements have no parent.

## Acceptance (draft; complete after the layout selection)

- At 1440×900 px, the page does not scroll. Panes scroll independently.
- Global controls, state, provenance summary, search, facets, and model summary
  span the full width.
- A list row and a relationship row each use one line at desktop widths.
- Each relationship row shows the endpoint title from the graph observation, or
  an explicit state when no title is available.
- Selection of a neighborhood node opens that endpoint, by pointer and by keyboard.
- The definition stays visible together with the graph at 1440×900 px.
- Each link that is stale or has no reviewed pin is marked, with text, in the
  links pane and in the graph. The drawer shows the attention count while closed.
- The list type toggles hide and show requirements, decisions, and qualities.
- At 320 px width, all content and actions stay reachable.
- All current read-only behavior and its tests continue to pass, except tests
  that check the replaced layout.
