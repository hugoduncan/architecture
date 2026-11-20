# Selected maintenance operations

EM-D20 uses Decisions-style preview/apply with whole-model revisions and bare-ID
links. These names describe logical operations, not CLI syntax.

| Operation | Behavior |
| --- | --- |
| Change display name | Update model/entity name and catalog entry; preserve IDs; no automatic file/directory rename |
| Move model | Move whole directory within current lifecycle location; update paths; preserve IDs/meaning |
| Retire / restore | Whole-directory/catalog transition with selected revision advance; preserve IDs/citations |
| Reindex | Derive catalogs from definitions; no definition edits, membership choice, or revision allocation |

## Preview and semantic boundary

Preview is read-only and supplies changed-file lists and diffs. Apply needs explicit
authorization. No staging, committing, unrelated-edit disposal, or overwriting move
destinations. Validate proposed results; use structured results and explicit errors.
Applied edits remain pending until committed. Retirement/restoration need separate
commits under existing lifecycle rules.

Names and non-lifecycle moves may retain revisions after non-materiality review.
Changed interpretation is not a navigation-only edit. Lifecycle transitions always
advance the model revision. Materiality, identity continuity, replacement, and replica
reconciliation remain explicit judgments. ID renaming, transferring entities between
models, and model merging are not ordinary maintenance. Entity display-name changes
do not rename full-ID filenames.

## Reindex and navigation

Reject duplicate IDs, invalid definitions, unresolved endpoints, and unknown relations.
Missing formerly indexed entities require reviewed membership removal or a located
move; missing formerly indexed models are reported, not silently dropped. Reindex
can record reviewed membership changes but cannot supply their materiality judgment
or revision advance. Reads never reindex automatically.

Bare-ID links do not change on display-name/directory edits. Bounded navigation
repair handles supported affected relative Markdown links, including retired sources,
while preserving logical IDs, revisions, exact commits, and external citation meaning.
Reject affected syntax that cannot be safely transformed. Previews identify scope and
unresolved external consumers, not universal external repair. Catalog-only reindex
is separate from navigation edits and never redirects logical references.

Implementations select coordination and interruption handling. No lock/transaction
scheme is mandated; partial moves and inconsistent catalogs are not valid completed
results. EM-D21 selects validation categories; EM-D22 selects the now-published standalone specification. No tooling is implemented.
See [maintenance cases](../model-boundary-examples/maintenance.md).
