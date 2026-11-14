# CLI-R15 Export a Coherent Node and Edge Dataset

Revision: 1

## Subject

The content and integrity of consumable proposition-graph data.

## Required outcome or constraint

Produce a documented machine-readable graph with one node per included proposition
and directed typed edges for authored relationships, including Refines. Nodes expose
ID, entity, type, title, material revision, lifecycle, and definition location. Edges
expose source/target IDs, kind, and optional target revision, distinguishing absent
review basis from a relation that takes no pin.

Identify repository, selected state, and scope. Complete exports include isolated
and retired nodes; filtered/incomplete output explicitly accounts for omitted nodes
or endpoints. Supply a coherent view or an explicit failure. Keep authored assertions
separate from any derived annotations and leave the repository unchanged.

## Rationale/source

Explicit node/edge fields, scope, and coherence refine reusable graph exposure without selecting serialization or transport.
The user requested a small lower-level set for the CLI goals. This is a product
obligation, not a task-012 allocation or a claim of current tool support.

## Satisfaction criterion

- A consumer constructs and labels a graph from output alone, preserving isolated
  nodes, archived status, multiple edge kinds between endpoints, pins, and refinement
  direction without reading Markdown or importing CLI internals.
- Pending/filtered scope and omitted endpoints are distinguishable from a complete
  committed graph; inconsistent/unavailable input cannot become successful empty output.
- Export does not modify files or infer edges, approval, completeness of meaning,
  or requirement satisfaction. No viewer, layout, or write-back capability is required.

These are proposed checks, not recorded implementation evidence or complete coverage
of the parent goal.

## Relationships

- Refines: [CLI-R7 — Expose the Proposition Graph as Reusable Data](CLI-R7-expose-the-proposition-graph-as-reusable-data.md)
