# Model boundary and identity

A model is an independently maintained set of entity definitions, source-owned
outgoing links, and local vocabulary under one declared modeling purpose and boundary.
Several models may describe the same subject, including competing interpretations.
Neither disagreement nor overlapping names requires merging or equivalence.

The model header declares known ID, name, purpose, subject, scope, and membership
criteria. Subject is what is described, not the model. Scope states inclusions,
exclusions, and abstraction limits. Membership criteria explain why entities belong.
Open details must not leave identity or membership uninterpretable.

A method such as FCA or KAOS is descriptive origin, not identity or a requirement to
generate every method-specific concept. An external dependency may be in model scope
without being a constituent of the system. Membership is not Part of. Multiple
composition views can coexist within one model through decomposition keys; they are
not independently evolving model alternatives.

## Identity

Allocate a short semantic model ID unique across the managed collection, including
retained models. Never reassign it. Entity IDs are full `<model-id>-<local-id>` values;
local suffixes are unique within the model and never reassigned. Store full IDs in
definitions and link targets. See [token grammar](identifiers-and-references.md).
Uniqueness is collection-wide, not worldwide. Check collisions when combining
independent collections; report conflicts rather than silently merging or rewriting
references.

Names, paths, methods, source locators, and content hashes do not establish identity.
A semantic mnemonic can remain unchanged after a display-name or method change.
Equal names in another protocol establish no implicit identity, containment, or link.
No authoritative entity record is shared across models initially.

Links, labels, and decomposition keys resolve within their owning model occurrence.
A full target prefix is not permission to cross models. Matching suffixes or source
locations do not prove equivalence. Missing local targets cannot resolve elsewhere.

## Continuity

Rename/move and replicas preserve continuing identity. An independently maintained
alternative needs a new model ID. A changed purpose, subject, or boundary that makes
continuing identity misleading requires a new model. Ordinary refinements do not
automatically require a new ID. A generation-method change alone decides neither
identity nor materiality; review the resulting assertions and match identities explicitly.

Refining an entity can preserve its ID; replacing it with a different abstraction
requires a new entity ID. Never repurpose an ID. The model ID identifies a continuing
model, not an exact state. Review [revisions and replicas](revisions-and-lifecycle.md)
before integration. Conflicting copies must not be selected by path order or treated
as independent models under the same ID.
