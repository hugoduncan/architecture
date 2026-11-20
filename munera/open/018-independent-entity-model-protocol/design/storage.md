# Selected storage layout

EM-D11 selects Markdown definitions and derived TSV indexes under `systura/entities/`.
This is a design, not an implemented store.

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

## Authority

- `model.md` declares ID, name, revision, purpose, subject, scope, and membership
  criteria. Directory names are navigation, not model identity.
- Each `entities/<full-entity-id>.md` holds one authoritative entity definition and
  its outgoing links. Renames/moves do not change the declared identity.
- `vocabulary.md` holds authoritative model-local kind-label and decomposition-key
  meanings. No shared mutable vocabulary is introduced.
- `models-index.tsv` provides derived discovery of models and header paths, with
  separate active and retired catalogs.
- `entities-index.tsv` and `relationships-index.tsv` provide derived discovery of
  entities and authored links within each model.

Indexes must agree with authoritative content. Rebuilding them does not itself
change meaning or allocate a revision. The header, entities, links, and vocabulary
remain one revision unit despite separate files.

## Lifecycle and boundaries

Location determines active/retired state; do not duplicate it in an editable status
field. Retire by moving the whole directory and its model-catalog entry to archived
placement, with EM-D7's revision advance. Restore by reversing placement under
continuing IDs, with another revision advance and separate commit. An ID cannot have
competing active and retired definitions in one valid collection.

Retired models remain editable. Git preserves exact historical occurrences; the
archive directory is not an immutable snapshot. Historical reads use each commit's
own catalogs and paths. There is no per-entity archive or duplicate snapshot store.

Decisions catalogs do not own or discover Entities records. Development records about
Entities stay in the Decisions branch. Use regular UTF-8 files; reject symlinks and
paths that escape the repository.

[EM-D12](indexes.md) selects exact TSV columns and encoding;
[EM-D13](record-fields.md) selects model/entity fields; [EM-D14](vocabulary.md) selects
vocabulary entries; EM-D15 selects relationship entries. EM-D16 selects key/local-ID/path rules.
EM-D17 selects external repository context with consumer-selected packaging. No store or tool support is created.

See [storage cases](../model-boundary-examples/storage.md).
