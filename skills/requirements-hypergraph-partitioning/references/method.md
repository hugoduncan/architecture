# Method and mathematics

## Model

Let `R` denote requirements and `C` canonical domain concepts. For requirement `r`, let `C(r)` be its concept set. The incidence relation is `I = {(r,c) : c in C(r)}`. Hypergraph `H=(V,E)` has `V=R` and concept edge `e_c = {r in R : (r,c) in I}`. Preserve `concept_id`, `description`, `requirement_ids`, `weight`, and evidence for each incidence.

A flat partition `P={G_1,...,G_k}` must consist of disjoint, nonempty subsets with union `R`. For each group, `C(G)=union_{r in G} C(r)`.

For positive concept weight `w(c)`:

- **Group footprint:** `K(G)=sum_{c in C(G)} w(c)`.
- **Maximum footprint:** `Kmax(P)=max_G K(G)`.
- **Total footprint:** `T(P)=sum_G K(G)`.
- **Connectivity:** `lambda_c(P)=|{G in P : G intersects e_c}|`.
- **Duplication/cut connectivity:** `D(P)=sum_{c: |e_c|>0} w(c)*(lambda_c(P)-1)`.
- **Identity:** `T(P) = sum_{c: |e_c|>0} w(c) + D(P)`. Therefore total footprint and connectivity are NOT independent optimization criteria when using the same weights. Do not double-count them as independent benefits.
- **Cross-boundary dependency penalty:** For separately identified behavioural dependency `d` with vertex set `e_d`, optional weight `v(d)`, define `X(P)=sum_d v(d)*(lambda_d(P)-1)`. Declare whether a behavioural edge overlaps a domain concept edge and explain handling.

An illustrative combined score is `alpha*normalized(Kmax) + beta*normalized(D) + gamma*normalized(X) + delta*normalized(F)`. Fragmentation `F` can penalize `k`, tiny groups, or imbalance; define it explicitly. Prefer reporting the objective vector `(Kmax,D,X,F)` and Pareto comparisons first. Never claim a universally correct choice of coefficients.

## Candidate generation

- For small instances enumerate candidate assignments up to symmetry or use exact constrained optimization. Enumerations must actually run if claimed.
- For larger instances use multilevel hypergraph partitioners (if accessible) for connectivity, or recursive bisection plus local reassignment/swap to improve `Kmax` and dependency constraints. Standard partitioners do not necessarily optimize `Kmax` directly; verify against intended objectives.
- A simple transparent heuristic: seed `k` groups with distant requirement concept sets, assign each remaining vertex to the group with smallest feasible marginal increase in target cost, then iteratively move or swap vertices while reducing the objective and respecting constraints. Run multiple seeded orders if possible. Disclose heuristic nature.
- Consider `k` in a reasonable bounded range, with declared min-size or imbalance constraints; compare solutions for each `k` rather than picking a `k` only because its cuts are small.
- Use Jaccard overlap only as an optional heuristic for seeding or qualitative description. It does not replace hypergraph optimization.

## Recursive hierarchy

For each current group, assess whether a proposed split substantially reduces maximal child footprint, and what it costs in extra cross-child connectivity. State a stopping rule (for example, min group size, negligible max-footprint improvement, intolerable cut cost, or required invariant split). Every internal node contains exactly the leaves below it.

A concept is *shared* if it occurs in multiple children. A concept is *abstracted at the parent* only when there is an explicit, semantically adequate abstraction hiding its relevant internal details. Define `A(G)` as concepts genuinely hidden by ancestor abstractions; `Klocal(G)=sum_{c in C(G)\A(G)}w(c)` is an optional **conditional** measure, not automatically inferable from incidence data. Report raw footprint alongside it.

## Interpretation and edge cases

- A concept used by many requirements may represent foundational vocabulary, an undifferentiated concept, or true coupling. Inspect the domain before reweighting or decomposing it.
- Singleton hyperedges do not add to cut cost, but do add to group footprints.
- Requirements with no concepts require review; they may express quality-related requirements, be underspecified, or lack concept extraction.
- Cross-cutting requirements may affect many groups without implying co-location. If a source uses “non-functional,” identify its concrete behavior, performance, quality concern, or imposed restriction; preserve each obligation.
- Mandatory behavioural/invariant relationships can override numerical scores.
- Uncertainty: rerun partitions under alternate concept assignments rather than silently forcing a single interpretation.
- Hierarchical partition tree, conceptual specialization hierarchy, and implementation hierarchy are distinct constructs.

## Reproducibility checklist

Record input requirement versions, concept normalization decisions, uncertain incidence assignments, each edge/weight, all partition constraints, search method, score definitions and scaling, all candidate assignments, objective values, and selected rationale. Distinguish measured values from estimates. Preserve stable IDs throughout.
