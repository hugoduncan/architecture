# VIEW-D24 Keep model summary filters and make neighborhood nodes selectable

Revision: 1

## Subject

Interaction with the neighborhood diagram.

## Alternatives

Keep a non-interactive SVG (VIEW-D18); make each endpoint node a keyboard-focusable link
that opens the endpoint, with the lists kept as the non-spatial route.

## Chosen alternative

Selectable, keyboard-focusable nodes with accessible names. The links pane stays a
complete non-spatial route. Keep the model summary of model, type, and lifecycle counts
as filter controls. Replace the non-interactive SVG and list-only navigation choice in
VIEW-D18. Nodes are native links; complete relationship lists remain a non-spatial
route. VIEW-D27 separately selects the whole-model layout. The old fixed three-column
SVG is not a constraint on these modes.

## Rationale

The user requested a clickable graph. In a graph-first layout the graph is a main
navigation route.

## Consequences

Materially replaces the established interaction choice in VIEW-D18. Retire that
predecessor with a lifecycle revision; preserve its model-summary choice here. Lists
remain complete and keyboard navigation is required.

## Evidence and review limits

Implemented in task 016. See the [acceptance evidence](../../../../munera/closed/016-systura-viewer-layout-redesign/implementation.md). Expected benefits are not approval or
satisfaction. Reviewable links below are unassessed and unpinned; structural validation
does not reconcile them.

## Relationships

- Addresses: [VIEW-R2 — Explore Propositions Without Losing Context](../requirements/VIEW-R2-explore-propositions-without-losing-context.md)
- Addresses: [VIEW-R9 — Adapt Representation to Semantic Context](../requirements/VIEW-R9-adapt-representation-to-semantic-context.md)
- Addresses: [VIEW-R11 — Support Accessible Exploration and Review](../requirements/VIEW-R11-support-accessible-exploration-and-review.md)
- Replaces: [VIEW-D18 — Provide a model summary and a neighborhood diagram as the overview](archived/VIEW-D18-provide-a-model-summary-and-a-neighborhood-diagram-as-the-overview.md)
