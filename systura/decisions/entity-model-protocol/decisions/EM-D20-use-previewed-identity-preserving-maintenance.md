# EM-D20 Use Previewed Identity-preserving Maintenance

Revision: 1

## Subject

Name, path, lifecycle, index, and navigation maintenance for Systura Entities.

## Alternatives

Use preview/apply operations with explicit semantic review; silently repair during
reads; infer identity, materiality, membership removal, or replacement from file changes.

## Chosen alternative

Use the Decisions preview/apply pattern, adapted to whole-model revisions and bare-ID
entity links. These are logical operations, not selected CLI names:

| Operation | Behavior |
| --- | --- |
| Change display name | Update a model/entity name and derived catalog entry; preserve IDs; do not automatically rename directories or entity files |
| Move model | Move the whole directory within its current lifecycle location and update catalog paths; preserve model/entity IDs and meaning |
| Retire / restore model | Apply whole-directory and catalog transitions with the selected model revision advances; preserve continuing IDs and retained citations |
| Reindex | Derive model, entity, and relationship catalogs from authoritative records; do not change definitions, choose membership, or allocate revisions |

### Preview and apply

Default to read-only preview with a changed-file list and diffs. Require explicit
apply authorization before writes. Do not stage, commit, discard unrelated edits,
or overwrite existing move destinations. Validate the proposed result before
reporting a valid completed change. Use structured results and explicit errors under
the existing conventions. Successful applied edits remain pending until committed;
retirement and restoration still require separate commits.

### Identity and revision

Name changes and non-lifecycle moves may retain the model revision only after
non-materiality review. A name change that changes interpretation is not merely
navigation repair. Retirement/restoration always advance the model revision under
the selected allocation rules. Materiality, continuity, replacements, and replica
reconciliation require explicit review rather than automatic maintenance judgments.

Entity-ID renaming, entity transfer between models, and model merging are not ordinary
name/path maintenance. Entity filenames remain <full-entity-id>.md, so display-name
changes do not rename them.

### Reindex safety

Reject duplicate identities, invalid definitions, unresolved endpoints, and unsupported
relation tokens. Do not treat missing content as an instruction to delete it.
A formerly indexed missing entity requires explicitly reviewed membership removal
or a located move, not silent omission. A formerly indexed missing model must be
reported rather than silently dropped.

Reindex may record an already reviewed membership change but cannot supply its
materiality judgment or revision advance. It changes only derived catalogs. Reads
still fail on stale indexes and never invoke reindex automatically.

### Navigation versus logical references

Bare-ID relationship headings do not change when names or directories change.
For ordinary Markdown navigation, use bounded repair of supported relative links
affected by a move, including links in retired models. Preserve logical IDs, revision
numbers, exact commit components, and external citation meaning.

Reject affected syntax that an implementation cannot safely transform rather than
guessing. Identify repair scope and unresolved external consumers in the preview;
do not claim every external link is repaired. Navigation repair is distinct from
the catalog-only reindex operation and must not redirect logical references.

### Implementation boundary

Specify valid outcomes, not locking or transaction designs. Implementations choose
coordination and interrupted-operation handling. A partial move or inconsistent
catalog is not a valid completed operation. These rules do not authorize silent
semantic changes, citation substitution, or automatic reconciliation.

## Rationale

The user adopted Decisions-style preview/apply maintenance while retaining whole-model
revision and lifecycle rules. Explicit review separates semantic changes from mechanical
navigation/catalog work. Missing records must not disappear through reconstruction.

## Consequences

Maintenance can repair declared names, paths, and derived metadata without changing
logical targets. Applied work remains pending; separate authorized Git recording is
still required. External consumers and unsupported navigation can require manual work.
No lock service, transaction journal, repair engine, parser, or store is implemented.

EM-D21 separately selects validation categories and evidence boundaries. Standalone
publication and concrete cross-protocol integration remain incomplete. Requirement satisfaction and Addresses
review remain separate.

## Relationships

- Addresses: [EM-R2 — Support Multiple Independently Bounded Models](../requirements/EM-R2-support-multiple-independently-bounded-models.md)
- Addresses: [EM-R3 — Preserve Independent Model Lifecycle and References](../requirements/EM-R3-preserve-independent-model-lifecycle-and-references.md)
