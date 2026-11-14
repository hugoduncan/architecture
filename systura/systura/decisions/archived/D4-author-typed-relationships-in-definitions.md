# D4 Author Typed Relationships in Definitions

Revision: 1

## Subject

The authoritative representation of relationships between Systura propositions.

## Alternatives

- Free-form mentions and untyped links only.
- Typed assertions in source definitions.
- A separately authored central edge list or duplicated forward/backlink lists.

## Chosen alternative

Use a dedicated Relationships section with one typed Markdown link per assertion.
Start with Addresses, Affects, Depends on, Replaces, and Related to. Treat the
containing definition as source. Record each assertion once; do not infer edges.
The complete authoring grammar and relation meanings are recorded in the
[self-description's relationship specification](../../../relationships.md).

Addresses expresses intended contribution to a requirement and identifies the
relationship subject to reconsideration when that requirement changes. It does not
assert validity dependence or satisfaction. The grammar is unchanged; no additional
Depends on assertion is required.

## Rationale

Typed links explain why an endpoint is relevant while keeping context with the
source proposition. A small exact grammar supports validation without a general
Markdown parser or new runtime dependencies. Types distinguish intended support
from evidence of satisfaction and distinguish replacement from ordinary relevance.

## Consequences

Authors must follow the documented syntax and update paths/titles when targets
move or change title. Explanatory prose remains outside the Relationships section.
The vocabulary is deliberately limited; additional types need a protocol change.
Incoming-link maintenance also applies to archived definitions; Git preserves
earlier text. Stable IDs do not remove path/title coupling. No rename/retirement
maintenance-cost measurement has been performed. Discoverability benefits are
expected, not a measured improvement.

## Baseline review status

Initial numbered baseline, not historical renumbering. Links are unassessed without
pins pending committed targets. See [review findings](../../../baseline-adoption/INDEX.md).
No approval or current support is inferred, including for archived assertions.

## Relationships

- Addresses: [R3 — Discover Incoming and Outgoing Relationships](../../requirements/R3-discover-incoming-and-outgoing-relationships.md)
- Addresses: [R4 — Preserve Relationship Integrity](../../requirements/R4-preserve-relationship-integrity.md)
- Affects: [Q2 — Maintenance Cost](../../qualities/Q2-maintenance-cost.md)
