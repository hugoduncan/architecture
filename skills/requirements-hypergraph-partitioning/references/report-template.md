# Report format

## 1. Scope and input

State the number of requirements, source methods, any splitting or exclusion, and exact assumptions.

## 2. Concept glossary and hypergraph

| Concept ID | Definition | Requirement IDs | Weight | Evidence / uncertainty |
|---|---|---|---:|---|

Include an incidence table or machine-readable equivalent if feasible. Note isolated requirements and broad edges.

## 3. Optimization formulation

Give partition count range, hard rules, group balance constraints, formulas, weights, and any dependency edges. Explicitly note that connectivity and total concept footprint differ only by a constant for a fixed concept set.

## 4. Candidate partitions and trade-offs

| Candidate | k | Max footprint | Connectivity cost | Dependency cost | Fragmentation / balance | Feasible? |
|---|---:|---:|---:|---:|---|---|

For each promising candidate, list group IDs, requirement IDs, and its distinct concept IDs. Show boundary-spanning concepts and their touched groups. State search method and any limits on claimed optimality.

## 5. Selected partition

Explain why its particular trade-off is preferable. Show explicit `requirement_id -> group_id` assignments, all groups' footprints, and high-cost cuts.

## 6. Optional hierarchy

Display a nested tree with requirements at leaves; for each internal split report raw footprints, shared concepts, cost of the split, and justified parent abstractions, if any.

## 7. Architectural hypotheses and stability

Identify candidate module or bounded-context boundaries, cross-group invariants, uncertainty, and sensitivity analyses. Keep assumptions distinct from the requirement evidence.

## 8. Machine-readable output

Supply JSON/CSV/EDN on request; at minimum provide `requirements`, `concepts`, `incidences`, `partition_assignments`, and `parameters` so the result is reproducible.
