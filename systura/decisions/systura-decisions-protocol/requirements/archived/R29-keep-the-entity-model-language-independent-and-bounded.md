# R29 Keep the Entity Model Language Independent and Bounded

Revision: 3

## Subject

The Systura entity model and its entity-to-entity relationships.

## Required outcome or constraint

Define architectural and code entities with language-independent concepts and
relationship meanings. The same model must describe systems, components, modules
or namespaces, functions, types, and interfaces across implementation languages.
Native names, source forms, and locations may describe or locate entities; they
must not require a separate language-specific metamodel.

Define entities by cohesive meaning and responsibility, not by source-language
constructs. An entity may combine data, operations, and an interaction contract.
These are aspects of an abstraction, not a required partition into entity kinds.
Type and interface classifications need not be mutually exclusive. One entity may
be described by several source declarations or artifacts.

Create a separate entity for a data definition, operation, or contract only when
it needs independent identification and relationships, within the selected scope.
An enclosing declaration does not automatically establish an entity boundary.

The smallest independently modeled code units are functions and abstractions that
define data, operations, or both. Do not extract
parameters, fields, expressions, local bindings, individual call sites, closure
values, or runtime objects as separate entities. Describe relevant behavior within
the enclosing entity or its relationships. A function-to-function call relationship
does not require a call-site entity or an execution trace.

Permit combined abstractions and independently identified contracts without
requiring language-level class or interface declarations. Types and instances remain distinct,
but runtime-instance modeling is outside this scope. Entity definitions must not
require existing code or a realised counterpart. This requirement does not select
a complete vocabulary, storage format, extraction implementation, or full ontology.

## Rationale/source

The user requested a language-independent entity model and limited scope after
reviewing Systura CLI, Systura viewer, and Scry examples on 2026-11-18. The examples
exposed details below the useful architectural boundary. The user selected functions
and types/interfaces as the lower extraction boundary rather than a language or
runtime metamodel. The user then clarified that records with protocol implementations
and maps with cohesive operating functions can define similar abstractions. The
boundary therefore concerns modeling units, not a data-versus-interaction split.
This bounds complexity while retaining architecture and code structure.

## Satisfaction criterion

- Describe representative Python, JavaScript, and Clojure entities with common
  concepts and relationship meanings, without language-specific record schemas.
- Show components, modules or namespaces, functions, types, and interfaces. Include
  a structural type or interface without a nominal class declaration and an entity
  without a realised counterpart.
- Describe a class with fields and methods, a Clojure record with protocol
  implementations, and a map with cohesive operating functions without forcing
  separate data and behavior entities. Definitions may span source declarations.
- Demonstrate a separately identified contract shared by multiple entities and
  explain its need for independent identity. Do not require separate records for
  every operation or aspect merely because the implementation distinguishes them.
- Review the entity definitions and links: none requires separate parameter, field,
  expression, binding, call-site, closure-value, or runtime-object entities.
- Describe a call between functions and a component's use of an interface without
  an execution graph. Native source names remain locators or descriptive information,
  not replacements for the common entity meanings.
- State the extraction boundary explicitly. Do not require complete language
  semantics, runtime inventories, or automatic extraction to use the model.

These criteria require semantic review. Structural catalog validation alone does
not establish satisfaction. Task 017 proposed the extension; it closed as superseded without implementation.
This requirement is retired after the separate-protocol scope change. EM-R1 records
the replacement obligation for the independent entity-model protocol. The former
subject and obligation above remain historical; retirement does not imply satisfaction.
