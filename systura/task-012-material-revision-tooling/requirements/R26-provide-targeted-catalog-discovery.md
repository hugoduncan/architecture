# R26 Provide Targeted Catalog Discovery

Revision: 1

## Subject

Read-only selection of propositions, definitions, and explicit incoming/outgoing edges.

## Required outcome or constraint

Provide exact-ID lookup and case-insensitive literal title-substring search over the
validated selected catalog. Return ID, entity, type, title, revision, lifecycle, and
root-relative definition location. Retrieve selected content and declared incoming/
outgoing edges with relation kind and target pin when applicable. Include isolated
and retired records; preserve edge direction and distinct kinds. No semantic search,
inferred edges, or caller-side Markdown parsing is required.

Identify repository/state and pending context in structured output. A search miss is
an empty successful result; unknown exact IDs and unavailable/invalid catalogs are
errors. Querying never edits records, indexes, pins, or historical evidence.

## Rationale/source

Task 012's CLI product reconciliation adds this bounded obligation from CLI-R8.
It makes the product outcome directly consumable rather than requiring caller-side
reconstruction. This is task-owned refinement, not a new protocol rule or implemented
capability. The parent remains an independently owned product requirement.

## Satisfaction criterion

- Exact ID retrieves active, retired, and isolated records; literal case-insensitive
  title search returns all matching records without interpreting regex syntax.
- A caller retrieves definition content and both adjacency directions with distinct
  kinds, pins, unassessed links, and Refines orientation intact.
- Read-only fixtures distinguish search misses, invalid catalog, unknown ID and pending
  state; validate output from a subprocess without internal Python imports.

## Relationships

- Refines: [CLI-R8 — Retrieve Selected Propositions and Their Neighbors](../../systura-cli/requirements/CLI-R8-retrieve-selected-propositions-and-their-neighbors.md)
