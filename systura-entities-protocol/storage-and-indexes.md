# Storage and indexes

Store model data under systura/entities/, separate from Decisions data and protocol
documentation. Use regular UTF-8 files, with no symlinks in any managed component.
Follow [path rules](identifiers-and-references.md).

```text
systura/entities/
  models-index.tsv
  archived/
    models-index.tsv
  <model-directory>/
    model.md
    vocabulary.md
    entities-index.tsv
    relationships-index.tsv
    entities/
      <full-entity-id>.md
  archived/<model-directory>/
    model.md
    vocabulary.md
    entities-index.tsv
    relationships-index.tsv
    entities/
      <full-entity-id>.md
```

Model directory names are navigation, not identity. Active model directories are
direct children of the root; retired ones are below archived/. Location alone
determines lifecycle state. No duplicate editable status field or entity archive.
Retirement/restoration moves whole directories and model catalog entries under
[lifecycle rules](revisions-and-lifecycle.md); reject competing active/retired IDs.
Retired records remain editable; Git, not archived placement, retains exact history.

## Authority

model.md supplies the model header. Each entity file supplies one definition and
its outgoing assertions. vocabulary.md supplies local kind-label/decomposition
meanings. Together these form one whole-model revision unit; separate files do not
create independent entity revisions. No shared mutable vocabulary or duplicate
snapshot store. Definitions govern; indexes are derived discovery, not competing
sources. Decisions catalogs do not discover or own this data branch.

## Catalog encoding

Use headerless UTF-8 TSV with these exact columns in order:

| Index | Columns |
| --- | --- |
| Active/retired models-index.tsv | model-id, name, path |
| Per-model entities-index.tsv | entity-id, name, path |
| Per-model relationships-index.tsv | source-id, relation, target-id, decomposition-key |

Paths are repository-root-relative: model paths identify model.md; entity paths
identify definition files. Names/paths agree with definitions. Do not duplicate
revision, lifecycle, purpose, or labels: read those from header, placement, or entity.

Separate fields with literal tabs. No quoting/escape convention and no tabs/line
breaks in values. Exactly the specified field count is required. Fields are nonempty
except non-part-of relationship keys: the fourth field must be empty but present,
so the row ends with a tab before its newline. Part-of rows need a declared nonempty
key. Empty indexes contain no rows. Sort lexicographically by field tuple using
case-sensitive comparison.

Require one model entry per ID across active/retired catalogs, one entity entry per
ID in its model, and one relationship row per link identity. Relation tokens are
part-of, uses, provides, calls, accepts, returns. Both endpoints are actual members
of the model; prefix agreement alone cannot prove this. Scope/condition prose stays
in source definitions; index rows are not complete interpretation.

Reject missing, stale, duplicate, or inconsistent catalogs. Rebuild from authoritative
records without inventing entities, assertions, or judgments. Rebuild alone does not
allocate a material revision. [Maintenance](maintenance.md) preserves missing-record
safety; reads never silently rebuild. Historical validation uses catalogs and
definitions from the same commit, not today's paths.
