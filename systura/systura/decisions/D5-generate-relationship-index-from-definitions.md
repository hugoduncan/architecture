# D5 Generate Relationship Index from Definitions

Revision: 1

## Subject

Low-context discovery and validation of explicit proposition relationships.

## Alternatives

- Read all definitions for each discovery query.
- Maintain a relationship index and backlinks manually.
- Generate a TSV edge index from definitions.
- Introduce a graph database and query service.

## Chosen alternative

Generate a headerless, sorted source-id/relation/target-id TSV index from active
and archived definitions. Resolve endpoint metadata and status through existing
proposition indexes. Provide build/check commands in a Python 3 standard-library
script; check never writes, and build validates before replacing the output.

## Rationale

The derived index supports incoming and outgoing lookup with ordinary CLI tools
without creating a second authored source of truth. IDs avoid duplicated metadata.
Python supplies filesystem, parsing, CLI, and test support without adding packages.
No database, server, inference engine, or viewer is required for this scope.

## Consequences

Regeneration is required after source edits; check detects drift but is not yet
installed as an automatic hook. Generation reads definitions, while discovery can
read only the edge index. Historical edges remain available; consumers must look
up endpoint status before treating an assertion as current support. Python 3.10+
is required for these commands. Context savings remain unmeasured.

D24 replaces D4 with target revision pins. This implemented decision retains its
D4 dependency pending parser compatibility review. The three-column logical-edge
index does not contain pins and cannot alone determine freshness; use authoritative
definitions in the selected design. No index schema migration is selected here.

## Baseline review status

Initial numbered baseline, not historical renumbering. Links are unassessed without
pins pending committed targets. See [review findings](../../baseline-adoption/INDEX.md).
No approval or current support is inferred, including for archived assertions.

## Relationships

- Addresses: [R3 — Discover Incoming and Outgoing Relationships](../requirements/R3-discover-incoming-and-outgoing-relationships.md)
- Addresses: [R4 — Preserve Relationship Integrity](../requirements/R4-preserve-relationship-integrity.md)
- Depends on: [D4 — Author Typed Relationships in Definitions](archived/D4-author-typed-relationships-in-definitions.md)
- Affects: [Q1 — LLM Context Usage](../qualities/Q1-llm-context-usage.md)
- Affects: [Q2 — Maintenance Cost](../qualities/Q2-maintenance-cost.md)
