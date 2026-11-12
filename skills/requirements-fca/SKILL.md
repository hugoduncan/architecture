---
name: requirements-fca
description: Analyze heterogeneous software requirements using Formal Concept Analysis (FCA). Extract and normalize domain concepts, build a formal context, compute or verify formal concepts and their lattice, identify overlapping conceptual clusters, and derive traceable candidate requirement partitions, hierarchies, and architectural boundaries. Use when asked to apply FCA, concept lattices, or concept-based grouping to requirements.
---

# Formal Concept Analysis of Requirements

Use this skill to discover the conceptual structure of a set of requirements, then assess whether that structure suggests useful requirement groups or architectural boundaries.

**Core distinction:** FCA computes a *lattice of overlapping closed extent–intent pairs*. It does **not** directly solve the separate optimization problem of partitioning requirements into disjoint groups. Never present an invented hierarchy or intuitive clustering as an FCA result.

Read [shared terminology](../terminology.md) for ISO-aligned vocabulary and
[method mappings](terminology.md) for terms specific to this skill.

## Workflow

1. **Inventory requirements.** Preserve original IDs, exact wording, source, approval status, and requirement scope. Distinguish requirements from source goals, scenarios, events, quality concerns, and rules; record any proposed requirement derived from them. Where a statement contains independent obligations, optionally create traceable atomic subrequirements, without losing the original.
2. **Extract domain concepts.** Identify domain entities, events, states, processes, relationships, rules, invariants and constraints needed to understand or satisfy each requirement. Prefer semantic dependencies over incidental keyword occurrences. Normalize synonyms, disambiguate homonyms, and flag uncertain mappings.
3. **Construct formal context.** Define `K=(G,M,I)`, where objects `G` are requirements, attributes `M` are canonical concepts, and `(g,m) in I` exactly when the requirement depends on that concept. Output glossary, incidence table, and a machine-readable representation such as CSV or EDN.
4. **Compute formal concepts.** Derive closed pairs `(A,B)` with `A'=B` and `B'=A`; identify order by extent inclusion (equivalently reverse intent inclusion). For small contexts enumerate all formal concepts; for large contexts run an FCA algorithm if a computation tool is available, or explicitly state that only selected verified concepts are shown. Verify closure; never infer lattice edges by intuition alone.
5. **Analyze the lattice.** Identify shared conceptual foundations, meaningful overlaps, cross-cutting concepts, groups that mix several domains, and requirements that do not fit cleanly. Keep *shared intent* separate from the *union of all concepts* needed by requirements in an extent.
6. **Propose candidate groups.** Derive overlapping candidate groups from the formal concepts. If a **disjoint partition** is requested, assign each requirement to exactly one group as a separate heuristic/optimization step. Evaluate conceptual footprint, duplicate concepts across groups, dependency crossings, behavioural coherence, and fragmentation. Explain choices and conflicts.
7. **Propose a hierarchy if useful.** Distinguish the concept lattice (a partial order, often not a tree), an optional tree of requirement groups, and architectural decomposition. Describe parent abstractions only when semantically justified; do not automatically subtract concepts merely because they occur in multiple children.
8. **Interpret architecturally.** Suggest possible responsibilities, bounded contexts, interfaces, invariants and tensions, while labeling these as hypotheses rather than FCA theorems. Preserve requirements derivation/allocation links separately from concept/group mappings.
9. **Check the analysis and report.** Apply the checks below and render findings in the structure in `references/report-template.md`.

Read `references/method.md` for definitions, algorithms, scoring and edge cases. Read `references/report-template.md` for the reporting format.

## Mandatory checks

- Every original requirement is represented and traceable; do not invent requirements or domain facts.
- The formal context explicitly records all attribute assignments and ambiguities.
- For every reported formal concept `(A,B)`, verify `A'=B` and `B'=A`.
- Label partial lattice enumeration clearly; do not claim completeness without computation or proof.
- Do not call a set of similar-sounding requirements a formal concept without checking closure.
- Do not equate a formal concept's *intent* with the union of concepts used by its *extent*.
- Do not claim FCA optimizes conceptual footprint, partitions, or architectures.
- A proposed partition must cover all requirements, contain no overlapping assignments, and state its objective/constraints.
- Mark decisions supported by requirements separately from assumptions and architectural hypotheses.

## Scale and tool use

For modest inputs, construct the incidence relation and calculate closures explicitly. When the lattice is too large for reliable manual enumeration, use executable FCA tooling where available (e.g., a NextClosure implementation), and include reproducible code/data if possible. If no computation is possible, provide the formal context and only individually closure-verified examples; state the limitation.

## Expected deliverables

1. Normalized concept glossary and ambiguity log.
2. Requirements-by-concepts incidence matrix (and machine-readable data if practical).
3. Formal concepts with extents, intents, and order/lattice relations, with completeness status.
4. Analysis of overlaps, shared concepts, and cross-cutting concerns.
5. Candidate groups and optionally candidate partitions, with quantitative and qualitative comparison.
6. Optional hierarchical grouping and architectural interpretation.
7. Uncertainties, reproducibility notes, and traceability mapping.
