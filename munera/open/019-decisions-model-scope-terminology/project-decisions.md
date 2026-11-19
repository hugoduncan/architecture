# Project decisions

## 1. Use model for the Systura Decisions grouping scope (D35)

- **Subject:** Grouping terminology and its meaning.
- **Alternatives:** Retain entity with explanation; use subject/project; use model.
- **Chosen alternative:** Use model scope/directory/metadata and target field `model`.
  Qualify the two protocols' models where needed. Preserve Subject as the thing a
  proposition concerns. Equal model names imply no cross-protocol relationship.
- **Rationale:** The user identified the existing scope as a model, not an entity
  in Systura Entities, and accepted the proposed terminology correction.
- **Consequences:** Coordinated schema/tool/documentation migration is needed.
  Preserve existing grouping values, paths, proposition identities, links, pins,
  revisions, and lifecycle behavior. D35 is recorded; migration is not implemented.

## Pending choices

Compatibility, result-version handling, retained historical interpretation, and
any transition conflict rules remain unselected. Do not treat task creation as
approval of a breaking rename, automatic alias, or dual-field interface.
