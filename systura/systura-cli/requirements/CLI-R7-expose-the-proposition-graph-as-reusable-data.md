# CLI-R7 Expose the Proposition Graph as Reusable Data

Revision: 1

## Subject

CLI access to a machine-readable proposition graph for independent consumers such
as viewers, analysis tools, and repository integrations.

## Required outcome or constraint

Expose the proposition graph through a documented data contract so another tool can
consume it without parsing Markdown, scraping display output, importing CLI internals,
or independently reconstructing relationships from repository files.

Represent propositions as identifiable nodes and authored relationships as directed,
typed edges. Include node identity, entity, proposition type, title, material revision,
lifecycle, and definition location; include each edge's source, target, relation kind,
and target revision pin when present. Preserve the distinction between a missing
review basis and an unreviewable relationship. Include isolated propositions and
retired records in a complete graph, not only nodes participating in edges.

Identify the repository, selected state, and scope represented by the data. Distinguish
committed from pending state and disclose any filtering, omitted endpoints, or incomplete
results. A consumer must not mistake a partial graph or failed retrieval for a complete
empty model. Export a coherent view or report that one could not be obtained.

The graph is derived from authoritative definitions, not a separately authored source
of truth. Producing it must not modify records, reconcile pins, infer undeclared edges,
or imply approval, satisfaction, or semantic completeness. Any computed annotations
must be distinguishable from authored assertions and retain their evidence limits.

This requirement does not select a serialization format, command spelling, transport,
viewer technology, or layout algorithm. It does not require a viewer implementation,
write-back interface, live subscription, or new authoritative graph store.

## Rationale/source

The user requested exposing the proposition graph as data for other tooling, with a
viewer as an example. A reusable graph boundary lets independent consumers navigate
and present the model without duplicating Systura's parsing and interpretation rules.
It extends targeted information access and predictable automation beyond individual
record or status queries.

## Satisfaction criterion

- Given a fixture containing multiple entities and proposition types, active/retired
  and isolated records, and each authored relation kind, an independent consumer can
  enumerate and label nodes and construct directed typed edges from the documented
  output alone, without reading source definitions or importing implementation code.
- Preserve distinct relation kinds between the same endpoints, target pins, missing
  review bases, and lifecycle/revision metadata without conflation or inferred edges.
- A consumer can determine which repository/state and scope it received; pending or
  filtered output cannot be mistaken for a complete committed graph. Missing endpoints
  are explicitly explained or cause failure rather than being silently dropped.
- Invalid input, unavailable data, or concurrent changes preventing coherent export
  produce explicit diagnostics rather than a successful empty or mixed-state graph.
- Export leaves repository files unchanged. A presentation can navigate to the
  referenced definitions, and no exported status implies approval or satisfaction.

These are acceptance scenarios, not implemented export capability or viewer evidence.

## Relationships

- Related to: [CLI-R1 — Operate Systura Models Reliably from the Command Line](CLI-R1-operate-systura-models-reliably-from-the-command-line.md)
- Related to: [CLI-R2 — Make Relevant Model Information Accessible](CLI-R2-make-relevant-model-information-accessible.md)
- Related to: [CLI-R6 — Provide Predictable Interfaces for People and Automation](CLI-R6-provide-predictable-interfaces-for-people-and-automation.md)
