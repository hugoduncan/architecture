# Systura entity definitions and links

## Intent

Extend Systura with explicit entity definitions and typed entity-to-entity links.
Readers must identify architectural and code entities, understand their links,
and maintain them as the model changes.

Status: design discussion. Resolve record and relationship choices before protocol
implementation.

## Problem and context

Systura currently defines requirements, decisions, and qualities. Its `entity`
path component groups propositions but supplies no entity definition. Existing
relationships describe proposition links, not a general entity graph.

Sources:

- [Protocol](../../../systura.md) and [relationships](../../../systura-protocol/relationships.md).
- [Architecture assertion metamodel](../../../ramora/system-design/meta-model.md):
  prior vocabulary, not authority for this extension or its assertion statuses.
- User discussion on 2026-11-18: entities and link descriptions, no decision
  connections, realisation-independent definitions, language independence, bounded
  scope, and abstractions that can combine data and operations.

Enclosing concerns: retrieval (R0/R1), independent completeness (R5), low mechanical
maintenance (R7), compact references (R8), and language-independent bounded scope
([R29](../../../systura/systura/requirements/R29-keep-the-entity-model-language-independent-and-bounded.md)).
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

### Settled principles

The scope rules above settle cohesion, overlapping aspects, selective identity,
language independence, and extraction depth. A source declaration need not define
an entity boundary. A contract or operation gets independent identity when it
needs independent references and relationships; this is not a mandatory partition.

### Selected record and labels

Use one common record: required known ID and name, and a substantive definition
covering cohesive meaning, responsibility/contract, boundary, and independent
identity. Source locators are optional and may be multiple. No kind-dependent
required fields apply. Data and operations may share descriptive sections.

Kind labels are optional, overlapping, language-independent navigation aids.
They do not select schemas, relationship permissions, or semantic validity.
The [comparison](entity-record-and-kind-options.md) retains alternatives and limits.

### Supported proposals, not selected choices

The [CLI](cli-entity-link-example.md), [viewer](viewer-entity-link-example.md), and
[Scry](scry-entity-link-example.md) examples support a small relationship vocabulary
and prose for incidental detail unless queries or validation need qualifiers.
They show no current need for independent link IDs or qualified parallel links;
this does not prohibit them. Relations and link representation remain open.

**Next:** Resolve label governance, unresolved-content rules, and relationship
vocabulary/endpoint validation, then identity, storage, and lifecycle mechanics.

### Unresolved choices and mechanics

- Unknown/inapplicable substantive content, optional additions, and label governance.
- Relationship vocabulary, endpoint checks, and any structured qualifier needs.
- Logical IDs, storage locations, and existing entity-directory names.
- Link authority, identity, duplicate rules, and concrete need for parallel links.
- Revision and lifecycle rules for entities, relationship types, and links; no
  automatic inheritance of proposition pin semantics.
- Derived discovery and maintenance without manual backlinks or target changes.
- Current catalog/tool compatibility and explicit unsupported forms.

Resolve or defer these explicitly before protocol implementation. The examples
are semantic checks, not an approved vocabulary or complete coverage claim.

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
