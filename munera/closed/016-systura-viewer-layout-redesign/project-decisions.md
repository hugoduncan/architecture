# Project decisions for Systura handoff

These choices govern the viewer beyond this task. Each has the Systura decision
fields, for later recording under `systura-viewer`. Local numbers are not Systura
IDs. Allocate IDs only at handoff, after index discovery. Candidate links need
review; record no reviewed pins. Record presence does not imply approval or
satisfaction.

Status: **implemented; Systura choices recorded, links unassessed.** The user selected these choices
from the [mockups](mockups/index.html) in two rounds. The reconciliation below
records implementation evidence and limits. It does not establish approval.

## 1. Use a graph-first page layout with a visible definition

- **Subject:** Spatial arrangement of the viewer regions.
- **Alternatives:** A — workbench (list, definition, links in three panes;
  findings drawer); B — graph-first (graph above detail tabs; findings side panel);
  B2 — graph-first with a visible definition; C — document with link margins;
  D — table with split detail; keep the current DOM-order layout.
- **Chosen alternative:** B2. Full-width global bar and filter bar; list on the
  left; neighborhood graph above the definition in the center; links on the right;
  findings in a bottom drawer. Panes scroll independently.
- **Rationale:** The current layout leaves 320 px unused at 1440 px and makes a
  page of approximately 251,000 px. The user preferred graph-first navigation but
  required the definition to stay visible.
- **Consequences:** Needs about 1280 px for three panes; narrow widths stack the
  panes in one column. The page itself does not scroll at desktop sizes.
- **Candidate links:** Addresses VIEW-R2, VIEW-R9, VIEW-R11. Depends on VIEW-D4.

## 2. Make neighborhood nodes selectable

- **Subject:** Interaction with the neighborhood diagram.
- **Alternatives:** Keep a non-interactive SVG (VIEW-D18); make each endpoint node
  a keyboard-focusable link that opens the endpoint, with the lists kept as the
  non-spatial route.
- **Chosen alternative:** Selectable, keyboard-focusable nodes with accessible
  names. The links pane stays a complete non-spatial route.
- **Rationale:** The user requested a clickable graph. In a graph-first layout the
  graph is a main navigation route.
- **Consequences:** Replaces the "non-interactive" and "navigation stays in the
  lists" parts of VIEW-D18. Record a revision of VIEW-D18 or a new decision that
  replaces that part. Do not rewrite VIEW-D18 silently. The model-summary part of
  VIEW-D18 stays.
- **Candidate links:** Addresses VIEW-R2, VIEW-R11. Relates to VIEW-D18.

## 3. Annotate relationship rows with titles from the graph observation

- **Subject:** Source of the endpoint title in a relationship row.
- **Alternatives:** Show the ID only; annotate the row with the title from the
  graph observation; request a new CLI field in the node read.
- **Chosen alternative:** Graph-observation annotation, with an explicit state
  when the graph read is stale, failed, or lacks the endpoint.
- **Rationale:** No CLI change. It follows the list-membership annotation pattern.
  Each displayed value comes from one observation (VIEW-R4, VIEW-D13).
- **Consequences:** A title can disagree with the node read after an external
  edit. The annotation shows its own observation state.
- **Candidate links:** Addresses VIEW-R3, VIEW-R4. Depends on VIEW-D13.

## 4. Mark links that need attention from the freshness stream

- **Subject:** Source and presentation of "needs attention" for links.
- **Alternatives:** No marking; merge structural and freshness findings into one
  row for each link; derive attention from the freshness stream only and keep
  structural findings in their own tab.
- **Chosen alternative:** Freshness-only derivation: stale or no reviewed pin,
  shown with the freshness observation, in list rows, graph edges, link rows, and
  the drawer. Line style and text mark the status, not color alone.
- **Rationale:** A merged row conflicts with VIEW-D17 (two streams, own
  observations, no combined verdict). The freshness stream has the per-link status.
- **Consequences:** The drawer shows two counts that can describe the same links
  (today: 95 and 95). Attention marks need a stale or failed state.
