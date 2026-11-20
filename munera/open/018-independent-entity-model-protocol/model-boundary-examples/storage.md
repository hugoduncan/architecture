# Adopted storage cases

These are design checks for EM-D11, not implemented store operations.

- An active SYSFCA model uses `systura/entities/viewer-concepts/model.md`, with its
  entity files, vocabulary, and derived indexes beside it. The directory name is
  descriptive; the header declares SYSFCA identity and the whole-model revision.
- Renaming `viewer-concepts` preserves declared model/entity IDs. Repair catalog
  paths; historical reads still use each commit's own paths.
- Retirement moves the whole directory to `systura/entities/archived/viewer-concepts/`
  and its model-catalog entry to `systura/entities/archived/models-index.tsv`. Apply
  the model revision advance. Restoration reverses placement with another advance
  and a separate commit. Do not retain competing active and retired definitions.
- A retired model receives a reviewed editorial correction. Archive placement does
  not freeze its content; earlier exact occurrences remain in retained Git history.
- An entity definition's outgoing links are authoritative. A derived relationship
  row cannot add a link that the source definition does not assert.
- A kind-label meaning changes in `vocabulary.md`: review whole-model materiality.
  A derived index rebuild alone does not create a new material revision.
- Removing an entity does not move it into an entity archive. Follow whole-model
  membership and link rules, retaining earlier occurrences through Git.
- Decisions development records about Entities remain under `systura/decisions/`.
  Decisions catalog discovery must not consume the independent Entities branch.
- Reject symlinked definitions and paths escaping the repository. Exact filename,
  local-ID, TSV-column, and Markdown-field grammar remains separate work.
