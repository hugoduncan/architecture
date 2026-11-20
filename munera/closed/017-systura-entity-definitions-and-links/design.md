# Systura entity definitions and links

## Intent

Extend Systura with explicit entity definitions and typed entity-to-entity links.
Readers must identify architectural and code entities, understand their links,
and maintain them as the model changes.

Status: closed as superseded, not implemented. The user selected a separate
entity-model protocol. [Task 018](../../closed/018-independent-entity-model-protocol/design.md)
owns that scope. The former proposal below is input, not new-protocol authority.

## Problem and context

The [protocol](../../../systura-decisions-protocol.md) defines propositions, not explicit entities.
Its entity-directory grouping supplies no entity definition. Existing
[relationships](../../../systura-decisions-protocol/relationships.md) connect propositions.
The [prior metamodel](../../../ramora/system-design/meta-model.md) is input, not
authority. User discussion on 2026-11-18 established the constraints below.

Enclosing concerns: retrieval (R0/R1), independent completeness (R5), low mechanical
maintenance (R7), compact references (R8), and language-independent bounded scope
([R29](../../../systura/decisions/systura-decisions-protocol/requirements/archived/R29-keep-the-entity-model-language-independent-and-bounded.md)).
Evaluate context usage (Q1) and maintenance cost (Q2); benefits are not measured.

## Scope and constraints

1. Define entity records and identity rules.
2. Define relationship-type descriptions and link meanings.
3. Specify source, type, target, and any necessary qualifiers.
4. Specify discovery, validation, maintenance, revision, lifecycle, and compatibility.
5. Maintain independently complete protocol and development descriptions under R5.

Entities need not have realised counterparts or existing code. Intended/observed
status is orthogonal. Do not force architectural and code entities into disjoint
categories or assume one component per namespace. Storage grouping is not composition.

**Abstraction rule:** Define entities by cohesive meaning and responsibility, not
source-language constructs. An entity may combine data, operations, and an
interaction contract. These aspects need not be separate entities. One entity can
be described by several source declarations or artifacts.

Type and interface classifications need not be mutually exclusive. A class,
record, protocol, or interface declaration is a possible source representation,
not an automatic entity boundary. A map with cohesive operating functions can
define a similar abstraction without an enclosing declaration.

**Entity selection rule:** Add an entity when it needs independent identification
and relationships—not merely because implementation detail is distinguishable.
Apply this rule to data definitions, operations, and contracts. Keep other details
in descriptions. Neither existing links nor code are prerequisites.

**Extraction boundary:** The smallest independently modeled code units are functions
and abstractions defining data, operations, or both. Do not extract parameters,
fields, expressions, bindings, call sites, closure values, or runtime instances.
Not every operation needs its own entity. Native names and source forms locate or
describe entities; they do not require language-specific metamodels.

Types, instances, and representations remain distinct. Classification establishes
neither instantiation nor representation.

## Out of scope

- Entity links to decisions, requirements, or qualities.
- Assertion-status, evidence, confidence, or realisation-tracking models.
- Automatic extraction, runtime inventories, and code-to-model conformance.
- CLI/viewer implementation, broad migration, and a full ontology.

Recording protocol-development choices does not introduce decision-to-entity links.
Documentation does not establish current tool support.

## Decision status and next choices

### Selected content and validation

Use one common record: known ID/name and a substantive definition of cohesive
meaning, responsibility/contract, boundary, and independent identity. Locators
are optional and may be multiple. No kind-dependent required fields apply.

Project-defined kind labels are optional, overlapping, language-independent
navigation aids. Define each in a shared glossary; reuse fitting labels. Labels
select neither schemas nor relationship permissions. Glossary storage remains open.

Permit partial definitions that distinguish the entity and explain its modeling
purpose. State substantive gaps as open questions; `Unknown` alone is insufficient.
Optional labels/locators can be absent without an unknown marker.

Relationship types define meanings, endpoint roles, and constraints independently
of labels. Structural checks do not prove semantic validity; review appropriateness,
scope, and conditions separately under
[choices 8–11](project-decisions/labels-definitions-and-validation.md).

### Selected relationships

Use Part of, Uses, Provides, Calls, Accepts, and Returns under
[choices 12–14](project-decisions/relationship-vocabulary.md). Author one direction;
derive incoming navigation. Infer no extra assertions. Prefer precise relations
over redundant Uses links. Conditions initially belong in link descriptions.
Part of rejects self-links/cycles within one decomposition, but permits multiple
parents. Recursive Calls can be valid. Other constraints follow semantic meaning.

Exclude Declares, Instance of, Implements/Realises, Owns, and Related to initially.
Locators describe source organization. The [CLI](cli-entity-link-example.md),
[viewer](viewer-entity-link-example.md), and [Scry](scry-entity-link-example.md) examples
use these meanings with explicit composition scope.

### Selected link structure

[Choices 15–17](project-decisions/link-structure-and-identity.md) put outgoing links
in source records; incoming navigation/indexes are derived. Identity is
source/type/target, plus an explicit glossary-defined decomposition key for Part of.
No independent link IDs or duplicate assertions. Descriptions carry reasons/conditions;
require them when omission obscures meaning. Composition checks apply per key,
not kind label, with no implicit default.

**Next:** Entity IDs, file syntax, storage, revision, and lifecycle.

### Unresolved choices and mechanics

- Vocabulary extension and validation mechanisms.
- Shared glossary storage and maintenance; optional content additions.
- Logical IDs, storage locations, and existing entity-directory names.
- Link serialization and decomposition-key maintenance.
- Revision and lifecycle rules for entities, relationship types, and links; no
  automatic inheritance of proposition pin semantics.
- Derived discovery and maintenance without manual backlinks or target changes.
- Current catalog/tool compatibility and explicit unsupported forms.

Resolve or defer these explicitly before protocol implementation. The examples
are semantic checks, not complete coverage or implemented protocol claims.

## Acceptance criteria

- Specify records, relationship types, and links for independent authoring and checking.
- Demonstrate common concepts across Python, JavaScript, and Clojure, including an
  entity without code or a realised counterpart.
- Demonstrate a class with fields/methods, a Clojure record with protocol
  implementations, and a map with cohesive operating functions without forcing a
  data/behavior split. Do not require one entity per declaration.
- Demonstrate a contract shared by multiple entities, with a reason for separate
  identity. Do not require separate entities for every operation or aspect.
- Respect the extraction boundary; distinguish types from instances without
  requiring runtime records. Treat example source forms as representations.
- Give selected relationships precise direction, endpoints, qualifiers, constraints,
  non-implications, and explicit inference rules. Calls do not imply unconditional
  execution; composition implies no shared snapshot or lifecycle.
- Cover incoming/outgoing discovery, rename/move, duplicate/missing endpoints,
  invalid type usage, and lifecycle changes. Do not reuse proposition `Depends on`
  for code use without changing its meaning explicitly.
- Resolve or explicitly defer open questions. Keep both descriptions independently
  complete and consistent; state tool limits and preserve scope exclusions.