- **Candidate links:** Addresses VIEW-R5, VIEW-R10. Depends on VIEW-D17.

## 5. Provide neighborhood, top-level, and model-map graph modes

- **Subject:** Overview representations in the graph area.
- **Alternatives:** Neighborhood only; add top-level propositions; add a
  whole-model map with a deterministic cluster layout; add both.
- **Chosen alternative:** All three modes behind one mode switch. Top level: one
  card for each active requirement that refines nothing, grouped by entity.
  Model map: entity clusters; rows by refinement level, then decisions, then
  qualities; ID order; all links faint and the selection's links in status styles.
  A Widen graph control collapses the list and links panes to rails.
- **Rationale:** The user asked for both overview views in this task. The graph
  read already supplies all nodes and edges. A fixed layout rule needs no layout
  engine (VIEW-D4) and gives the same positions for the same model.
- **Consequences:** This is the separate whole-model layout decision that VIEW-D18
  requires. The map is small in the center column at 1440 px; Widen graph is
  needed there. No zoom, pan, or dragging; no performance guarantee for large
  models. The top-level view and the map apply all list filters; the neighborhood
  applies only the type toggles.
- **Candidate links:** Addresses VIEW-R2, VIEW-R9, VIEW-R11. Depends on VIEW-D4.
  Relates to VIEW-D18.

## 6. Present large neighborhoods by attention, kind bundle, and compact wrap

- **Subject:** Graph presentation when one side has many links.
- **Alternatives:** Attention-first order; compact two-column wrap; bundle by kind
  with expansion; follow list type toggles; fixed node size with scroll.
- **Chosen alternative:** Attention first (stale and no-pin links always
  individual); bundle other links of one kind above 6 into an expandable
  "+N kind" node; above 8 nodes on a side, compact two-column ID-only nodes.
- **Rationale:** VIEW-R1 has 18 incoming links. The order keeps links that need
  attention visible; bundles and compact nodes keep the graph readable.
- **Consequences:** The links pane always lists all links. Thresholds can change
  during implementation.
- **Candidate links:** Addresses VIEW-R2, VIEW-R10.

## 7. Use multi-select type toggles for the list and the graph

- **Subject:** Control for the type facet.
- **Alternatives:** Keep the single-select type facet; list-only toggles;
  toggles that filter the list and the graph.
- **Chosen alternative:** Requirements, decisions, and qualities toggles in the
  list header. They replace the single-select type facet and filter the list,
  the neighborhood graph, the top-level view, and the model map.
- **Rationale:** The user requested list toggles that also apply to the graph.
- **Consequences:** The type facet becomes multi-select. Hidden counts stay visible
  (VIEW-R2). The selected proposition stays at the graph center when its type is
  hidden.
- **Candidate links:** Addresses VIEW-R2. Relates to VIEW-D16.

## Completion handoff

At task completion, review each decision against the implementation. Add a
Systura decision under `systura-viewer`, or identify an existing decision that
records it. Handle decision 2 as an explicit change to VIEW-D18. Follow Systura
revision, recording, and relationship rules. Record the resulting IDs and paths here.


## Implementation reconciliation — 2026-11-18

All seven choices remain selected. No new component entity was introduced:
presentation calculations, DOM renderers, application state, and CSS remain in
the existing viewer modules. DOM regions are not new independently governed
components. No dependency, service route, or CLI read was added.

