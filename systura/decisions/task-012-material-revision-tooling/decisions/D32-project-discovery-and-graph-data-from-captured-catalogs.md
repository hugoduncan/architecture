# D32 Project Discovery and Graph Data from Captured Catalogs

Revision: 1

## Subject

Bounded product-query extensions complementing D27's revision and authoring interface.

## Alternatives

- Require consumers to combine TSVs and parse definitions themselves.
- Add deterministic JSON projections over D25's validated catalog/link model.
- Introduce a graph service, persistent graph authority, or viewer-specific API.

## Chosen alternative

Add read-only discovery and complete graph export as projections of the shared validated
catalog/edge representation. This complements D27, not a replacement of its existing
command roles. Exact ID selection and literal case-insensitive title search return
metadata; selected content and inbound/outbound adjacency use the same captured catalog.
No semantic search or separate graph store is introduced.

Select HEAD by default; allow an explicit working-tree snapshot for discovery/export.
Do not add arbitrary historical graph snapshots, staged export, or filters in this task;
R20 already owns historical occurrence queries. Working output includes pending IDs
computed against both staged and committed context without mixing those bytes into
working graph content. Capture and recheck HEAD, index and relevant files; fail if
inputs change during capture rather than publish a mixed view. Reads remain non-writing.

Emit documented JSON with a format identifier/version, repository root, captured HEAD,
selected state, scope, pending IDs, node/edge arrays, and reviewable relation kinds.
Nodes and edges contain R26/R27 fields; root-relative locations use the stated repository
root. Sort nodes by ID and edges by source/relation/target for deterministic output.
Do not add computed freshness or approval to graph export: callers use the separate
report when needed. Define field names and command spellings in the plan before coding.

Reuse validation, including Refines endpoint/cycle checks. Incomplete review bases
remain explicit data; malformed structure fails the export. Valid empty models have
empty arrays, not an error. Invalid/missing input yields structured diagnostics and
exit 2; successful reads exit 0 without implying approval. Future format evolution
must be identifiable; no old SHA/event compatibility adapter is required.

## Rationale

CLI-R8 and CLI-R15 require independent consumers, including viewers, to obtain data
without parsing Markdown or importing Python internals. Shared captured projections
provide this boundary with a small, read-only surface rather than a new subsystem.

## Consequences

No renderer, graph filtering, pagination, live update, write-back, or database is added.
Full graph serialization may be costly; no performance target or improvement is claimed.
Independent JSON-consumer tests must verify content, coherence, empty/error distinction,
nonmutation and pending-state honesty. Requirement pins remain unassessed until R26/R27
are committed and explicitly reviewed. D25/D27 dependencies also remain unpinned
while their explanatory edits are pending; D31 uses its inspected committed basis.
Implementation planning/code has not started.

## Relationships

- Addresses: [R26 — Provide Targeted Catalog Discovery](../requirements/R26-provide-targeted-catalog-discovery.md)
- Addresses: [R27 — Export the Complete Proposition Graph as Data](../requirements/R27-export-the-complete-proposition-graph-as-data.md)
- Depends on: [D25 — Share One Numbered Catalog and Typed Link Model](D25-share-one-numbered-catalog-and-typed-link-model.md)
- Depends on: [D27 — Expose Freshness Queries and Explicit Authoring Commands](D27-expose-freshness-queries-and-explicit-authoring-commands.md)
- Depends on: [D31@1 — Express Requirement Refinement Explicitly](../../systura-decisions-protocol/decisions/D31-express-requirement-refinement-explicitly.md)
