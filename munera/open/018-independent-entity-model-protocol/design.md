# Systura Entities protocol

## Intent

Define Systura Entities for bounded, language-independent entity models.
Several models can describe the same system from different purposes or methods,
such as FCA-derived grouping and KAOS-derived analysis. One Systura Decisions
structure can refer to multiple models without owning their definitions or lifecycle.

This task replaces the scope of closed [task 017](../../closed/017-systura-entity-definitions-and-links/design.md),
not its contents. That task's artifacts remain historical design inputs. Systura is the family; the existing protocol is Systura Decisions.
The subject remains `entity-model-protocol`. Task 020 moves its Decisions
development records to `systura/decisions/entity-model-protocol/`; this does not
select or implement Entities storage.

## Requirements and authority

The independent development description is under
[systura/decisions/entity-model-protocol](../../../systura/decisions/entity-model-protocol/INDEX.md):

- EM-R1: language-independent, cohesive abstractions with bounded code granularity.
- EM-R2: multiple independently bounded models, including competing interpretations.
- EM-R3: lifecycle independent of decision models, with retained references that
  cannot silently change their meaning.

Storing requirements in Systura Decisions does not make Entities its extension.
The published protocol must be usable without Systura Decisions or task
artifacts. Keep development rationale separate and review agreement with protocol
rules. Selective retrieval and maintenance cost remain design concerns, not
measured benefits.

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
  model context. Detailed local-token grammar remains open.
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

Use numbered whole-model material revisions, following the Systura Decisions
pattern. Review the model header, entity definitions, source-owned links, and local
vocabulary together. Entities have no independent revisions. A model ID and revision
identify materially unchanged model meaning, not byte-identical content.

Material changes to a continuing model advance its revision. Non-material wording,
navigation, or metadata changes may retain it after review. Changes that invalidate
continuing model identity require a new model under the boundary rules above.
Detailed materiality cases remain to be specified; structural checks and byte
comparisons cannot supply that judgment.

Numbers are positive decimal integers without leading zeroes, starting at 1.
Allocate the next unused number above all retained allocations for that model after
materiality review; gaps are harmless. Never reuse a number for materially different
meaning. Different models have independent sequences. The current model declaration,
not the largest historical number, selects the current revision.

Working and staged differences from HEAD are pending, even with an unchanged
revision number. New uncommitted models have no committed reference. Authorized
Git commits record changes; no separate publication operation is introduced.

A model revision can have several retained exact occurrences. Return those with
commit provenance rather than guess one exact state. Exact retrieval additionally
requires a full retained, reachable Git commit ID and matching model ID/revision.
An entity citation also identifies its full entity ID within that occurrence.
Resolve historical links and vocabulary there, not against current content or paths.
Keep required history reachable. Report unavailable content or mismatches; never
substitute HEAD, another revision, or another model.

Review independent allocations before integration. Materially conflicting allocations
must be reported, not silently selected, merged, or renumbered. Non-material text
differences alone are not allocation conflicts. Equal numbers prove neither byte
equality nor completed semantic review.

These rules use the Decisions pattern without requiring Decisions tools, pins,
review ledgers, or lifecycle transitions. Detailed materiality examples, retirement,
replica reconciliation, reference syntax, and storage remain open.

## Entity content and links

The [carry-forward review](carry-forward-review.md) explicitly retains task 017's
cohesive entity definition, one common record, optional overlapping labels, useful
partial definitions, six relationship meanings, and source-owned links. These apply
inside each model. Data and operations need not be split; extraction stops at
functions and abstractions defining data, operations, or both. Link identity is
model-scoped source/type/target, plus decomposition key for Part of.

Detailed fields for model storage, versions, and provenance remain separate from
the settled logical content. Do not invent automatic equivalence across models.

## Out of scope

- Entity-to-decision links, cross-model correspondence and automatic reconciliation.
- FCA/KAOS generators, method completeness, syntax/runtime metamodels, or extraction tools.
- Viewer/CLI implementation, broad migration, realisation tracking, and assertion-status systems.
- Directory, identifier, command, or tool renames from the public naming change.

Cross-protocol citation safety is required, but its concrete mechanism is deferred
until model versioning is specified. No existing tools claim support.

## Acceptance

- Specify the standalone protocol without requiring Systura Decisions implementation details.
- Describe FCA-derived and KAOS-derived alternatives for one subject with distinct
  semantic model IDs and shared local suffixes, with distinct full entity IDs
  visible in side-by-side comparisons and authored link targets.
- Demonstrate two decomposition keys within one model without creating two models.
- Check rename/move versus independent alternative, ambiguous duplicate model copies,
  out-of-model link targets, and no equivalence inferred from names or code locations.
- Apply common entity records to class/method, record/protocol, and map/functions
  examples; retain useful behavior without below-function entities.
- Show independent model changes/retirement without retiring decisions or silently
  changing retained citations. Record unavailable historical content explicitly.
- Specify structural and semantic checks, indexes, glossary scope, maintenance,
  revision/lifecycle rules, and compatibility limits before claiming completion.

## Remaining decisions

Detailed model materiality and retirement semantics; replica reconciliation and
historical retrieval operations; revision-reference syntax; storage/index/glossary
layout; record grammar; independent replica/conflict behavior; relationship extensions;
validation operations; and future cross-protocol reference integration. These do
not reopen the selected model boundary or prefixed identity scheme.

## Proposed storage location

The family-directory discussion proposes `systura/entities/` alongside
`systura/decisions/`. This is a location candidate only. Select it with the storage
and record-format design; no Entities directory, format, index, or runtime support
is implemented by task 020. The protocols retain independent identity, authority,
and lifecycle. Decisions records about Entities stay in the Decisions branch.
