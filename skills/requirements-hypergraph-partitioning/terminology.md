# Hypergraph partitioning terminology mappings

Apply the [shared vocabulary](../terminology.md). Mathematical and grouping terms
below are method vocabulary, not additional ISO definitions.

| Method term | Meaning and mapping |
| --- | --- |
| Requirement vertex | A requirement record in the declared set `R`. Source goals, events, and concerns are not automatically requirements; document any candidate statements derived from them. |
| Concept hyperedge | Incidence linking requirements that depend on a domain concept. Incidence is not proof of causal dependence, requirements derivation, or architectural containment. |
| Dependency hyperedge | A separately evidenced behavioral relation. State its meaning rather than treating every connection as requirements traceability. |
| Conceptual footprint / complexity | The defined concept-count or weighted metric, not a general measure of system complexity or architectural quality. |
| Partition constraint | A restriction on permissible assignments, group sizes, or group counts. Distinguish analytical choices from externally imposed system constraints; preserve the source of each. |
| Comparison setup | Starting weights, group counts, and analytical restrictions. Do not call this a baseline without evidence of formal approval and designation of a fixed configuration-item version. |
| Hierarchy | A partition tree, distinct from requirements refinement, conceptual specialization, or implementation structure. Tree membership does not establish a derived requirement. |
| Bounded context / module | A candidate model-and-language / solution boundary. Neither follows automatically from a low-cut partition or stable score. |

State the system-of-interest and retain requirement scope, conditions, imposed
constraints, approval status, and derivation/allocation paths. Keep incidence and
group mappings as separate project links. If reusing an FCA formal context, retain
its mathematical meanings of object, attribute, and intent; do not reinterpret
it as an entity's environmental context.

Check coverage, disjointness, metric arithmetic, and optimization claims against
the declared mathematical model. These checks do not establish requirements
verification (well-formedness), requirements validation (stakeholder intent), or
system verification/validation. Evaluate candidate boundaries against relevant
behavior and change scenarios; report the reference and evidence, not a claim
that partitioning alone produces architecture design or a solution design.
