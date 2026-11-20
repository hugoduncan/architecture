# Replica reconciliation decision

## 9. Reconcile replicas through explicit review (EM-D9)

- **Subject:** Integration of replicas and identity collisions between collections.
- **Alternatives:** Explicit identity/materiality review; selection by number, time,
  or path; automatic semantic merge or repair.
- **Chosen alternative:** Review identity, materiality, and the whole resulting model
  before integration. Preserve required occurrences and citation targets. Non-material
  results may retain a revision; material results allocate above retained allocations.
  Stop on identity or material allocation conflicts. Neither a clean Git merge nor a
  later revision resolves an earlier conflict. Active/retired disagreement requires
  explicit lifecycle review. Independent alternatives get new model IDs without
  redirected citations.
- **Rationale:** The user adopted the recommendation to follow Decisions conflict
  handling without introducing distributed synchronization or automatic merging.
- **Consequences:** The protocol specifies obligations and valid results, not a merge
  algorithm, coordination service, or initial repair operation. Any future repair
  must preserve retained reference meaning. Known conflicts may remain explicit errors.
  Distinct models may disagree without conflict. EM-D10 selects reference syntax.
  EM-D11 selects storage layout. Validation operations and cross-protocol integration remain open; no
  tooling is implemented.
