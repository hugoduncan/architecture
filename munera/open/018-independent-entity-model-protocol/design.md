# Systura Entities protocol

## Intent

Define Systura Entities for bounded, language-independent entity models.
Several models can describe the same system from different purposes or methods,
such as FCA-derived grouping and KAOS-derived analysis. One Systura Decisions
structure can refer to multiple models without owning their definitions or lifecycle.

This replaces the scope of closed [task 017](../../closed/017-systura-entity-definitions-and-links/design.md),
not its contents. Decisions development records are under
`systura/decisions/entity-model-protocol/`; this is not Entities storage.

## Requirements and authority

The independent development description is under
[systura/decisions/entity-model-protocol](../../../systura/decisions/entity-model-protocol/INDEX.md):

- EM-R1: language-independent, cohesive abstractions with bounded code granularity.
- EM-R2: multiple independently bounded models, including competing interpretations.
- EM-R3: lifecycle independent of decision models, with retained references that
  cannot silently change their meaning.

The protocol must be usable without Decisions or task artifacts. Keep development
rationale separate. Retrieval and maintenance benefits remain unmeasured.

## Selected model boundary

A model is an independently maintained set of entity definitions, outgoing links,
and locally scoped vocabulary, interpreted under one declared modeling purpose
and boundary. Its header contains known ID, name, purpose, subject, scope, and
membership criteria. Scope states inclusions/exclusions and abstraction limits;
membership criteria explain why an entity belongs. Partial details may be explicit
questions but cannot leave identity or membership uninterpretable.

The subject is what is described; it is not the model. A method such as FCA or KAOS
is descriptive origin information, not model identity or a requirement to generate
all method-specific concepts. A model can describe external dependencies within its
scope without making them constituents of the system. Decomposition keys describe
composition views within a model, not separate independently evolving alternatives.

A new purpose, subject, or boundary that would make existing identities misleading
requires a new model. Refinements that preserve the model's continuing meaning can
remain changes to that model. Independently maintained alternatives receive new IDs;
changing the generation method alone does not decide identity.

## Selected identity and isolation

- Model ID: a short, semantic identifier such as `SYSFCA`, unique across the
  managed model collection, including retained models. Never reassign it. Use
  uppercase letters/digits, starting with a letter, so the prefix boundary is clear.
- Canonical entity ID: `<model-id>-<local-id>`, for example `SYSFCA-publication`.
  Local suffixes are unique within their model and never reassigned. Store and
  reference the full prefixed ID, including link targets; do not rely on implicit
  model context. EM-D16 specifies local-token grammar.
- Model IDs identify models independently of names, paths, and current methods.
  A semantic mnemonic does not require changing ID when descriptive wording or
  method changes. Renaming a display name is not changing an identifier.
- All entity IDs are unique across the managed collection because model prefixes
  are unique. Bringing independent collections together requires collision checks;
  no worldwide uniqueness is claimed. Report conflicting model/entity IDs and
  require explicit resolution, never merge or rewrite references silently.
- Links still resolve only within their owning model. A different prefix is not
  permission for cross-model links. Shared local suffixes, names, or source locators
  prove no equivalence; no shared authoritative entity records initially.
- Label meanings and decomposition keys resolve within the owning model. Shared
  wording may be reused explicitly, but an external mutable glossary must not
  silently change a model's meaning. Part of cycles are checked per model/key.
- Moving or renaming a model preserves identity. A replica of the same logical
  model retains its ID and must not be mistaken for a second independent model.
  Creating an independent alternative allocates a new ID. Duplicate/conflicting
  copies must be reported, not silently merged or selected by path order.

A model ID identifies a continuing model, not an exact version.

## Selected material revision model

Use numbered whole-model material revisions, with Decisions-style pending state
and retained Git occurrences for exact content. Entities have no independent
revisions. [Material revision rules](material-revision-rules.md) specify allocation,
retrieval, identity continuity, and the adopted EM-D6 classification: changed
assertions require a new revision; changed identity requires a new ID; changed
expression alone may retain the revision after review.

## Selected lifecycle

[EM-D7 lifecycle rules](design/lifecycle.md) select whole-model retirement/restoration
with revision advances and no independent entity retirement.

## Selected retrieval

[EM-D8 retrieval rules](design/retrieval.md) match Decisions mechanics at whole-model
scope, including explicit failures for incomplete history.

## Selected reconciliation

[EM-D9 replica rules](design/reconciliation.md) require explicit review and stop on
identity or material allocation conflicts.

## Selected references

[EM-D10 reference rules](design/references.md) use ID-at-model-revision citations
with separate exact-commit context. Model-local links remain bare full entity IDs.

## Selected storage

[EM-D11 storage rules](design/storage.md) select Markdown definitions and derived
TSV indexes under `systura/entities/`, with whole-directory retirement.

## Selected indexes

[EM-D12 index rules](design/indexes.md) select fixed-column UTF-8 TSV catalogs
without headers, with a fourth decomposition-key field on relationship rows.

## Selected record fields

[EM-D13 field rules](design/record-fields.md) select fixed model/entity headings,
required prose sections, optional metadata, and explicit partial-definition rules.

## Selected vocabulary

[EM-D14 vocabulary rules](design/vocabulary.md) use separate model-local kind-label
and decomposition-key sections, with substantive definitions and typed resolution.

## Selected relationships

[EM-D15 relationship rules](design/relationships.md) use typed level-three headings
with bare targets and optional substantive scope/condition prose.

## Selected identifiers and paths

[EM-D16 token/path rules](design/identifiers-and-paths.md) select ASCII IDs/keys and
exact managed paths without silent normalization.

## Selected external citations

[EM-D17 context rules](design/external-citations.md) require explicit repository
context outside the repository, without prescribing serialization or access policy.

## Relationship boundary

[EM-D18](design/relationship-boundary.md) closes the initial six-type set. Unknown
relations fail validation; unsupported needs remain explicit prose, not extra edges.

## Selected discovery

[EM-D19 discovery rules](design/discovery.md) select scoped read-only operations
with explicit state, literal search, and no silent catalog repair.

## Entity content and links

See [retained entity and link semantics](design/entity-content.md).

## Out of scope

- Entity-to-decision links, cross-model correspondence and automatic reconciliation.
- FCA/KAOS generators, method completeness, syntax/runtime metamodels, or extraction tools.
- Viewer/CLI implementation, broad migration, realisation tracking, and assertion-status systems.
- Directory, identifier, command, or tool renames from the public naming change.

Cross-protocol citation safety is required, but its concrete mechanism is deferred
until model versioning is specified. No existing tools claim support.

## Acceptance

See [completion criteria](design/acceptance.md).

## Remaining decisions

See [remaining record and operation choices](design/remaining-decisions.md).
