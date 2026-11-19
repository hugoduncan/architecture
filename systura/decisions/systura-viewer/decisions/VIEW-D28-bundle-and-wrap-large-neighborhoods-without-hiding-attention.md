# VIEW-D28 Bundle and wrap large neighborhoods without hiding attention

Revision: 1

## Subject

Graph presentation when one side has many links.

## Alternatives

Attention-first order; compact two-column wrap; bundle by kind with expansion; follow
list type toggles; fixed node size with scroll.

## Chosen alternative

Attention first (stale and no-pin links always individual); bundle other links of one
kind above 6 into an expandable "+N kind" node; above 8 nodes on a side, compact two-
column ID-only nodes.

Unknown reviewable links remain individual. Pending-match links may bundle, but
constituent pending and other status counts remain explicit; no mixed bundle is called
fresh. Apply type filtering, attention order, bundling above 6 eligible links per kind,
then compact wrapping above 8 displayed nodes per side. Expansion resets on selection or
successful graph/node observation replacement.

## Rationale

VIEW-R1 has 18 incoming links. The order keeps links that need attention visible;
bundles and compact nodes keep the graph readable.

## Consequences

The links pane always lists all links. Thresholds remain 6 and 8 for this
implementation.

## Evidence and review limits

Implemented in task 016. See the [acceptance evidence](../../../../munera/closed/016-systura-viewer-layout-redesign/implementation.md). Expected benefits are not approval or
satisfaction. Reviewable links below are unassessed and unpinned; structural validation
does not reconcile them.

## Relationships

- Addresses: [VIEW-R2 — Explore Propositions Without Losing Context](../requirements/VIEW-R2-explore-propositions-without-losing-context.md)
- Addresses: [VIEW-R10 — Prioritize Findings Without Hiding Their Meaning](../requirements/VIEW-R10-prioritize-findings-without-hiding-their-meaning.md)
