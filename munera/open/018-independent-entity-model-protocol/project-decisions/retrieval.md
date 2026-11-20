# Historical retrieval decision

## 8. Match Decisions retrieval at model scope (EM-D8)

- **Subject:** Current-state reads, historical retrieval, and retention.
- **Alternatives:** Match Decisions mechanics; permit partial historical results;
  separate exact retrieval or introduce another version scheme.
- **Chosen alternative:** Use current, history, and resolve at whole-model scope.
  Exact retrieval is a resolve mode requiring a full reachable commit ID and matching
  model ID/revision. Return occurrences with provenance, not a guessed exact state.
  Select entities within the occurrence and interpret links/vocabulary there.
  Validate current states separately and historical content using its own catalogs.
  Reject incomplete relevant history, shallow/grafted repositories, invalid states,
  missing targets, and known material allocation conflicts; ignore replacement objects.
  Keep required history reachable; caches remain derived. Commands, if provided,
  return structured results with exit 0 for success and 2 for errors.
- **Rationale:** The user adopted the recommendation to match Decisions mechanics,
  correcting the initial weaker incomplete-history wording and unnecessary separate
  exact-retrieval operation. Scope-specific adaptation does not require new mechanics.
- **Consequences:** No Decisions runtime, pins, freshness reports, or review ledger.
  Reads are read-only and establish no approval. EM-D11 selects storage layout;
  exact record grammar and cross-protocol integration remain open. EM-D9 selects reconciliation and EM-D10
  selects reference syntax.
  No implementation or complete requirement satisfaction is claimed.
