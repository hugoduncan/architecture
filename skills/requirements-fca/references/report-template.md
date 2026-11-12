# Requirements FCA report template

## 1. Scope and input

- System-of-interest, boundary, objective, and intended use of analysis
- Requirements source and provenance; coverage count
- Requirement splitting decisions; derivation/allocation links, separately from group mappings
- Source kinds, proposed requirements, and approval status; retained conditions and constraints

## 2. Concept glossary and normalization

| Concept ID | Canonical term | Working meaning / scope | Aliases / method mapping | Evidence / uncertainty |
|---|---|---|---|---|

## 3. Formal context

- Define `G`, `M`, `I` and incidence criteria.
- Show binary requirements × concepts table or link the full machine-readable matrix.
- Highlight questionable incidences, universal and isolated concepts.

## 4. Formal concept analysis

| FCA ID | Extent (requirements) | Intent (shared concepts) | Verified closed? |
|---|---|---|---|

- Enumeration status: complete / selective.
- If selective: filtering criteria and algorithm.
- Lattice order and covers (or machine-readable edge list).
- Discussion of overlapping extents and general/specific intents.

## 5. Conceptual structure

- Shared conceptual cores.
- Cross-cutting concepts and requirements.
- Conceptually mixed or ambiguous requirements.
- Distinguish shared intents from union footprints.

## 6. Candidate groups and partitions

| Group | Requirements | Shared intent | Total concept footprint | Dependencies / overlap |
|---|---|---|---|---|

If proposing disjoint partitions:

| Candidate | Number of groups | Max footprint | Concept duplication | Crossing dependencies | Caveats |
|---|---:|---:|---:|---:|---|

State which constraints and heuristics determined group membership. Record any disagreements between conceptual and behavioural cohesion.

## 7. Optional hierarchy

- Group tree, separately from FCA lattice.
- Shared parent-level concepts and child-specific concepts.
- Explain any abstraction proposed to reduce local conceptual burden.

## 8. Architectural implications

- Candidate modules/bounded contexts and their conceptual responsibilities.
- Possible interfaces, dependencies and invariants.
- Risks, tensions and architectural hypotheses.

## 9. Uncertainties and reproducibility

- Attribute-assignment uncertainties and sensitivity analysis.
- Calculation tool or algorithm, parameters and data location.
- Unverified results, incompleteness and alternatives.
- Mathematical checks performed versus requirements verification/validation still needed.
- Original requirement IDs traced to every derived group.
