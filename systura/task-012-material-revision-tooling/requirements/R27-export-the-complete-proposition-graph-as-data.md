# R27 Export the Complete Proposition Graph as Data

Revision: 1

## Subject

Read-only, consumable graph output for viewers and other independent tooling.

## Required outcome or constraint

Export a coherent complete graph from a validated selected catalog, with every
proposition as a node, including isolated, retired and cross-entity records, and every
authored relationship as a directed typed edge including Refines. Nodes expose ID,
entity, type, title, material revision, lifecycle, and root-relative definition location.
Edges expose source/target IDs, relation kind, and target pin or explicit absence;
identify which kinds are reviewable so missing basis is not conflated with an unpinned
relation. Keep multiple relation kinds between the same endpoints distinct.

Identify repository, selected state, pending context, and complete scope. Select a
single state rather than mixing staged/worktree/HEAD records. Refuse invalid catalogs
or inputs changing during snapshot capture; never silently omit nodes/edges or return
empty success on failure. Export declared pins, not approval or automatically computed
freshness. No second authoritative store, mutation, graph filtering, viewer, layout,
subscription, or write-back is included in this task.

## Rationale/source

Task 012's CLI product reconciliation adds this bounded obligation from CLI-R15.
It makes the product outcome directly consumable rather than requiring caller-side
reconstruction. This is task-owned refinement, not a new protocol rule or implemented
capability. The parent remains an independently owned product requirement.

## Satisfaction criterion

- A consumer using documented output alone reconstructs nodes/edges and navigation
  locations, preserving isolated/retired nodes, all types/kinds, pins and Refines direction.
- Complete committed and working snapshots disclose their chosen state and pending
  metadata; staged content is not silently substituted for working content or HEAD.
- Malformed references, missing endpoints or concurrent capture changes fail explicitly;
  a genuinely empty valid model exports empty arrays with complete-scope metadata.
- Repeated export of the same captured inputs is deterministic. Bytes of definitions,
  indexes, assessment JSON and Git index remain unchanged; no approval annotations appear.

## Relationships

- Refines: [CLI-R15 — Export a Coherent Node and Edge Dataset](../../systura-cli/requirements/CLI-R15-export-a-coherent-node-and-edge-dataset.md)
