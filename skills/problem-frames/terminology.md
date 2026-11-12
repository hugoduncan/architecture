# Problem Frames terminology mappings

Apply the [shared vocabulary](../terminology.md). Keep the method's world/machine
distinction. These mappings do not replace Jackson's terminology or claim that
ISO defines Problem Frames constructs.

| Method term | Meaning and mapping |
| --- | --- |
| Machine | Software under development. It can be only one element of the system-of-interest; state both boundaries. |
| Problem world / domain | Entities and phenomena relevant to the required effect outside the machine. These can be inside a wider system-of-interest; do not automatically classify them as its external environment. |
| World requirement | A statement of the desired world condition, including applicability, limits, and constraints. Its world orientation does not restrict the shared meaning of requirement to world statements. |
| Machine specification | Required machine-interface behavior. It can express software requirements in shared vocabulary; it is not necessarily implementation design or a complete software requirements specification (SRS). |
| Reference link | A requirement mentions a domain's phenomena; not an interface, allocation, or evidence link. |
| Constraint link | A requirement restricts a domain's behavior or properties. This method relation is not synonymous with an externally imposed ISO 29148 constraint. Use “PF constrains” in shared records. |
| Frame concern | An issue to resolve in the correctness argument. Relate it to affected stakeholder concerns where known; do not assume the two categories are identical. |
| Context diagram | A model of the machine, domains, and interfaces. Not automatically an architecture description or view. A problem frame is not a reference architecture. |

The implication from domain properties and machine specification to world
requirements is a model correctness obligation. Checking it does not establish
that an implementation meets the machine specification (verification), or that
the world requirements express stakeholder intent (requirements validation).
Review statement quality and consistency separately as requirements verification.
State assumptions, proof limits, and the reference for every evidence claim.
