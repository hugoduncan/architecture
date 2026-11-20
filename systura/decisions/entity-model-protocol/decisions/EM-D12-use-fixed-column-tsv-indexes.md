# EM-D12 Use Fixed-column TSV Indexes

Revision: 1

## Subject

Exact columns, encoding, and consistency rules for Systura Entities discovery indexes.

## Alternatives

Use fixed-column TSV indexes without headers; add header rows or escaped field
encoding; duplicate revision, lifecycle, purpose, and label metadata in catalogs.

## Chosen alternative

Use UTF-8 TSV with no header row. Derive indexes from authoritative model and entity
content under EM-D11. Use these columns, in this order:

| Index | Columns |
| --- | --- |
| Active and retired models-index.tsv | model-id, name, path |
| Per-model entities-index.tsv | entity-id, name, path |
| Per-model relationships-index.tsv | source-id, relation, target-id, decomposition-key |

All paths are repository-root-relative. A model path identifies its model.md; an
entity path identifies its definition file. Names and paths must match authoritative
records. Do not duplicate revision, lifecycle, purpose, or entity labels in indexes:
read revision/purpose from the model header, lifecycle from placement, and labels
from the entity definition.

### Encoding and ordering

Separate fields with literal tabs. Require exactly the stated number of fields.
Fields are nonempty except the decomposition-key field for non-part-of relations:
it must be empty but present, so the row ends with a tab before its newline. A
part-of row requires a nonempty declared decomposition key.

Do not permit tabs or line breaks within field values. Use no quoting or escape
convention. Sort rows lexicographically by their field tuple, using case-sensitive
comparison. Empty indexes contain no rows.

### Identity and relationships

Require one model entry per model ID across active and retired catalogs, one entity
entry per entity ID in its owning model, and one relationship row per selected link
identity: source/type/target, plus decomposition key for part-of.

Use relation tokens part-of, uses, provides, calls, accepts, and returns. Both endpoints
must belong to the containing model; a shared prefix alone does not prove membership.
Descriptions and conditions remain in source entity definitions. Relationship indexes
support discovery, not complete interpretation.

### Validation and rebuilding

A missing, stale, duplicate, or inconsistent index must not be accepted as a valid
catalog. Rebuilding derives rows from definitions; it must not invent entities,
links, or semantic judgments. Rebuilding does not itself allocate a material revision.
Historical validation uses indexes and definitions from the same commit, never
current paths substituted into historical content.

## Rationale

The user adopted the proposed index rules. Fixed-column TSV follows Decisions
conventions while model-local relationships need one extra field for decomposition
identity. Omitting redundant metadata keeps authority in definitions and lifecycle
placement rather than requiring competing catalog declarations.

## Consequences

Readers must preserve the empty fourth field on non-part-of rows. Different
Part of decomposition keys can distinguish otherwise equal source/type/target tuples.
Index validity is not semantic review or complete model interpretation.

This selects index columns and encoding only. EM-D13 selects model/entity fields.
Authored link syntax,
remaining identifier/path grammar, repository identifier encoding, operation details,
and cross-protocol integration remain open. No Entities store, parser, or tooling
implementation is introduced; Addresses links require separate review.

## Relationships

- Addresses: [EM-R2 — Support Multiple Independently Bounded Models](../requirements/EM-R2-support-multiple-independently-bounded-models.md)
- Addresses: [EM-R3 — Preserve Independent Model Lifecycle and References](../requirements/EM-R3-preserve-independent-model-lifecycle-and-references.md)
