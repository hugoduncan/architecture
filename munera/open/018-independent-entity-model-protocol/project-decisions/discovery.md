# Discovery decision

## 19. Use scoped read-only discovery (EM-D19)

- **Subject:** Model/entity/relationship discovery.
- **Alternatives:** Small index-based reads; query language, graph export, fuzzy
  search, implicit cross-model discovery; repairing catalogs during reads.
- **Chosen alternative:** List/find models, list/find entities, read entity, and
  find incoming/outgoing relationships. Model lifecycle scope defaults to both.
  Entity/relationship reads require a model. Identify repository/state and support
  coherent HEAD or working content. Historical reads use exact occurrences through
  EM-D8. Search is literal case-sensitive substring matching on ID/name; exact lookup
  uses identity matching. Return index order. Empty valid search differs from unknown
  direct lookup. Incoming results are source-owned assertions, not inverses; fetch
  condition prose from the same occurrence when requested. Validate relevant catalogs
  and fail on defects; never silently repair. Reuse EM-D8 result/error conventions.
- **Rationale:** The user adopted predictable scoped reads without a query language
  or implicit cross-model equivalence.
- **Consequences:** No required graph export, ranking, transitive traversal, or new
  service. Reads do not establish semantic approval. Maintenance, validation, and
  standalone publication remain open; no parser/store is implemented.
