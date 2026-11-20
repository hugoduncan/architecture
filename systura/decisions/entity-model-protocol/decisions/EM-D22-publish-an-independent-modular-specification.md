# EM-D22 Publish an Independent Modular Specification

Revision: 1

## Subject

Systura Entities specification structure and authority boundary.

## Alternatives

Require task/Decisions records to interpret the protocol; publish one large document;
publish a standalone entry point with small linked subject documents.

## Chosen alternative

Publish the specification at systura-entities-protocol.md with details under
systura-entities-protocol/, following the Decisions documentation pattern:

```text
systura-entities-protocol.md
systura-entities-protocol/
  model-boundary.md
  entity-semantics.md
  record-fields.md
  vocabulary.md
  relationships.md
  storage-and-indexes.md
  identifiers-and-references.md
  revisions-and-lifecycle.md
  retrieval-and-discovery.md
  maintenance.md
  validation.md
  examples/
```

The entry point supplies purpose, scope, authority, model/entity orientation, an
operation-to-document reading table, and implementation/compatibility limits.
Keep subject documents small and link to rules required for each operation.

Protocol documents govern protocol use. Decisions records explain requirements and
selected choices. Task artifacts retain design-process and verification evidence.
The systura/entities/ branch stores model data, not the specification.

State obligations directly and independently. Readers must not need EM-D records,
tasks 017/018, or Decisions implementation details to discover a rule. Keep rationale
and history in their existing locations rather than copying them into every page.
Preserve EM-D1 and EM-D3–EM-D21, including retained entity/relationship semantics
from task 017. Resolve editorial duplication without inventing semantics; surface
conflicts or missing governing rules for a separate decision.

## Rationale

The user adopted the publication approach after selecting the protocol design.
A modular standalone specification supports selective reading without a dependency
on the development process or the Decisions implementation.

## Consequences

The introduced documentation components are the entry point, subject pages, and
examples, with the authority boundaries stated above. This decision selects their
structure; it does not create the published specification or an Entities store.

Publication means writing specification documents into this repository, not adding
a separate model-publication operation. No parser, CLI, viewer, or generator support
is implied. Update entry points to claim publication only after documents exist.

Provide standalone positive, negative, language-independent, model-boundary, and
lifecycle examples. Review acceptance/requirement coverage with evidence distinct
from structural checks and unresolved findings. Defer task closure and affirmative
Addresses review until after specification review. Concrete cross-protocol citation
embedding remains outside this publication pass.

## Relationships

- Addresses: [EM-R1 — Keep Entity Models Language Independent and Bounded](../requirements/EM-R1-keep-entity-models-language-independent-and-bounded.md)
- Addresses: [EM-R2 — Support Multiple Independently Bounded Models](../requirements/EM-R2-support-multiple-independently-bounded-models.md)
- Addresses: [EM-R3 — Preserve Independent Model Lifecycle and References](../requirements/EM-R3-preserve-independent-model-lifecycle-and-references.md)
