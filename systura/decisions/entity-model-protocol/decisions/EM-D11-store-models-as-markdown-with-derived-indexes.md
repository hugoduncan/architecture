# EM-D11 Store Models as Markdown with Derived Indexes

Revision: 1

## Subject

Systura Entities storage layout, content authority, and lifecycle placement.

## Alternatives

Use separate Markdown definitions with derived TSV indexes; store each model in one
large file; store duplicate revision snapshots or share authoritative vocabulary.

## Chosen alternative

Store Entities data under `systura/entities/`, independently of Decisions data.
Use this layout:

```text
systura/entities/
  models-index.tsv
  archived/
    models-index.tsv
  <model-directory>/
    model.md
    entities-index.tsv
    relationships-index.tsv
    vocabulary.md
    entities/
      <full-entity-id>.md
  archived/<model-directory>/
    model.md
    entities-index.tsv
    relationships-index.tsv
    vocabulary.md
    entities/
      <full-entity-id>.md
```

The model directory name is navigation, not identity. Renames and moves preserve
declared model/entity IDs. Store regular UTF-8 files; reject symlinks and paths that
escape the repository.

### Authoritative components

- **model.md:** model header with ID, name, revision, purpose, subject, scope, and
  membership criteria.
- **entities/<full-entity-id>.md:** one entity definition per file, with its source-owned
  outgoing links. File names use the full entity ID.
- **vocabulary.md:** model-local meanings for kind labels and decomposition keys.

The header, entities, links, and vocabulary remain one whole-model revision unit.
Separate files do not create independent entity revisions. No shared mutable
vocabulary or duplicate revision snapshot store is introduced.

### Derived components

- **models-index.tsv:** discovery of models and their header paths, separated into
  active and retired catalogs by placement.
- **entities-index.tsv:** discovery of entity definitions within one model.
- **relationships-index.tsv:** discovery of authored links within one model.

Indexes must agree with authoritative content. Rebuilding them does not itself
change model meaning or allocate a revision. Indexes are derived, not competing
sources of model assertions.

### Lifecycle and history

Active model directories are directly under `systura/entities/`; retired directories
are under `systura/entities/archived/`. Location determines active/retired state; do
not duplicate it in an editable status field. Active means only not retired.

Retirement moves the whole model directory and its model-catalog entry and advances
the model revision under EM-D7. Restoration reverses that placement under continuing
IDs, with its own revision advance and separate commit. An ID must not have competing
active and retired definitions in one valid collection. No per-entity archive is
introduced.

Retired models remain editable. Git, not archive placement, preserves exact historical
occurrences. Historical reads use each commit's own catalogs and paths. Decisions
catalogs do not discover or own Entities records; Decisions records about Entities
remain under `systura/decisions/`.

## Rationale

The user adopted the proposed Decisions-style Markdown and derived-index layout.
Separate definitions support selective reading without changing whole-model revision
semantics. Whole-directory retirement follows model lifecycle and keeps vocabulary
and links with their model.

## Consequences

The selected components are the model header, entity definition files, local
vocabulary, and three derived catalog roles. Their authority and lifecycle boundaries
are specified here; no software component or Entities store is implemented.

EM-D12 separately selects exact TSV columns and encoding. Markdown fields, authored
link grammar, remaining identifier/path rules,
and repository identifier encoding remain separate record-syntax work. Discovery,
maintenance, validation operations, standalone publication, and cross-protocol
integration remain incomplete. This choice does not imply complete requirement
satisfaction or reviewed Addresses relationships.

## Relationships

- Addresses: [EM-R2 — Support Multiple Independently Bounded Models](../requirements/EM-R2-support-multiple-independently-bounded-models.md)
- Addresses: [EM-R3 — Preserve Independent Model Lifecycle and References](../requirements/EM-R3-preserve-independent-model-lifecycle-and-references.md)
