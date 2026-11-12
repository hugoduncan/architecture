# Method: Formal Concept Analysis for requirements

## Formal context and closure

Let `G` be requirements, `M` canonical domain concepts, and `I ⊆ G × M` the incidence relation. For `A ⊆ G`, define:

`A' = {m ∈ M | for every g ∈ A, (g,m) ∈ I}`.

For `B ⊆ M`, define:

`B' = {g ∈ G | for every m ∈ B, (g,m) ∈ I}`.

A **formal concept** is `(A,B)` where `A'=B` and `B'=A`; `A` is the **extent** and `B` is the **intent**. The derivation operators are antitone. Double derivation (`A''`, `B''`) gives a closure operator. Formal concepts are ordered `(A1,B1) ≤ (A2,B2)` iff `A1 ⊆ A2`, equivalently `B2 ⊆ B1`.

The extent of a formal concept is the set of requirements sharing *all* attributes in its intent. The *conceptual footprint* of that same extent is instead `⋃_{g ∈ A} C(g)`; it is generally larger than `B`.

The top concept has extent `G` and intent `G'`. The bottom concept has intent `M` and extent `M'` (possibly empty). Empty extents or intents are valid in FCA and should not be silently discarded when describing the complete lattice.

## Constructing good attributes

Use concepts necessary for interpretation or satisfaction of each requirement, not every noun mentioned. Normalize same-meaning terms, split different-meaning terms, avoid masking important distinctions with overly broad abstractions. Retain the evidence for each incidence decision; flag uncertain edges and test alternative assignments. Concepts shared by all requirements contribute no partition discrimination but might be semantically important.

Quality concerns and imposed constraints may be represented as concepts when relevant to requirement meaning; otherwise retain them explicitly in requirement statements and linked records or typed dependencies. Do not demote obligations to administrative metadata or confuse performance requirements with business entities.

## Computation and verification

For small contexts, compute closures directly. To enumerate all intents, use a complete closure enumeration algorithm such as **NextClosure**, or a suitable FCA package. A set `B` of attributes yields the formal concept `(B', B'')`; it is closed exactly when `B=B''`. To verify the lattice, calculate order by inclusion and the Hasse diagram using only cover relationships (remove transitive edges). The number of concepts can be exponential in `min(|G|,|M|)`; do not claim complete manual enumeration on a large context.

When only selected concepts are reported, explain the selection rule (e.g., minimum extent support, minimum intent size, business relevance, or an explicit stability measure). These filters are analytical choices, not intrinsic FCA outputs.

## Candidate groups and partitions

FCA extents can overlap. If the goal is an overlapping group map, preserve that overlap and describe each group's shared intent and total conceptual footprint.

If a **disjoint** partition `P={G1,...,Gk}` is needed, this is a separate decision. Define:

- `C(Gi) = ⋃_{g∈Gi} C(g)`.
- `K(Gi)=|C(Gi)|` (or a documented weighted sum).
- `D(P)=Σ_i |C(Gi)| - |⋃_{g∈G} C(g)|`, the number of duplicated concept presences across groups (unweighted).
- `Kmax(P)=max_i K(Gi)`.
- `X(P)` as an explicitly defined crossing-dependency measure, if information on behavioural or causal dependencies exists.

Minimizing total footprint or duplication without analytical balance/size constraints tends to prefer one undivided group; minimizing maximum footprint without fragmentation constraints tends to prefer singletons. Compare sensible candidate group counts and constraints and ideally report a Pareto comparison of complexity, duplication, and coherence. A heuristic cannot establish mathematical optimality.

## Hierarchies and boundaries

The FCA lattice is a partial order and can have multiple parents. A tree obtained by selecting a subset of concepts, clustering, or recursive decomposition is a new derived artifact. Parent-child relations in a requirement hierarchy must be justified by conceptual specialization or responsibility; do not simply conflate lattice cover edges with architectural containment.

For each proposed architectural boundary, identify concepts it encapsulates, shared interfaces, cross-boundary invariants and events, and requirements whose behaviour crosses the boundary. Distinguish a concept reused across groups from a harmful dependency. Changes in requirements or incidence assignments can change the lattice; consider simple sensitivity tests for important or uncertain attributes.
