# Entity semantics and granularity

An entity describes a cohesive abstraction with substantive meaning, responsibility
or contract, boundary, and reason for independent identity. Models are language-independent:
source-language constructs can locate or explain an entity but do not define a language
metamodel. One common [record](record-fields.md) applies to all entity kinds.

Select an entity because independent references and relationships justify it, not
merely because source code contains a distinguishable detail. Otherwise keep the
detail in entity or relationship prose. This requires judgment; it does not require
an existing authored link, existing code, or a realised counterpart.

## Abstraction limits

The smallest modeled code units are functions and abstractions defining data,
operations, or both. Do not extract parameters, fields, expressions, local bindings,
call sites, closure values, or runtime objects as code entities. Useful behavior can
be described at the selected level without lower-level nodes.

An abstraction may combine data, operations, and contracts across several source
declarations. Do not force data/behavior separation or one entity per declaration.
A class with methods, a record implementing protocols, and a map with operating
functions may each form a cohesive abstraction. Give an operation, data definition,
or shared contract separate identity only when independently useful references and
relationships justify it within the granularity boundary.

Types, instances, and representations remain distinct concepts. A kind label is not
an instance-of relationship and representation is not instantiation. This distinction
does not require a runtime-object inventory; runtime entities remain excluded.

## Partial and unrealised definitions

Definitions and links need not have realised counterparts. Their presence establishes
neither implementation existence nor conformance. Realisation tracking and intended/
observed assertion status are separate concerns, not required fields.

ID and name must be known. Content must distinguish the entity and explain its
modeling purpose. Explicit substantive questions can remain if the abstraction is
interpretable; name-only or Unknown-only definitions are insufficient. Optional
labels and locators can be absent without Unknown markers.

Kind labels are optional, overlapping navigation aids. They select neither schemas
nor relationship permissions. Use [model-local meanings](vocabulary.md), reusing a
label when it fits. Source locators are descriptive references, not identity or
permission to access files. Do not infer equivalence across models from labels or
source paths.

[Relationship](relationships.md) roles depend on endpoint meaning, not label membership.
Structural validity cannot establish adequate meaning, cohesion, or scope. Keep
[semantic review](validation.md) separate.
