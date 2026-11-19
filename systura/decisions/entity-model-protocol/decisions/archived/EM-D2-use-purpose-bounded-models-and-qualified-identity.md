# EM-D2 Use Purpose-bounded Models and Qualified Identity

Revision: 2

## Subject

Logical model boundary, identifiers, and model-local interpretation.

## Alternatives

Path/repository identity; method-derived names; global shared entities; allocated model UUIDs with local entity IDs.

## Chosen alternative

A model is an independently maintained set of entity definitions, source-owned
links, and local vocabulary under one declared purpose and boundary. Require known
model ID, name, purpose, subject, scope, and membership criteria. Scope states
inclusions/exclusions and abstraction limits. Open details must not make identity
or membership uninterpretable. Method/origin is descriptive information, not identity.

Allocate a model UUID in lowercase hyphenated form, never reassigned. Give entities
stable model-local IDs, never reassigned across retained lifecycle. Qualified
identity is `(model UUID, local entity ID)`; textual reference syntax and local
ID grammar remain open. Names, methods, content hashes, and paths are not identity.

Links initially resolve within their own model; share no authoritative entity
records across models. Label meanings and decomposition keys are model-local.
Check Part of cycles per model/key. Shared words or code locators imply no equivalence.

Rename/move and replicas of the same logical model preserve identity. An independently
maintained alternative gets a new model ID. Changes that invalidate continuing
purpose/subject/boundary require a new model; ordinary refinements may preserve it.
A method change alone does not determine identity. Report duplicate/conflicting
same-ID copies instead of silent selection or merging. Full replica reconciliation
and version rules remain separate design work; UUID is not an exact-state reference.

## Disposition

Retired after the user rejected UUIDs. EM-D3 replaces this choice with readable
semantic model IDs and full prefixed entity IDs. The former choice below remains
historical and is not current identity guidance.

## Rationale

The user authorized settling model boundary and identity after protocol separation. This separates alternatives, local names, storage locations, and exact versions without requiring language or method-specific identity.

## Consequences

Models can disagree without forced entity equivalence. UUIDs cost readability;
names provide navigation. No cross-model relation, correspondence, shared mutable
glossary authority, or generator matching algorithm is selected. Migration and
retained-reference rules still need explicit design. These are selected rules,
not claims of implementation or semantic validation.

## Relationships

- Addresses: [EM-R2 — Support Multiple Independently Bounded Models](../../requirements/EM-R2-support-multiple-independently-bounded-models.md)
- Addresses: [EM-R3 — Preserve Independent Model Lifecycle and References](../../requirements/EM-R3-preserve-independent-model-lifecycle-and-references.md)
