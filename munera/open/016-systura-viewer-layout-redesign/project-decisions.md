# Project decisions for Systura handoff

These choices govern the viewer beyond this task. Each has the Systura decision
fields, for later recording under `systura-viewer`. Local numbers are not Systura
IDs. Allocate IDs only at handoff, after index discovery. Candidate links need
review; record no reviewed pins. Record presence does not imply approval or
satisfaction.

Status: **proposed.** No decision is final. Decision 1 has a preferred
direction (B2). The user selects from the [mockups](mockups/index.html).

## 1. Page layout of the viewer

- **Subject:** Spatial arrangement of the viewer regions.
- **Alternatives:** A — workbench (list, definition, links in three panes;
  findings drawer); B — graph-first (large neighborhood above detail tabs;
  findings side panel); C — document with link margins (incoming left, outgoing
  right of the definition; Explore and Findings views); D — table with split
  detail; keep the current DOM-order layout.
- **Chosen alternative:** Not final. Preferred direction after round 1: B2,
  graph-first with a visible definition area. List on the left; graph above the
  definition in the center; links on the right; findings in a bottom drawer.
- **Rationale:** To be recorded at selection. The current layout wastes width and
  makes a page of approximately 251,000 px (see [design](design.md)).
- **Consequences:** To be recorded at selection.
- **Candidate links:** Addresses VIEW-R2, VIEW-R9, VIEW-R11. Depends on VIEW-D4.

## 2. Selectable neighborhood diagram nodes

- **Subject:** Interaction with the neighborhood diagram.
- **Alternatives:** Keep a non-interactive SVG (VIEW-D18); make each endpoint node
  a keyboard-focusable link that opens the endpoint, with the lists kept as the
  non-spatial route.
- **Chosen alternative:** Not chosen. The user requested selectable nodes.
- **Rationale:** To be recorded at selection.
- **Consequences:** If chosen, this replaces the "non-interactive" and "navigation
  stays in the lists" parts of VIEW-D18. Record a revision of VIEW-D18 or a new
  decision that replaces it. Do not rewrite VIEW-D18 silently.
- **Candidate links:** Addresses VIEW-R2, VIEW-R11. Relates to VIEW-D18.

## 3. Endpoint titles in relationship rows

- **Subject:** Source of the endpoint title in a relationship row.
- **Alternatives:** Show the ID only; annotate the row with the title from the
  graph observation, with an explicit state when the graph read is stale, failed,
  or lacks the endpoint; request a new CLI field in the node read.
- **Chosen alternative:** Not chosen. The design prefers the graph-observation
  annotation, because it needs no CLI change and follows the list-membership
  annotation pattern.
- **Rationale:** To be recorded at selection. Each displayed value must come from
  one observation (VIEW-R4, VIEW-D13).
- **Consequences:** To be recorded at selection.
- **Candidate links:** Addresses VIEW-R3, VIEW-R4. Depends on VIEW-D13.

## 4. Mark links that need attention from the freshness stream

- **Subject:** Source and presentation of "needs attention" for links.
- **Alternatives:** No marking; merge structural and freshness findings into one
  row for each link; derive attention from the freshness stream only and keep
  structural findings in their own tab.
- **Chosen alternative:** Not chosen. The design prefers the freshness-only
  derivation: stale or no reviewed pin, shown with the freshness observation, in
  list rows, graph edges, link rows, and the drawer.
- **Rationale:** A merged row conflicts with VIEW-D17 (two streams, own
  observations, no combined verdict). The freshness stream has the per-link status.
- **Consequences:** The drawer shows two counts that can describe the same links
  (today: 95 and 95). Attention marks need a stale or failed state.
- **Candidate links:** Addresses VIEW-R5, VIEW-R10. Depends on VIEW-D17.

## 5. Graph area modes, including a model map

- **Subject:** Overview representations in the graph area.
- **Alternatives:** Neighborhood only (VIEW-D18); add top-level propositions; add
  a whole-model map with a deterministic cluster layout; add both.
- **Chosen alternative:** Not chosen.
- **Rationale:** To be recorded at selection. VIEW-D18 states that a whole-model
  layout needs a separate decision. This is that decision.
- **Consequences:** If a map is chosen, it uses only the graph read and a fixed
  layout rule (entity clusters; refinement level, then decisions, then qualities).
  No layout engine (VIEW-D4).
- **Candidate links:** Addresses VIEW-R2, VIEW-R9. Depends on VIEW-D4. Relates to VIEW-D18.

## 6. Large-neighborhood presentation

- **Subject:** Graph presentation when one side has many links.
- **Alternatives:** Attention-first order; compact two-column wrap; bundle by kind
  with expansion; follow list type toggles; fixed node size with scroll.
- **Chosen alternative:** Not chosen. The mockup shows attention-first order with
  compact wrap above 8 nodes.
- **Rationale:** To be recorded at selection. VIEW-R1 has 18 incoming links.
- **Consequences:** To be recorded at selection.
- **Candidate links:** Addresses VIEW-R2, VIEW-R10.

## 7. Type toggles in the proposition list

- **Subject:** Control for the type facet.
- **Alternatives:** Keep the single-select type facet; add list toggles for
  requirements, decisions, and qualities (multi-select); toggles that also filter
  the graph.
- **Chosen alternative:** Not chosen. The user requested list toggles.
- **Rationale:** To be recorded at selection.
- **Consequences:** Toggles change the type facet from single-select to
  multi-select. Hidden counts must stay visible (VIEW-R2).
- **Candidate links:** Addresses VIEW-R2. Relates to VIEW-D16.

## Completion handoff

At task completion, review each chosen decision against the implementation. Add a
Systura decision under `systura-viewer`, or identify an existing decision that
records it. Follow Systura revision, recording, and relationship rules. Record the
resulting IDs and paths here.
