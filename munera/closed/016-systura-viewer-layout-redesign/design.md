# Systura viewer layout redesign

## Intent

Make the Systura viewer layout efficient and coherent. A developer must see the
selected proposition, its links, and the global controls at the same time, without
long page scrolls. The layout must be a design, not a side effect of the DOM order.
Success means that one selected layout replaces the current layout, and all
current read-only behavior stays the same.

Status: **design stable.** Round 1 compared four layouts. Round 2 refined the
graph-first layout as **B2**, and the user selected it (see
[mockups](mockups/index.html)). The user then put the top-level and model-map
views in scope. Pure presentation inputs and compact regional provenance are implemented. Full-width global/filter bars and compact proposition rows with metadata disclosures and freshness attention marks are implemented. List type/attention controls are wired; neighborhood type filtering is wired. Definition, relationships, and neighborhood now render into separate regions. Evidence replaces the definition below the graph, with keyboard focus on entry and restoration on Close. The current viewer regression suite passes after compact-provenance and relationship-region assertion repairs. Final verification after the remaining layout changes stays open. The three desktop content panes now scroll independently and stack at narrow widths. The graph and definition have separate center slots; links and history occupy the right pane. Relationship rows now use compact navigation lines, exact-fact disclosures, and graph-title annotations; freshness marks and attention-first groups now update on every freshness-region change. A freshness-only attention summary now reports current or explicitly retained stale counts on every regional change. Pure drawer inputs now also supply separate attention and unknown groups, with unavailable current groups kept distinct from valid empty groups. These groups now render with exact freshness facts, separate unknown rows, source/target navigation, and explicit retained-stale labels. They now sit in a native findings drawer, closed by default, with the attention summary visible in its disclosure control. Keyboard opening and evidence Close restoration are verified. Needs attention, Structural, and Freshness now have keyboard-operated tabs; each stream retains its category controls, counts, and separate observation. Close reveals the original findings tab before restoring focus. Desktop panes now fill the remaining viewport height, with a bounded scrolling findings drawer. The existing browser layout check verifies no page scroll with the drawer open and closed at 1440×900, including long content and expanded provenance. Final model-scale layout checks remain in `steps.md`. Regional attention wiring and the affected renderer, facets, findings, evidence, and layout checks are verified. Pure neighborhood ordering, type exclusions, safe bundles, expansion, and wrap thresholds are implemented and tested. A separate neighborhood renderer now consumes these inputs with native endpoint links and bundle buttons with stable control identities, directed text arrows, fixed slots, and separate annotation disclosures. Application render boundaries now preserve graph focus by stable identity across label and order changes, with owning-region fallback for removed controls. The application now uses the interactive neighborhood with full regional inputs, type filtering, and bundle state. The integrated smoke checks directed and parallel edges, cycles, pointer selection, and narrow visibility. Integrated endpoint keyboard navigation and type-filter hidden counts now pass. The application evidence smoke checks now use the compact graph center and retain exact revision, lifecycle, and pending-state comparisons in the list and definition. Integrated bundle Space/Enter activation, expansion reset on selection, and removed-button focus fallback now pass. The neighborhood now has a text-and-line-style status legend for attention, unknown, and other links, including pending-match and bundle limits. Slice 3 is complete. Pure top-level root, scope, and entity-grouped card inputs are implemented and tested. Card membership uses the list filters without changing full-model scopes; counts distinguish hidden roots from absent roots. The standalone top-level card renderer now shows entity groups, full-scope counts, hidden roots, explicit unknown attention, and separate freshness facts. Real-DOM checks pass. Top-level cards now use the application selection action and return to neighborhood mode. A native mode control switches between these two implemented views without reads or selection changes. Overview content has separate graph provenance, including retained and unavailable states. Working/HEAD navigation and filtering pass the existing browser smoke flow. Pure model-map coordinates now use full-graph refinement components, longest-parent levels, stable entity/ID order, and fixed wrapped slots. Cycle, retired-node, input-order, and filter-membership checks pass. Pure map display inputs now preserve fixed coordinates and canvas bounds while filtering nodes and visible-endpoint edges. Selection highlights and full-model outgoing attention remain separate from coordinates; failed freshness retains unknown marks and separate evidence. The standalone map renderer now shows fixed-position native node links, selection marks, full focus-visible titles, outgoing-attention accessible names, hidden counts, and distinct empty states. Real-DOM checks pass. The standalone map now renders directed edges, faint background links, selected-link emphasis, status line styles, and text disclosures with separate freshness facts. Renderer checks cover hidden endpoints, parallel kinds, and self-loops. The application now exposes all three modes. Map selection uses the existing read action and stays in map mode; filtering and selection keep coordinates. Working/HEAD pointer navigation and native focus pass the existing browser smoke flow. Integrated native keyboard mode changes and map Enter selection now pass, including visible focus, selection retention, unchanged observations for mode changes, and Back. Both overview modes now pass the real-browser initial-loading and empty-model checks, including refresh and search. Both overview modes now pass retained-stale failure and explicit recovery checks in the existing browser smoke flow. Widen graph now hides both side panes behind labeled restore rails without rebuilding content. Either rail restores both panes and returns focus to the width control. Evidence Close reveals a collapsed links pane before restoring its opener. Desktop and narrow pointer checks pass. Native keyboard activation of Widen graph and both restore rails now passes, with focus restoration, unchanged selection, map positions, and observations. Full post-layout regression passes: 113 Node tests and 408 Systura Python tests. The long-value layout smoke now covers all three modes, native links, restore rails, and resize selection retention; top-level links wrap long IDs and titles at narrow widths. The user guide now documents B2 navigation and verified evidence limits. The final automated keyboard pass covers controls, graph links, bundles, tabs, evidence Close, and selection retention across 320/1440 px resize. All seven project choices are reconciled with implementation in `project-decisions.md`; no new component entity was introduced. Final automated model-scale measurements pass on the 142-proposition repository snapshot; narrow document scrolling remains long. See slice 5f in `implementation.md` for measurements and acceptance limits. Systura records VIEW-D23–VIEW-D29 now capture the seven choices. VIEW-D24 replaces retired VIEW-D18 while retaining model-summary filters. Working definitions and indexes validate; reviewable links remain unassessed. Working-state orientation and final diff handoff are complete. No full conformance or approval is claimed.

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
[viewer model](../../../systura/decisions/systura-viewer/INDEX.md):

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
9. VIEW-D18: model summary and a non-interactive neighborhood diagram; a
   whole-model layout needs a separate decision. This task changes the interaction
   part and makes the whole-model decision. See [project decisions](project-decisions.md).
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
- Three graph area modes: neighborhood (with the large-neighborhood rule),
  top-level propositions, and a whole-model map. See [graph area modes](#graph-area-modes).
- Use of the full viewport width, with panes that scroll independently.
- One-line list rows and one-line relationship rows.
- Endpoint titles in relationship rows.
- Selectable neighborhood nodes that open the endpoint, with keyboard access.
- Compact per-region provenance: one line, with the full detail in a disclosure.
- Compact findings presentation, with category counts visible.
- Narrow-width fallback (one column) that keeps all content reachable.

Out of scope:

- New CLI reads, new CLI fields, or changes to the CLI.
- A general graph layout engine (VIEW-D4). The model map uses a fixed layout
  rule computed in plain JavaScript.
- Map zoom, pan, and dragging. Performance guarantees for large models.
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
- The list type toggles (requirements, decisions, qualities) filter the list and
  the neighborhood graph. They replace the single-select type facet with a
  multi-select one. Show what the toggles hide, in the list and in the graph.
  The selected proposition stays visible in the graph center when its type is
  hidden. The top-level view and the model map follow the toggles too.
- The top-level view and the model map use only the graph read. It already
  includes all nodes and edges; no new CLI read is necessary.

## Selected layout (B2)

The [neighborhood mockup](mockups/b2-neighborhood.html) is the reference. From top
to bottom:

1. **Global bar** (full width): name, Back, Working/HEAD selector, Refresh, and a
   one-line provenance summary with a disclosure.
2. **Filter bar** (full width): search, entity and lifecycle facets, model summary
   counts that apply filters, shown and hidden counts, and Clear filters.
3. **Panes** (fill the remaining height; each scrolls independently):
   - Left: proposition list. Header with type toggles and a "needs attention"
     toggle. One-line rows: ID, title, attention marks.
   - Center top: graph area with a mode switch (Neighborhood, Top level, Model
     map), a Widen graph control, and a status legend. Nodes are links.
   - Center bottom: selected proposition: header (ID, title, type, lifecycle,
     pending, entity, revision, read provenance) and literal definition.
   - Right: links pane. "Needs attention" group first, then other links. Each row:
     direction, kind, endpoint ID and title, status text, Inspect evidence where
     applicable. Retained history below.
4. **Findings drawer** (full width, bottom): closed by default, with a one-line
   attention summary. When open: "Needs attention" (freshness), Structural, and
   Freshness tabs.

Link evidence keeps its current behavior. The plan selects its place in B2 (for
example, it replaces the definition area or opens over the center column).

## Graph area modes

One mode switch above the graph. The mode does not change the selection, the
definition, or the links pane. Each mode is an additional route; the list and the
links pane stay the non-spatial route (VIEW-R11).

- **Neighborhood** (default): the selected proposition and its direct links.
  Apply the type toggles and the large-neighborhood rule below.
- **Top level:** a top-level proposition is an active requirement that refines
  nothing. Show one card for each, grouped by entity, with the number of
  requirements that refine it (transitively), the number of propositions with
  addresses or depends-on links into that scope, and the count of those links that
  need attention. Selecting a card selects the proposition and switches to the
  neighborhood mode.
- **Model map:** all propositions, grouped by entity in clusters. Inside a cluster:
  rows by requirement refinement level, then decisions, then qualities; ID order
  in each row. Positions follow only from the graph read, so they are the same for
  the same model. Show all links faintly and the links of the selection with the
  status styles. Mark propositions that have outgoing links that need attention,
  with text in the accessible name, not only a border. Selecting a node selects
  the proposition and stays in the map.
- **Filters:** the top-level view and the map show the propositions that the list
  shows (type toggles, entity, lifecycle, search), with hidden counts. The
  neighborhood applies only the type toggles, because its links cross entities.
- **Widen graph:** collapses the list and links panes to labeled rails, so the
  graph uses the full width. The rails restore the panes. The definition stays
  below the graph. At 1440 px the map needs this: in the center column its labels
  are about 7 px.

## Large-neighborhood rule

Apply these steps to each side (incoming, outgoing) of the neighborhood graph:

1. **Attention first.** Order links: stale, no reviewed pin, fresh, not
   reviewable. Show stale and no-pin links as individual nodes always.
2. **Bundle by kind.** Collapse the other links of one kind into one
   "+N kind" node when N > 6. Selecting the bundle expands it in place. The links
   pane always lists all links.
3. **Compact wrap.** When a side has more than 8 nodes, show ID-only nodes in two
   columns. The title shows on hover and on focus, and is the accessible name.

The thresholds (6, 8) are starting values; the plan can tune them. See the
[bundled](mockups/b2-large-neighborhood.html) and
[expanded](mockups/b2-large-expanded.html) mockups.

## Layout options

See [mockups/index.html](mockups/index.html).

### Round 2 — B2: graph-first with definition (selected)

| Page | Shows |
|---|---|
| [Neighborhood](mockups/b2-neighborhood.html) | List with type toggles; graph above definition; links pane with "needs attention" first; findings drawer closed, with an attention summary bar |
| [Findings open](mockups/b2-findings-open.html) | Drawer open on "Needs attention" (freshness stream); structural findings in their own tab |
| [Large neighborhood, bundled](mockups/b2-large-neighborhood.html) | VIEW-R1, 18 incoming links: 17 refines links in one "+17 refines" node |
| [Large neighborhood, expanded](mockups/b2-large-expanded.html) | Bundle expanded: compact two-column nodes, kind summary |
| [Top level](mockups/b2-top-level.html) | Refinement roots for each entity, with scope size and attention counts |
| [Model map](mockups/b2-model-map.html) | All 142 propositions, grouped by entity, at fixed computed positions |
| [Model map, widened](mockups/b2-model-map-wide.html) | List and links panes collapsed to rails; the map uses the full width |

Large-neighborhood strategies offered in round 2. The user accepted 1, 3, and 2;
see the [rule](#large-neighborhood-rule):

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

Round-2 answers: (1) B2 is the layout; (2) first neighborhood only, then the
user put the top-level and model-map views in this task; (3) attention first,
bundle by kind, and compact wrap; (4) the type toggles filter the list, the graph,
and the map; (5) the top-level definition is acceptable. The user confirmed the mode behavior in
[graph area modes](#graph-area-modes).

## Acceptance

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
- The list type toggles hide and show requirements, decisions, and qualities in
  the list and in the graph, with visible hidden counts.
- On a side with more than 6 non-attention links of one kind, the graph shows one
  bundle node; selecting it, by pointer or keyboard, expands it. Attention links
  are never bundled.
- On a side with more than 8 nodes, the graph uses compact two-column nodes whose
  accessible names include the title.
- The mode switch changes between neighborhood, top level, and model map, by
  pointer and keyboard, and keeps the selection.
- The top-level view shows one card for each active requirement that refines
  nothing, among the propositions that the list shows. Selecting a card selects it
  and shows its neighborhood.
- The model map shows every proposition that the list shows, at the same positions
  for the same graph read. Selecting a node selects it; its links are highlighted
  with status text available.
- Widen graph collapses and restores the list and links panes, by pointer and
  keyboard, without loss of selection.
- At 320 px width, all content and actions stay reachable.
- All current read-only behavior and its tests continue to pass, except tests
  that check the replaced layout.
