# VIEW-D18 Provide a model summary and a neighborhood diagram as the overview

Revision: 2

## Subject

Graph overview representation.
## Alternatives

Model summary plus a deterministic neighborhood diagram;
whole-model spatial layout; no overview.
## Chosen alternative

A model summary of entity, type, and lifecycle counts that
apply filters, plus a non-interactive SVG of the selected proposition's direct
relationships in a fixed three-column layout. Navigation stays in the lists.
## Rationale

Supplies overview intent without a layout engine (VIEW-D4) and
keeps a non-spatial route (VIEW-R11).
## Consequences

VIEW-R2 overview coverage stays partial. A whole-model layout
needs a separate decision.

## Evidence and review limits

Implemented in task 015. See the [acceptance evidence](../../../../../munera/closed/015-systura-viewer-read-only-inspection/evidence-acceptance.md).
Expected benefits are not measured outcomes. Reviewable links remain unassessed
and unpinned; implementation and tests do not establish approval or satisfaction.

## Relationships

- Addresses: [VIEW-R2 — Explore Propositions Without Losing Context](../../requirements/VIEW-R2-explore-propositions-without-losing-context.md)
- Addresses: [VIEW-R9 — Adapt Representation to Semantic Context](../../requirements/VIEW-R9-adapt-representation-to-semantic-context.md)
- Addresses: [VIEW-R11 — Support Accessible Exploration and Review](../../requirements/VIEW-R11-support-accessible-exploration-and-review.md)
