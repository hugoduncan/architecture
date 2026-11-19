# EM-R1 Keep Entity Models Language Independent and Bounded

Revision: 1

## Subject

Systura Entities, the standalone entity-model protocol, and its entity/link definitions.

## Required outcome or constraint

Describe architectural and code entities using language-independent concepts.
Define cohesive meaning and responsibility, not source-language constructs. An
entity may combine data, operations, and contracts across several declarations;
type/interface aspects need not be mutually exclusive. Give an aspect separate
identity only when independent references and relationships justify it.

The smallest modeled code units are functions and abstractions defining data,
operations, or both. Do not extract parameters, fields, expressions, local bindings,
call sites, closure values, or runtime objects. Classes with methods, records with
protocol implementations, and maps with operating functions can all describe
cohesive abstractions. Definitions need not have existing code or realised counterparts.
Native names and paths can locate entities without defining a language metamodel.
Types, instances, and representations remain distinct; no runtime inventory is required.

## Rationale/source

The user selected bounded language independence in task 017, then required an
independent protocol. This replaces R29's Systura Decisions extension subject explicitly,
retaining the abstraction limits without making the new protocol part of Systura Decisions.

## Satisfaction criterion

- Describe Python, JavaScript, and Clojure examples through common concepts.
- Include a class/method, record/protocol, and map/functions abstraction without a
  forced data/behavior split, plus an unrealised entity and a justified shared contract.
- Define calls and input/output contracts without below-function or runtime nodes.
- Protocol use requires neither Systura Decisions nor automatic code extraction.

These are semantic acceptance checks, not implementation or satisfaction claims.

## Relationships

- Replaces: [R29 — Keep the Entity Model Language Independent and Bounded](../../systura-decisions-protocol/requirements/archived/R29-keep-the-entity-model-language-independent-and-bounded.md)