| Choice | Implementation evidence | Qualification for recording |
|---|---|---|
| 1 — B2 layout | `viewer/index.html` regions and `viewer/viewer.css` desktop grid, independent overflow, and narrow flow | Desktop breakpoint is 80rem (1280 px at the default font size). Global/filter bars are bounded at 25vh each; drawer at 30vh. Fixture checks and final 142-proposition model-scale measurements pass; see slice 5f limits. |
| 2 — Selectable neighborhood | `renderNeighborhoodLayout` in `viewer/render.mjs`; `showNeighborhood` in `viewer/app.mjs` | Native links select endpoints; complete relationship lists remain. Explicitly change VIEW-D18's non-interactive SVG and list-only navigation clauses. Preserve its model-summary choice. |
| 3 — Graph-owned titles | `renderRelationshipTitles` and `endpointAnnotation` | Titles remain separate annotations. Unavailable, stale, failed, and missing endpoints show a cause, not a retained title presented as current. Node-owned facts stay unchanged. |
| 4 — Freshness-only attention | `edgeAttention`, `attentionSummary`, and `findingsAttention`; `renderRelationshipAttention` | Use the pending-case table in plan.md, not a stale/no-pin shortcut. Unknown counts stay separate; retained counts are stale. Structural and Freshness tabs retain their own observations. No approval claim follows from a matching pin. |
| 5 — Three modes and width | `topLevelScopes`, `topLevelCards`, `modelMapLayout`, and `modelMap`; `showNeighborhood` and `setGraphWidth` | Root scopes precede filtering. Map positions use the full graph, cycle-safe levels, and fixed wrapped slots. Cards switch to neighborhood; map selection stays in map. Either rail restores both panes. Record the separate whole-model choice required by VIEW-D18. |
| 6 — Large neighborhoods | `neighborhoodLayout` | Thresholds remain greater than 6 eligible links per kind and greater than 8 displayed nodes per side. Unknown reviewable links stay individual. Pending-match may bundle but retains its pending status; mixed bundles are not called fresh. Expansion resets on selection or successful observation replacement. |
| 7 — Multi-select types | `listItems`, `neighborhoodMembership`, and application filter wiring | Overview modes use all list filters; neighborhood uses types only. Unknown endpoint types remain visible even with all types disabled. The selected neighborhood center and complete links pane remain visible. |

Task-local choices remain unchanged: mockups are not product assets, the read
layer is unchanged, and verification follows VIEW-D21. Tests and implementation
do not replace model-scale measurements or Systura relationship review.

## Systura recording

The seven choices are recorded in order below. New records start at revision 1.
VIEW-D24 replaces VIEW-D18 because the established choice changed materially;
Systura requires a new identity, not an in-place decision-choice revision.
VIEW-D18 is retired at lifecycle revision 2, with its old meaning preserved.
VIEW-D24 retains the model summary; VIEW-D27 selects the whole-model layout.

1. [VIEW-D23](../../../systura/decisions/systura-viewer/decisions/VIEW-D23-use-a-graph-first-layout-with-a-visible-definition.md)
2. [VIEW-D24](../../../systura/decisions/systura-viewer/decisions/VIEW-D24-keep-model-summary-filters-and-make-neighborhood-nodes-selectable.md)
3. [VIEW-D25](../../../systura/decisions/systura-viewer/decisions/VIEW-D25-annotate-relationship-titles-from-the-graph-observation.md)
4. [VIEW-D26](../../../systura/decisions/systura-viewer/decisions/VIEW-D26-derive-link-attention-from-separate-freshness-observations.md)
5. [VIEW-D27](../../../systura/decisions/systura-viewer/decisions/VIEW-D27-provide-three-graph-modes-with-fixed-model-map-coordinates.md)
6. [VIEW-D28](../../../systura/decisions/systura-viewer/decisions/VIEW-D28-bundle-and-wrap-large-neighborhoods-without-hiding-attention.md)
7. [VIEW-D29](../../../systura/decisions/systura-viewer/decisions/VIEW-D29-use-multi-select-proposition-type-filters.md)

Working-catalog validation and relationship-index check pass. Candidate Addresses
and Depends on edges remain unpinned and explicitly unassessed. Related to and
Replaces are unreviewable links, not approval. No incoming reviewable links target
VIEW-D18, so retirement creates no incoming pin mismatch. Its three outgoing
Addresses edges remain unassessed. New definitions and retirement are pending
until this pass is committed; committing does not reconcile those edges.

The maintenance retire preview refused the existing `.psi/skills/terminology.md`
symlink before writing. The CLI was not changed. The same bounded lifecycle move
was applied directly: retained history contains only revision 1; allocation is 2;
ordinary navigation and archived outgoing paths were repaired without changing
logical targets or pins. The relationship index was generated and published with
its reviewed preview/token. No unrelated symlink or skill file was changed.
