# Adopted index cases

These are design cases for EM-D12, not implemented parser tests. In the examples,
` | ` shows column boundaries; real files use literal tabs and no header.

```text
SYSFCA | Concept-based viewer grouping | systura/entities/viewer-concepts/model.md
SYSFCA-publication | Publication | systura/entities/viewer-concepts/entities/SYSFCA-publication.md
SYSFCA-rendering | part-of | SYSFCA-publication | logical-structure
SYSFCA-publication | uses | SYSFCA-rendering |
```

The rows illustrate the model, entity, and relationship catalogs respectively;
they do not belong in one file. The uses row has an empty fourth field. Its real
encoding ends with a tab then newline, not an omitted column or an escape sequence.

- A three-field uses row is invalid: the empty fourth field must be present.
- A part-of row without a declared key is invalid. A uses row with a key is invalid.
- A header row is not part of the format. Extra metadata columns are invalid.
- A name containing a tab or line break cannot be represented by quoting or escaping;
  field values must meet the format constraints.
- Two identical model IDs across active and retired catalogs are duplicates, not
  separate entries distinguished by location.
- A duplicate entity ID or duplicate source/type/target/key assertion is invalid.
- Two part-of assertions with the same endpoints but distinct declared keys have
  distinct link identities. Cycle checks remain scoped to each model/key.
- A target with the right prefix but no definition in the model is not a member.
- A relationship condition remains in the source definition; its discovery row
  cannot replace the complete assertion or establish semantic approval.
- A missing, stale, or inconsistent index is invalid. Rebuilding derives corrected
  rows from authoritative records without inventing links or allocating a revision.
- After a model move, validate historical paths against that commit's definitions,
  not current locations. Use repository-root-relative paths in every catalog.
- An empty relationship index has no rows. Nonempty indexes are sorted by their
  field tuples with case-sensitive comparison, not by display-name locale ordering.
