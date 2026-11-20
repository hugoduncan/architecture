# Selected index format

EM-D12 selects UTF-8 TSV, without header rows, derived from authoritative records.

| Index | Columns, in order |
| --- | --- |
| Active and retired models-index.tsv | model-id, name, path |
| Per-model entities-index.tsv | entity-id, name, path |
| Per-model relationships-index.tsv | source-id, relation, target-id, decomposition-key |

Paths are repository-root-relative: model paths identify model.md; entity paths
identify definition files. Names and paths must match authoritative records. Do not
add revision, lifecycle, purpose, or labels to these indexes. Read revision/purpose
from model headers, lifecycle from placement, and labels from entity definitions.

## Encoding and identity

- Use literal tabs, with exactly the specified number of fields.
- All fields are nonempty except the fourth field of non-part-of relationships.
  That field is empty but present: a tab precedes the row's newline. For part-of,
  the field must contain a declared decomposition key.
- No tabs or line breaks in field values; no quoting or escape convention.
- Sort by the field tuple lexicographically, with case-sensitive comparison.
- Empty indexes contain no rows.
- Require one model entry per model ID across active and retired catalogs, and one
  entity entry per entity ID in its owning model.
- Require one relationship row per source/type/target identity, plus key for part-of.
- Relation tokens are part-of, uses, provides, calls, accepts, and returns.
- Both endpoints belong to the containing model. Matching prefixes do not establish
  membership. Conditions and descriptions remain in source definitions, not indexes.

## Validation

Do not accept missing, stale, duplicate, or inconsistent indexes as valid catalogs.
Rebuild rows from definitions without inventing entities, links, or semantic judgments.
A rebuild does not itself allocate a material revision. Validate historical indexes
against definitions in the same commit, never today's paths.

EM-D13 separately selects model/entity fields. EM-D15 selects authored links, EM-D16 selects identifier/path grammar, and EM-D17
selects external context. EM-D19–EM-D21 select discovery, maintenance, and validation. No store or parser is implemented. See [index cases](../model-boundary-examples/indexes.md).
