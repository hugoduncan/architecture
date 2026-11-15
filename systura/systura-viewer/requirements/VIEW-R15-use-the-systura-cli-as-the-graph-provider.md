# VIEW-R15 Use the Systura CLI as the Graph Provider

Revision: 1

## Subject

The source of graph data in the Systura viewer's operating context.

## Required outcome or constraint

The Systura CLI provides the proposition graph consumed by the viewer. Obtain nodes,
directed typed edges, and graph provenance through the CLI's public machine-readable
graph output. The viewer presents and navigates that data; it must not independently
reconstruct the authoritative graph by parsing Systura Markdown or indexes, or by
importing private CLI implementation modules.

This context requirement assigns graph provision to the CLI and graph presentation
to the viewer. It does not select a local connection or transport mechanism. Graph
output alone does not supply definition content, history, or freshness judgments;
obtain any additional review evidence separately and preserve the revision-agreement and provenance rules
in VIEW-R4.

## Rationale/source

The user requested an explicit context requirement that the Systura CLI provides
the graph. This refines VIEW-R1 by defining the viewer's external graph provider.
CLI-R15 states the provider's graph-data obligation; this requirement does not
claim that either product's requirements are satisfied.

## Satisfaction criterion

- The viewer constructs its model graph from public CLI graph output without reading
  definition files or indexes to reconstruct nodes and edges, and without importing
  private CLI modules.
- The displayed graph preserves supplied proposition identities, edge directions,
  relationship kinds, and provenance. Display filtering does not alter source data.
- Missing graph output is reported as unavailable data, not a successful empty model
  or a graph silently reconstructed from repository files.
- Graph data alone is not presented as freshness evidence or approval.

These are proposed acceptance checks, not implementation or evaluation evidence.

## Relationships

- Refines: [VIEW-R1 — Explore and Review Systura Models](VIEW-R1-explore-and-review-systura-models.md)
- Related to: [CLI-R15 — Export a Coherent Node and Edge Dataset](../../systura-cli/requirements/CLI-R15-export-a-coherent-node-and-edge-dataset.md)
