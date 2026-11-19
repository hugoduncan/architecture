# Project choices for later Systura recording

These entries preserve user-confirmed direction. They are not new Systura records,
allocated IDs, reviewed links, or approval of unresolved protocol details. Future entries
must distinguish proposals from selected choices and use the same substantive fields.

## 1. Define entities independently of realisation and assertion status

- **Subject:** Meaning and eligibility of entity definitions and entity links.
- **Alternatives:** Require realised counterparts; classify entities by intended or
  observed status; keep those concerns separate from entity and link definitions.
- **Chosen alternative:** Define and link entities whether or not they are realised.
  Intended/observed status is orthogonal, not a required part of this definition model.
- **Rationale:** The user explicitly corrected these distinctions on 2026-11-18.
  An intended component is still a component; lack of code does not prevent definition.
- **Consequences:** Architectural and code entities can be described before
  implementation. The extension does not establish existence, conformance, or evidence.
  Separate future work may describe assertion status or realisation.

Common content, labels, and initial relationship meanings are selected below;
storage remains open.

## 2. Keep types distinct from their instances

- **Subject:** Entity identity and classification in the extension.
- **Alternatives:** Conflate a code type with objects of that type; model the type
  and each modeled instance as distinct entities.
- **Chosen alternative:** Types and instances are distinct. A model-kind label
  must not be treated as an instance-of relationship to the labeled code type.
- **Rationale:** The user explicitly clarified this distinction after the CLI example.
- **Consequences:** Examples and validation must preserve separate identities when
  both are modeled. Representation is not instantiation. Exact vocabulary and
  storage remain open; this choice does not require runtime-object inventories.

## 3. Use a language-independent model with bounded code granularity

- **Subject:** Entity abstraction and code extraction depth.
- **Alternatives:** Model language-specific bindings and runtime objects; use
  common concepts down to functions and abstractions defining data, operations, or both.
- **Chosen alternative:** Use a language-independent model. Stop code extraction
  at functions and abstractions defining data, operations, or both. Native source names and forms can locate or
  describe entities without defining a separate language metamodel.
- **Rationale:** The user explicitly selected these limits after the three examples.
- **Consequences:** Do not extract parameters, fields, expressions, bindings,
  closures, or runtime objects. Describe necessary behavior at the selected level.
  Structural types and interfaces need not have language-level class declarations.
  The exact vocabulary and serialization remain open. Type/instance
  distinction does not require recording instances.

## 4. Select entities by modeling need, not implementation detail

- **Subject:** When to introduce a separately identified entity.
- **Alternatives:** Create an entity for every distinguishable implementation
  detail; select entities that need independent identification and relationships.
- **Chosen alternative:** Add an entity when it needs independent identification
  and relationships, not merely because the implementation contains a
  distinguishable detail. Otherwise, retain the detail in an entity or relationship
  description. Apply the extraction boundary first.
- **Rationale:** The rewritten examples preserve useful meaning without parameter,
  binding, or runtime-object nodes. The user requested this selection rule.
- **Consequences:** Being distinguishable in source is insufficient reason to create
  a record. Explain the modeling need when choosing entities; this is a semantic
  judgment, not an automatic extraction test. The rule does not require existing
  code, an already-authored link, or a realised counterpart.

## 5. Define abstractions by cohesion, not a data/interaction split

- **Subject:** Entity boundaries and descriptive aspects.
- **Alternatives:** Separate data types from interaction interfaces by default;
  follow each source declaration; define cohesive abstractions that can combine
  data, operations, and contracts across declarations.
- **Chosen alternative:** Use cohesive meaning and responsibility. Type and interface
  classifications need not be mutually exclusive. Give a data definition, operation,
  or contract separate identity only when independent relationships and references
  justify it within the extraction boundary.
- **Rationale:** The user identified records implementing protocols and maps with
  operating functions as similar abstractions and approved making this explicit.
- **Consequences:** No forced data/behavior split or one-declaration/one-entity rule.
  Independently shared contracts remain possible. The common kind vocabulary and
  storage format remain open. This does not introduce runtime entities.


## 6. Use one common entity record

- **Subject:** Entity record content across kinds and languages.
- **Alternatives:** Separate formats; common record with kind-dependent fields;
  common content with optional descriptive sections.
- **Chosen alternative:** Require known ID, name, and substantive definition of
  meaning, responsibility/contract, boundary, and independent identity. Permit
  optional multiple source locators. No kind-dependent required fields.
- **Rationale:** The user accepted the recommendation supported by all three examples.
- **Consequences:** Data, operations, and contracts can share one definition.
  Serialization and revision metadata remain open. Choice 9 below governs
  unresolved content.

## 7. Use optional overlapping kind labels for navigation

- **Subject:** Entity classification.
- **Alternatives:** Exclusive kind; required multiple kinds; optional overlapping
  labels; no kind field.
- **Chosen alternative:** Optional overlapping, language-independent descriptive
  labels for search and grouping. Labels select neither schemas nor relationship
  permissions and do not establish semantic validity.
- **Rationale:** The user accepted this recommendation; aspects overlap without
  requiring classification for every entity.
- **Consequences:** Choices 8–11 below govern labels, endpoint meaning, and validation.
  Omitting labels does not invalidate otherwise sufficient entity content.


## Further selected choices

[Labels, definitions, and validation](project-decisions/labels-definitions-and-validation.md)
records choices 8–11: project-defined labels with shared meanings; useful partial
definitions; semantic endpoint roles independent of labels; and structural checking
separate from semantic review. This split keeps each document small.


[Initial relationship vocabulary](project-decisions/relationship-vocabulary.md)
records choices 12–14: six relation meanings, explicit directional assertions,
prose conditions, composition constraints, and excluded initial relation types.


[Link structure and identity](project-decisions/link-structure-and-identity.md)
records choices 15–17: source-owned assertions, endpoint/relation identity,
uniqueness, prose descriptions, and explicit decomposition keys for Part of.
