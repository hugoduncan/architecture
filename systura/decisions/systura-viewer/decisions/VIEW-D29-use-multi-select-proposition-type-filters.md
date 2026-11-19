# VIEW-D29 Use multi-select proposition type filters

Revision: 1

## Subject

Control for the type facet.

## Alternatives

Keep the single-select type facet; list-only toggles; toggles that filter the list and
the graph.

## Chosen alternative

Requirements, decisions, and qualities toggles in the list header. They replace the
single-select type facet and filter the list, the neighborhood graph, the top-level
view, and the model map.

Neighborhood uses only type filters; overview modes use all list filters. Unknown
endpoint types remain visible with a cause, even when all types are disabled. The
neighborhood center and complete relationship lists remain visible. Graph type
annotations require current successful graph data; retained stale types do not hide
rows.

## Rationale

The user requested list toggles that also apply to the graph.

## Consequences

The type facet becomes multi-select. Hidden counts stay visible (VIEW-R2). The selected
proposition stays at the graph center when its type is hidden.

## Evidence and review limits

Implemented in task 016. See the [acceptance evidence](../../../../munera/closed/016-systura-viewer-layout-redesign/implementation.md). Expected benefits are not approval or
satisfaction. Reviewable links below are unassessed and unpinned; structural validation
does not reconcile them.

## Relationships

- Addresses: [VIEW-R2 — Explore Propositions Without Losing Context](../requirements/VIEW-R2-explore-propositions-without-losing-context.md)
- Related to: [VIEW-D16 — Resolve representation by override, region default, then fallback](VIEW-D16-resolve-representation-by-override-region-default-then-fallback.md)
