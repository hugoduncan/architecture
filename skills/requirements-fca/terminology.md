# FCA terminology mappings

Apply the [shared vocabulary](../terminology.md). Preserve the established
mathematical terms and notation below; they are not ISO architecture definitions.

| FCA term | Meaning and mapping |
| --- | --- |
| Formal context | The incidence structure `K=(G,M,I)`, not the environment relevant to an entity. Qualify it as “FCA formal context.” |
| Object | A member of `G`, here a requirement record; not necessarily a domain entity or system element. |
| Attribute | A member of `M`, here a canonical domain concept used for incidence. Qualify as “FCA attribute”; distinguish it from an inherent entity property, a quality attribute, or administrative metadata. |
| Formal concept | A closed extent–intent pair, not simply a domain concept or a fundamental architectural concept. |
| Intent | The shared FCA attributes of an extent, not stakeholder intent or a statement of intended use. |
| Derivation / closure | Mathematical operations on the incidence relation, not requirements derivation or approval. |
| Partition constraint | An analytical restriction on grouping; not automatically an externally imposed system or development constraint. Record its source and whether it is mandatory or chosen for analysis. |
| Hierarchy | Qualify as lattice order, requirement-group tree, requirements refinement, or candidate architectural decomposition. Their parent-child links mean different things. |

Inventory requirements separately from elicitation sources such as goals, events,
and concerns. Preserve original source records; mark proposed requirement
statements and their derivation explicitly. State the requirement set used as `G`;
if exploratory analysis includes other records, declare that change of scope.
Preserve conditions and constraints when splitting statements.

Incidence, group membership, and architecture hypotheses are project model links.
Preserve requirements derivation/allocation paths separately; shared concepts do
not establish those paths. Checking closure, order, coverage, and arithmetic
verifies mathematical properties of the analysis, not requirements well-formedness,
stakeholder intent, or an implemented system. State which checks occurred and
which requirements verification/validation and architecture evaluations remain.
