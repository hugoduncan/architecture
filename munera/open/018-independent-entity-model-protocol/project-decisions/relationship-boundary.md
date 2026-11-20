# Relationship-extension decision

## 18. Close the initial relationship set (EM-D18)

- **Subject:** Initial relation vocabulary and extension boundary.
- **Alternatives:** Six closed types; model-local extensions; generic, uninterpreted,
  or automatically mapped unknown edges.
- **Chosen alternative:** Only part-of, uses, provides, calls, accepts, returns, with
  protocol-defined meanings. Conditions do not redefine them. Vocabulary entries do
  not introduce relations. Unknown tokens are errors; no other/free-text escape type,
  silent omission, or mapping to uses. Retain unsupported needs as explicit questions
  or limitations in descriptive prose outside Relationships, not asserted edges.
- **Rationale:** The user adopted a small initial grammar consistent with existing
  index/heading formats without claiming complete expressiveness.
- **Consequences:** New relations require a separate protocol change defining meaning,
  roles, identity, fields, checks, index representation, and reader compatibility.
  No version marker or migration mechanism is selected. Operations and standalone
  publication remain open; no extension component or tooling is created.
