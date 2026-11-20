# Adopted discovery cases

These are design cases for EM-D19, not implemented discovery tests.

- Default model listing includes active and retired models with placement. An active
  filter excludes retired entries without deleting or changing their identities.
- Find models searches the selected ID/name field and lifecycle scope, returning
  catalog entries rather than full definitions. A valid no-match search is empty.
- Exact lookup of a nonexistent model/entity is an error. Entity listing requires
  an explicit model; equal suffixes in other models cannot fill missing targets.
- Name search for Publication is case-sensitive; publication need not match it.
  Search metacharacters are literal text, not regex. Results follow index order.
- Working-state reads use working definitions and indexes; HEAD reads use committed
  content. Results identify the state. A stale working index is not repaired by
  silently borrowing the committed index or rebuilding it.
- A historical entity read selects an exact occurrence through EM-D8. Two occurrences
  of the same model revision cannot be collapsed into one guessed exact state.
- Incoming discovery for SYSFCA-publication returns source-owned assertions targeting
  it, with incoming direction metadata. It does not assert inverse relationships.
- Relationship discovery can filter by relation and decomposition key. Requested
  scope/condition content comes from the source definition in the same occurrence.
- Invalid catalogs fail, even when a candidate row appears to answer the query.
  Do not report invalid input as an empty valid result or partial success.
- A discovery operation changes no definitions, indexes, revisions, or lifecycle.
  Valid results do not establish semantic approval or complete requirements.
