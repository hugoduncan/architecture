# Common abstractions across languages

This illustrative model contains three possible publication adapters and a planned
fourth adapter. They share a subject/purpose and are described together, not claimed
to be automatically equivalent or independently maintained alternative models.
Source forms are explanatory, not extracted code or evidence of realisation.

## model.md

```markdown
# PUB Publication adapters

Revision: 1

## Purpose

Describe publication abstractions and their shared interaction contract.

## Subject

A hypothetical publication library.

## Scope

Adapters, operations, and value/interaction contracts. Exclude runtime objects,
parameters, fields, expressions, bindings, and individual call sites.

## Membership criteria

Include abstractions needing independent references for adapter contracts and invocation.
```

## vocabulary.md

```markdown
# PUB Vocabulary

## Kind labels

## Decomposition keys
```

## Record groups

- [Implementation abstractions](language-implementations.md): PUB-python-publisher,
  PUB-clojure-publisher, PUB-js-publisher, and PUB-offline-publisher.
- [Contracts and operations](language-contracts.md): PUB-publish-contract,
  PUB-publish, PUB-encode, PUB-document, and PUB-receipt.

Each entity uses the same Definition, Boundary, Identity rationale sections. Labels
are optional and omitted here. Each relationship target is defined within PUB.

Python's class and methods, Clojure's record implementing protocol operations, and
JavaScript's map plus operating functions can each be one cohesive entity. Neither
source declarations nor a forced data/interaction split determine the boundary.
PUB-publish is independently modeled because invocation and input/output relations
need a stable reference; this is not a rule to extract every method.

PUB-publish-contract is independently useful because multiple adapters supply that
capability. Provides expresses the claim, not proof of conformance. It does not require
an interface label or a matching language declaration. PUB-offline-publisher is an
unrealised abstraction; no status field or existing code is required.

PUB-document and PUB-receipt describe value abstractions, not particular input/result
objects. Accepts/Returns do not create parameter or runtime nodes. Types, instances,
and representation remain distinct. No model node represents a local binding,
closure value, field, call site, or expression.
