# VIEW-D27 Provide three graph modes with fixed model-map coordinates

Revision: 1

## Subject

Overview representations in the graph area.

## Alternatives

Neighborhood only; add top-level propositions; add a whole-model map with a
deterministic cluster layout; add both.

## Chosen alternative

All three modes behind one mode switch. Top level: one card for each active requirement
that refines nothing, grouped by model. Model map: model clusters; rows by refinement
level, then decisions, then qualities; ID order; all links faint and the selection's
links in status styles. A Widen graph control collapses the list and links panes to
rails.

Compute root scopes before filtering, counting unique transitive refining requirements
and unique incoming addresses/depends-on sources. Overview membership uses all list
filters, including attention. Coordinates use the full graph, independent of filters,
selection, freshness, and width. Collapse cycles only for level calculation; use
maximum-parent levels, model size/name order, and fixed wrapped slots. Keep original
nodes and edges; draw only edges with visible endpoints. Cards switch to neighborhood;
map selection stays in map. Either restore rail restores both side panes.

## Rationale

The user asked for both overview views in this task. The graph read already supplies all
nodes and edges. A fixed layout rule needs no layout engine (VIEW-D4) and gives the same
positions for the same model.

## Consequences

This is the separate whole-model layout decision that VIEW-D18 requires. The map is
small in the center column at 1440 px; Widen graph is needed there. No zoom, pan, or
dragging; no performance guarantee for large models. The top-level view and the map
apply all list filters; the neighborhood applies only the type toggles.

## Evidence and review limits

Implemented in task 016. See the [acceptance evidence](../../../../munera/closed/016-systura-viewer-layout-redesign/implementation.md). Expected benefits are not approval or
satisfaction. Reviewable links below are unassessed and unpinned; structural validation
does not reconcile them.

## Relationships

- Addresses: [VIEW-R2 — Explore Propositions Without Losing Context](../requirements/VIEW-R2-explore-propositions-without-losing-context.md)
- Addresses: [VIEW-R9 — Adapt Representation to Semantic Context](../requirements/VIEW-R9-adapt-representation-to-semantic-context.md)
- Addresses: [VIEW-R11 — Support Accessible Exploration and Review](../requirements/VIEW-R11-support-accessible-exploration-and-review.md)
- Depends on: [VIEW-D4 — Use a Dependency-light Python and Browser Stack](VIEW-D4-use-a-dependency-light-python-and-browser-stack.md)
