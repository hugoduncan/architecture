# CLI entity and link design example

This example applies [design.md](design.md) to the Python CLI source inspected on
2026-11-18. It is a selective candidate model, not a complete extraction or an
approved schema. Names are example references, not allocated IDs.

## Selected entities

Descriptions combine data, operations, and contracts. The roles below are not
mutually exclusive kinds or a selected vocabulary.

| Entity | Description and boundary | Reason for independent identity |
| --- | --- | --- |
| Systura CLI | Application for reading, checking, and changing repository models through commands and JSON results | Defines the application boundary |
| Catalog processing | Component that captures repository states and parses model definitions | Separates repository interpretation from consumers of validated catalogs |
| Graph discovery | Component that searches and projects validated catalogs without filesystem reads or writes | Has a distinct input contract and responsibility |
| Publication and recovery | Component that coordinates operations, publishes changes, and recovers interrupted writes | Establishes the write/recovery boundary |
| Catalog | Abstraction combining records, edges, diagnostics, and logical relationship-index projection | Shared contract between parsing and graph consumers |
| Record | Abstraction combining proposition metadata/content with comparison-key behavior | Supports pending-state comparison and graph-node construction |
| Parse catalog | Function that validates a captured catalog and returns a Catalog value or a structural error | Marks the validation boundary feeding consumers |
| Project graph | Function that accepts validated Catalog values and returns graph data | Provides an independently used graph operation |
| Review dispatch | Function that selects and invokes read/authoring operations | Identifies the caller of Project graph |
| Catalog module | Module containing catalog abstractions, parsing, and repository adapters | Identifies a source organization and dependency boundary |
| Graph module | Module containing discovery and graph projection operations | Identifies a source dependency separate from catalog parsing |

Catalog is described by `systura_catalog.Catalog`, including its `tsv` operation.
Record is described by `systura_catalog.Record`, including `key`. Neither is split
into a data-only entity and a behavior-only interface. The operations remain in
their descriptions unless a later modeling need justifies separate identity.

Function locators are `systura_catalog.parse_catalog`, `systura_graph.graph`, and
`systura_review.run`. Module locators are `systura_catalog` and `systura_graph`.
Source names locate definitions; they do not determine entity identity or require
one entity per declaration. Catalog processing and Catalog module are not equated:
the component is a responsibility boundary, not simply a file grouping.

## Candidate links

| Source → relation → target | Meaning and limit |
| --- | --- |
| Catalog processing → Part of → Systura CLI | Logical composition, not directory containment |
| Graph discovery → Part of → Systura CLI | Distinct responsibility within the application |
| Publication and recovery → Part of → Systura CLI | Write/recovery responsibility, not shared lifecycle inference |
| Catalog module → Declares → Catalog | Locates this abstraction's enclosing source declaration |
| Catalog module → Declares → Record | Locates this abstraction's enclosing source declaration |
| Graph module → Uses → Catalog module | Code dependency, not a complete call graph |
| Parse catalog → Returns → Catalog | Successful return conforms to the Catalog abstraction; no runtime value node |
| Project graph → Accepts → Catalog | Input contract, not a parameter entity |
| Review dispatch → Calls → Project graph | A supported command branch calls the function; not every execution does |

`Declares` applies to these source declarations; it is not a universal requirement
that abstractions have an enclosing declaration. `Accepts` and `Returns` concern
values described by an abstraction, not a claim that a value is the definition.
Relation names and endpoint rules remain proposals. No inverse or transitive links
are inferred. Code use does not acquire proposition `Depends on` semantics.

## Details deliberately kept inside descriptions

Catalog fields, Record fields, projection steps, parameter names, call sites,
locks, and runtime objects are not extracted as separate entities. Being visible
in source is insufficient. Functions are selected for independent relationships,
not listed merely because they exist.

This example illustrates classes with data and methods as cohesive abstractions.
It introduces no proposition links, realisation links, or assertion-status fields.

Sources: [catalog](../../../scripts/systura_catalog.py),
[graph](../../../scripts/systura_graph.py),
[review dispatch](../../../scripts/systura_review.py), and
[publication](../../../scripts/systura_publish.py).
