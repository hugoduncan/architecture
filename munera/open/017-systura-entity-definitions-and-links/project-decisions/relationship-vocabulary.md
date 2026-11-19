# Initial relationship vocabulary

These user-accepted choices continue [project-decisions.md](../project-decisions.md).
They define task 017's initial entity relationship vocabulary, not new proposition
relations or implemented protocol/tool support. Endpoint roles depend on substantive
entity definitions, not kind-label membership.

## 12. Start with six relationship types

- **Subject:** Initial entity-to-entity relationship meanings.
- **Alternatives:** Generic Uses alone; a large vocabulary taken from source-language
  mechanisms; a small vocabulary preserving distinctions in the worked examples.
- **Chosen alternative:** Start with Part of, Uses, Provides, Calls, Accepts, and
  Returns, with the definitions below.
- **Rationale:** The user accepted the recommendation. The six meanings describe
  composition, use, supplied contracts, invocation, and input/output contracts
  without lower-level entities or language-specific models.
- **Consequences:** This is not a complete ontology. The extension mechanism remains
  open until a concrete relationship cannot be expressed accurately. Names here
  select meanings, not serialization tokens or record locations.

| Relationship | Meaning of source → target | Non-implications |
| --- | --- | --- |
| Part of | Source is a constituent of target within the described decomposition | Not directory containment, ownership, or shared lifecycle |
| Uses | Source relies on target to carry out a stated responsibility or behavior | Does not specify a call, execution order, or unconditional use; not proposition-validity Depends on |
| Provides | Source supplies capabilities described by the target contract | Does not prove conformance; the target need not have an interface label or language declaration |
| Calls | Source operation can directly invoke target operation | Not unconditional execution, a call-site identity, or a runtime instance |
| Accepts | Source operation accepts input values described by target abstraction | No parameter entities; not all target-described values must be valid in every context |
| Returns | Source operation can return values described by target abstraction | Not guaranteed successful return or the only possible result |

Endpoints are entity definitions, not runtime values. Accepts and Returns refer
to values described by the target. An abstraction can combine data, operations,
and contracts; these relations do not impose a data/behavior partition.

## 13. Author explicit directional assertions with bounded semantics

- **Subject:** Shared authoring and interpretation rules for entity links.
- **Alternatives:** Store inverse and inferred links; author repeated generic and
  specific claims; author explicit directional claims with derived navigation.
- **Chosen alternative:** Author one direction; derive incoming navigation. Infer
  no additional assertions and store no automatic inverse/transitive links.
  Prefer the precise relation; omit Uses when it merely repeats Calls, Accepts,
  or Returns. Record conditions in link descriptions initially. Review endpoint
  definitions independently of labels.
- **Rationale:** The user accepted explicit meaning without redundant bookkeeping
  or a hidden type/inference system.
- **Consequences:** A Calls link does not create a Uses assertion. Prose can state
  “when Kaocha mode is selected” without structured condition fields. Link syntax and storage remain open. [Choices 15–17](link-structure-and-identity.md)
  select identity, uniqueness, and source authority.

Part of rejects self-links and cycles within the same decomposition. Multiple
parents are permitted; no strict tree is selected. Each link explicitly names a glossary-defined decomposition key under choices
15–17; file syntax remains open. Other self-link and cycle rules follow each
relation's meaning; recursive Calls can be valid. Do not impose a blanket DAG rule.

Structural checking and semantic review remain separate under choices 10–11.
Prose conditions may require semantic review rather than mechanical interpretation.

## 14. Exclude unnecessary initial relationship types

- **Subject:** Boundary of the first vocabulary.
- **Alternatives:** Adopt all earlier example relations; include only the six
  selected meanings and defer unsupported needs.
- **Chosen alternative:** Leave out Declares, Instance of, Implements/Realises,
  Owns, and Related to initially.
- **Rationale:** Source organization can use locators; runtime instances and
  realisation tracking are out of scope; Owns lacks a selected responsibility,
  resource, or lifecycle meaning; Related to does not explain the connection.
- **Consequences:** Remove Declares from examples without replacing it by an
  inaccurate Uses or Part of claim. Retain unresolved connections in prose rather
  than asserting misleading links. No implementation or source-to-model relation
  follows from a locator. Revisit vocabulary only for a concrete unmet need.

## Example assertions

```text
Graph discovery — Part of {decomposition: logical-structure} → Systura CLI
CLI orchestration — Uses → Result sink
Network transport — Provides → Transport contract
Run tests — Calls → Execute tests
Project graph — Accepts → Catalog
Parse catalog — Returns → Catalog
```

Here logical-structure means composition by responsibility within the application.
These illustrate the selected meanings. They do not allocate entity IDs or select
an authoritative file format.
