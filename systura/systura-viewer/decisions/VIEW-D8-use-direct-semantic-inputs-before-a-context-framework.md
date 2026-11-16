# VIEW-D8 Use Direct Semantic Inputs Before a Context Framework

Revision: 1

## Subject

Presentation composition in the Systura viewer.

## Alternatives

- Pass direct semantic intent inputs to representations.
- Introduce a general inherited context framework.
- Require callers to select cosmetic variants for each entity.

## Chosen alternative

Share proposition IDs across representations and pass explicit semantic intent
inputs to representation selection. Keep visual emphasis separate from representation.
Use direct inputs while they meet actual workflow needs; do not introduce a general
context framework before those needs justify it.

Layout must not change logical identity, relationship meaning, or action eligibility.
This choice does not restrict the product to the initial list-item and detail intents.

## Rationale

Direct inputs support the current representations without speculative machinery.
They make intent and identity explicit without requiring callers to manage cosmetic
variant combinations. VIEW-R9 permits simple direct inputs where a context mechanism
adds no value; this choice selects that implementation approach, not a replacement
of its context and fallback obligations.

## Consequences

Simpler composition is an expected benefit, not a measured result. More contexts may
justify a later mechanism. Required defaults, overrides, precedence, and safe fallback
behavior still need explicit treatment when those contexts are implemented.

The current list/detail inputs retain proposition IDs and node-owned relationship
meaning. These limited representations do not establish complete overview, review,
or accessibility support. Layout and emphasis remain presentation concerns, not
sources of model authority or permission to perform an action.

The Addresses links identify intended contributions and remain unassessed and
unpinned. Presentation tests do not establish full requirement satisfaction.

## Relationships

- Addresses: [VIEW-R2 — Explore Propositions Without Losing Context](../requirements/VIEW-R2-explore-propositions-without-losing-context.md)
- Addresses: [VIEW-R9 — Adapt Representation to Semantic Context](../requirements/VIEW-R9-adapt-representation-to-semantic-context.md)
- Addresses: [VIEW-R11 — Support Accessible Exploration and Review](../requirements/VIEW-R11-support-accessible-exploration-and-review.md)
