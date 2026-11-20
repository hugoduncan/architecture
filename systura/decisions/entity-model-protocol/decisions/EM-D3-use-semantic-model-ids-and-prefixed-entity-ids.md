# EM-D3 Use Semantic Model IDs and Prefixed Entity IDs

Revision: 1

## Subject

Logical model boundary, identifiers, and model-local interpretation.

## Alternatives

Path/repository identity; method-derived names; global shared entities; allocated UUIDs with local entity IDs; short semantic model IDs with full prefixed entity IDs.

## Chosen alternative

A model is an independently maintained set of entity definitions, source-owned
links, and local vocabulary under one declared purpose and boundary. Require known
model ID, name, purpose, subject, scope, and membership criteria. Scope states
inclusions/exclusions and abstraction limits. Open details must not make identity
or membership uninterpretable. Method/origin is descriptive information, not identity.

Allocate a short semantic model ID such as SYSFCA, unique across the managed model
collection including retained models. Use uppercase letters/digits beginning with
a letter; never reassign an ID. Canonical entity IDs are `<model-id>-<local-id>`,
for example SYSFCA-publication. Local suffixes are unique within their model and
never reassigned. Store/reference full IDs in entity definitions and link targets,
not implicit model context. Detailed local suffix grammar remains open.

This provides global entity identity within the managed collection, not guaranteed
worldwide uniqueness. Check collisions when combining independent collections;
report conflicts and require explicit resolution, not silent merging or reference
rewrites. Model names, source locators, methods, and content hashes do not establish
identity. Semantic mnemonics can remain stable after name or method changes.

Links initially resolve within their own model; share no authoritative entity
records across models. Label meanings and decomposition keys are model-local.
Check Part of cycles per model/key. Shared words or code locators imply no equivalence.

Rename/move and replicas of the same logical model preserve identity. An independently
maintained alternative gets a new model ID. Changes that invalidate continuing
purpose/subject/boundary require a new model; ordinary refinements may preserve it.
A method change alone does not determine identity. Report duplicate/conflicting
same-ID copies instead of silent selection or merging. EM-D4–EM-D8 separately select revision, lifecycle, and retrieval rules; EM-D9
selects replica reconciliation. A semantic model ID is not an exact-state reference.

## Rationale

The user explicitly rejected UUIDs as unfriendly to human readers and selected
short semantic IDs with model-prefixed entity IDs. Full IDs reduce ambiguity when
comparing alternative models without requiring readers to recover model context.

## Consequences

Models can disagree without forced entity equivalence. Human allocation requires
collision checking and stable-ID discipline. A semantic ID is not a label that
must track every descriptive change. No cross-model link permission, correspondence,
shared mutable glossary authority, or automatic migration follows. Explicit model
prefixes do not expand the selected local-link boundary. Reference syntax remains separate design work. This is not implemented tooling.

## Relationships

- Addresses: [EM-R2 — Support Multiple Independently Bounded Models](../requirements/EM-R2-support-multiple-independently-bounded-models.md)
- Addresses: [EM-R3 — Preserve Independent Model Lifecycle and References](../requirements/EM-R3-preserve-independent-model-lifecycle-and-references.md)
- Replaces: [EM-D2 — Use Purpose-bounded Models and Qualified Identity](archived/EM-D2-use-purpose-bounded-models-and-qualified-identity.md)
