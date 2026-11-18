# Project decisions for Systura handoff

These choices govern the viewer beyond this task. Each has the Systura decision
fields, for later recording under `systura-viewer`. Local numbers are not Systura
IDs. Allocate IDs only at handoff, after index discovery. Candidate links need
review; record no reviewed pins. Record presence does not imply approval or
satisfaction.

Status: **proposed.** Decisions 1–3 have no chosen alternative yet. The user
selects them from the [mockups](mockups/index.html).

## 1. Page layout of the viewer

- **Subject:** Spatial arrangement of the viewer regions.
- **Alternatives:** A — workbench (list, definition, links in three panes;
  findings drawer); B — graph-first (large neighborhood above detail tabs;
  findings side panel); C — document with link margins (incoming left, outgoing
  right of the definition; Explore and Findings views); D — table with split
  detail; keep the current DOM-order layout.
- **Chosen alternative:** Not chosen.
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

## Completion handoff

At task completion, review each chosen decision against the implementation. Add a
Systura decision under `systura-viewer`, or identify an existing decision that
records it. Follow Systura revision, recording, and relationship rules. Record the
resulting IDs and paths here.
