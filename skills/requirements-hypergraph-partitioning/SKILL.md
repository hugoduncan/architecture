---
name: requirements-hypergraph-partitioning
description: Partition software or systems requirements into conceptually cohesive groups using a requirement-to-domain-concept hypergraph, with measurable conceptual complexity, cross-group duplication, dependency costs, and optional recursive hierarchy. Use when asked to organize, cluster, modularize, or derive candidate architectural boundaries from requirements, particularly when minimizing the number of domain concepts per group.
---

# Requirements Hypergraph Partitioning

Read [shared terminology](../terminology.md) for ISO-aligned vocabulary and
[method mappings](terminology.md) for terms specific to this skill.

## Purpose

Turn heterogeneous requirements into an auditable, optionally hierarchical partition. Minimize each group's conceptual burden while controlling duplication of concepts, external dependencies, and fragmentation. Treat the result as a **requirements organization and architectural hypothesis**, not an established architecture or solution design.

Read [references/method.md](references/method.md) for precise definitions, algorithm options, scoring, and edge cases before calculating any partition. Read [references/report-template.md](references/report-template.md) when producing the final report.

## Inputs

Accept natural-language requirements, structured requirements, or an existing requirement-to-concept incidence matrix. Sources can include goals, events, use cases, quality scenarios, user stories, rules, and constraints; these are not automatically requirements. Record proposed requirements derived from them. Retain IDs, wording, source, conditions, imposed constraints, approval status, and derivation/allocation links separately from group mappings. Split compound requirements only when justified, maintaining parent IDs. If inputs lack IDs, generate stable IDs and disclose the assignment.

If the user has already supplied a concept glossary or FCA formal context, **reuse it** instead of re-extracting concepts unless inconsistencies require correction. Do not silently change established terminology.

## Procedure

1. **Extract and normalize concepts.** Identify domain entities, values, events, state changes, processes, invariants, domain relationships, and relevant quality concerns. Include concepts whose semantics matter to satisfying a requirement, not every incidental word. Merge synonyms; separate homonyms. Record uncertainty and provenance. Do not infer implementation components from requirements.
2. **Build a hypergraph.** One vertex per requirement; one hyperedge per concept joining all requirements that require the concept. Preserve an incidence-list representation and concept glossary. Identify broad or singleton hyperedges, isolated requirements, and potential ambiguities. Add explicitly typed dependency hyperedges only when justified and avoid double-counting them in the objective.
3. **Select a comparison setup and partition constraints.** Start with equal concept weights. State candidate group counts, minimum/maximum group sizes (if appropriate), hard co-location or separation rules, and dependency penalties. Never present a fixed choice of weights or group count as a fact about the domain.
4. **Generate alternatives.** Compare multiple values of `k` and at least two sensible candidate partitions when feasible. Use actual partitioning software, integer optimization, or exhaustive enumeration if available; otherwise construct clearly labelled heuristics and compute their metrics. Never claim optimality for an unverified heuristic.
5. **Evaluate objectives.** Calculate every group's weighted concept footprint, maximum footprint, weighted hyperedge connectivity cost, and cross-boundary behavioural dependency costs. Apply constraints and assess fragmentation, group sizes, and cohesion. Show a metric table, noting trade-offs or Pareto-nondominated candidates rather than hiding them behind a single arbitrary score.
6. **Build a hierarchy when useful.** Recursively partition groups only when the split improves comprehensibility enough to justify duplication and boundaries. Each parent must be the disjoint union of its children; each requirement occurs in exactly one leaf. Distinguish shared concepts from genuine parent-level *abstractions*. Do not remove a concept from a child's burden merely because it appears at the parent.
7. **Interpret carefully.** Identify boundary-spanning concepts, domain invariants, causal dependencies, candidate encapsulations, architectural tensions, and candidate bounded contexts or modules. These are hypotheses to evaluate against behaviour, consistency, and change scenarios, not established component boundaries.
8. **Test stability.** If feasible, vary concept assignments, weights, group count, and plausible requirement changes. Record which boundaries remain stable; do not claim robustness to all unforeseen changes.
9. **Report reproducibly.** Provide normalized concepts, requirement mapping, hyperedges, choices of weights and constraints, candidate partitions, computed metrics, a selected alternative with rationale, an optional hierarchy, a traceability map, and explicit uncertainties. Provide machine-readable incidence lists / assignments (CSV, JSON, or EDN) if requested or tools permit.

## Rules and checks

- A **hypergraph** is not a pairwise similarity graph; do not silently substitute semantic similarity clustering.
- Requirements must be assigned exactly once in each proposed flat partition; preserve all input IDs.
- Equal-weight connectivity cost is `sum_c (lambda_c - 1)` for nonempty concept edges, where `lambda_c` counts touched groups. Minimize this **subject to constraints**, not in isolation (an all-in-one group gives zero cut cost).
- Minimizing maximum group footprint alone favours excessive fragmentation; couple it with explicit group-count, size, or fragmentation controls.
- Concept incidence is not proof of causal or architectural dependence. Model behavioural dependencies separately and label assumptions.
- Distinguish observed facts, computed results, and suggested architectural interpretations.
- If too many requirements or tools are unavailable, provide a scoped, reproducible heuristic analysis and state its limits; never fabricate computations.
- For small cases verify metric arithmetic by enumerating the incident concept sets of each group.

## Deliverable

Follow [references/report-template.md](references/report-template.md). Prefer compact tables with original requirement IDs and explain the highest-cost cross-group concepts. When the user only asks for a partition, prioritize the selected groups, their metrics, trade-offs, and reproducible model over exhaustive narration.
