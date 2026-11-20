# Reference syntax decision

## 10. Use ID-at-revision references (EM-D10)

- **Subject:** Logical references, historical citations, and model-local links.
- **Alternatives:** Decisions-style ID-at-revision with separate commit context;
  new compound syntax; historical pins on model-local links.
- **Chosen alternative:** Bare IDs name continuing models/entities. `<ID>@<revision>`
  selects a model revision or an entity within its owning model revision. Parse at
  the final `@`; reserve that character from identifiers and require positive decimal
  revisions without leading zeroes. Exact citations add a full reachable Git commit
  as a separate component and require matching model/revision/entity. References
  are repository-local; external citations identify the repository. Model-local
  links use bare full entity IDs resolved within the owning occurrence, with no
  revision or commit and no cross-model permission.
- **Rationale:** The user adopted the proposal to reuse Decisions reference notation
  while preserving whole-model context and the absence of independent entity revisions.
- **Consequences:** No Decisions pins or freshness mechanism. The compact syntax
  does not make revision-only references exact. Record fields, repository identifier
  encoding, remaining local-ID grammar, and cross-protocol embedding remain
  separate design work; EM-D11 selects storage layout. No parser or tool support is implemented.
