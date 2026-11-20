# Systura Entities

Systura Entities describes independently maintained, purpose-bounded entity models.
Several models can describe the same subject without forced agreement or shared
lifecycle. Models define cohesive abstractions, local relationships, and local
vocabulary, whether or not code exists. This is a standalone protocol specification;
no Decisions runtime, task artifacts, extractor, or generator is required to use it.

## Authority and scope

This entry and its linked subject documents specify protocol rules. Model headers,
entity definitions, and vocabulary are authoritative model content; catalogs are
derived. Examples illustrate rules, not additional obligations or realised systems.
Development requirements/choices and task evidence are separate from this specification.

Systura is the protocol family, not a third governing protocol. Systura Decisions
records requirements, decisions, qualities, and reasoning. Entities has independent
identity and lifecycle. Equal names across protocols establish no implicit linkage.
Retiring a model does not retire an independent consumer or change a retained citation.
Concrete embedding of Entities citations in Decisions records remains separate work.

Store model data under `systura/entities/`; this specification lives under
`systura-entities-protocol/`. Protocol documentation is not model data. A model ID
names a continuing model. Whole-model revisions preserve material meaning; full
retained Git commits additionally select exact occurrences. Entities and vocabulary
have no independent revisions. Authorised Git commits record model changes; there
is no separate model-publication operation.

## Read what the operation needs

| Purpose/operation | Required detail |
| --- | --- |
| Choose model purpose, scope, identity | [Model boundary](systura-entities-protocol/model-boundary.md) |
| Choose entity granularity and meaning | [Entity semantics](systura-entities-protocol/entity-semantics.md) |
| Author model/entity definitions | [Fields](systura-entities-protocol/record-fields.md), [semantics](systura-entities-protocol/entity-semantics.md) |
| Define labels/decompositions | [Vocabulary](systura-entities-protocol/vocabulary.md) |
| Author or interpret links | [Relationships](systura-entities-protocol/relationships.md), [vocabulary](systura-entities-protocol/vocabulary.md) |
| Store records and derive catalogs | [Storage/indexes](systura-entities-protocol/storage-and-indexes.md), [paths](systura-entities-protocol/identifiers-and-references.md) |
| Cite a model/entity or external repository | [Identifiers/references](systura-entities-protocol/identifiers-and-references.md), [retrieval](systura-entities-protocol/retrieval-and-discovery.md) |
| Classify change, allocate revision, retire/restore, reconcile replicas | [Revisions/lifecycle](systura-entities-protocol/revisions-and-lifecycle.md) |
| Discover or retrieve retained content | [Retrieval/discovery](systura-entities-protocol/retrieval-and-discovery.md) |
| Rename/move/reindex or repair navigation | [Maintenance](systura-entities-protocol/maintenance.md), [revisions](systura-entities-protocol/revisions-and-lifecycle.md) |
| Check structure, change/history, or meaning | [Validation](systura-entities-protocol/validation.md) |
| Work through illustrations | [Examples](systura-entities-protocol/examples/INDEX.md) |

Follow referenced rules when applicable; selective reading does not make them optional.
IDs and names must be known; substantive partial definitions may retain explicit
questions. Structural validity is not semantic adequacy, approval, implementation,
or requirement satisfaction.

## Compatibility and implementation limits

No existing Decisions CLI/viewer is claimed to support Entities storage or operations.
The operation names describe contracts, not an implemented command interface. No
Entities store, parser, generator, viewer, or automated semantic-equivalence proof is
provided by publication of this document. Protocol changes must not be inferred from
what an implementation happens to accept.

The initial relationship set is closed. No cross-model structural links, shared
authoritative entity definitions, automatic correspondence, runtime inventory,
assertion-status system, or realisation tracking is introduced. Source locators do
not authorize filesystem or network access. Implementations choose coordination and
interruption mechanisms, but partial invalid results are not successful operations.

Publication review can identify unresolved governing questions. This specification
does not silently answer them through examples or tooling behavior. Its publication
alone does not establish complete requirement satisfaction or close development work.
