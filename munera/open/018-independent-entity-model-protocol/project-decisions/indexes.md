# Index format decision

## 12. Use fixed-column TSV indexes (EM-D12)

- **Subject:** Catalog columns, encoding, and consistency.
- **Alternatives:** Headerless fixed-column TSV; header rows or escaping; duplicated
  revision, lifecycle, purpose, and label metadata.
- **Chosen alternative:** UTF-8 TSV with model-id/name/path and entity-id/name/path
  catalogs, plus source-id/relation/target-id/decomposition-key relationship rows.
  Paths are repository-root-relative. Require exact field counts, no headers,
  quoting, escapes, tabs/newlines in values, or duplicate identities. Sort by field
  tuple with case-sensitive comparison; empty indexes have no rows. Non-part-of keys
  are empty but present; part-of keys are declared and nonempty. Use the six selected
  relation tokens and require actual same-model endpoint membership. Derive rows
  from authoritative definitions; retain conditions there. Reject missing, stale,
  or inconsistent catalogs. Validate history within each commit.
- **Rationale:** The user adopted Decisions-style TSV encoding with one extra field
  for model-local decomposition identity. Avoid duplicate authoritative metadata.
- **Consequences:** Parsers must retain empty fourth fields. Indexes support discovery,
  not semantic interpretation. EM-D13 selects model/entity fields. Authored link syntax, remaining
  identifier/path grammar, and operation details remain open. No parser or store is
  implemented. Existing Decisions index schemas are unchanged.
