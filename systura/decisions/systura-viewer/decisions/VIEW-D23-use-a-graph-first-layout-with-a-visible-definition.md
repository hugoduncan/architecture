# VIEW-D23 Use a graph-first layout with a visible definition

Revision: 1

## Subject

Spatial arrangement of the viewer regions.

## Alternatives

A — workbench (list, definition, links in three panes; findings drawer); B — graph-first
(graph above detail tabs; findings side panel); B2 — graph-first with a visible
definition; C — document with link margins; D — table with split detail; keep the
current DOM-order layout.

## Chosen alternative

B2. Full-width global bar and filter bar; list on the left; neighborhood graph above the
definition in the center; links on the right; findings in a bottom drawer. Panes scroll
independently.

## Rationale

The current layout leaves 320 px unused at 1440 px and makes a page of approximately
251,000 px. The user preferred graph-first navigation but required the definition to
stay visible.

## Consequences

Needs about 1280 px for three panes; narrow widths stack the panes in one column. The
page itself does not scroll at desktop sizes.

## Evidence and review limits

Implemented in task 016. See the [acceptance evidence](../../../../munera/closed/016-systura-viewer-layout-redesign/implementation.md). Expected benefits are not approval or
satisfaction. Reviewable links below are unassessed and unpinned; structural validation
does not reconcile them.

## Relationships

- Addresses: [VIEW-R2 — Explore Propositions Without Losing Context](../requirements/VIEW-R2-explore-propositions-without-losing-context.md)
- Addresses: [VIEW-R9 — Adapt Representation to Semantic Context](../requirements/VIEW-R9-adapt-representation-to-semantic-context.md)
- Addresses: [VIEW-R11 — Support Accessible Exploration and Review](../requirements/VIEW-R11-support-accessible-exploration-and-review.md)
- Depends on: [VIEW-D4 — Use a Dependency-light Python and Browser Stack](VIEW-D4-use-a-dependency-light-python-and-browser-stack.md)
