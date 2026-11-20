# Validation decision

## 21. Separate validation categories and evidence (EM-D21)

- **Subject:** Structural, change/history, and semantic validation.
- **Alternatives:** Separate scoped categories; one valid result; inferred semantic
  adequacy/materiality/approval from structural success.
- **Chosen alternative:** Check selected repository/state/model scope. Model-scoped
  structural checks include collection identity uniqueness, not unrelated content.
  Change/history checks use explicit before/after states, retained history, lifecycle
  rules, and supplied materiality/continuity judgments. Missing required judgments
  are incomplete. Semantic review assesses meaning, boundaries, membership, roles,
  partial definitions, and change classification; disagreement alone is not a defect.
  Report each category's scope, basis, performed/unperformed checks, findings, and
  passed/failed/incomplete outcome. Reads do not repair or reconcile. Commands use
  0 success/2 error for requested scope; incomplete validation is not success.
- **Rationale:** The user adopted explicit evidence boundaries to avoid treating
  structural consistency as semantic judgment or historical proof.
- **Consequences:** No mandatory ledger, approval field, assessment schema, or semantic
  proof algorithm. External review evidence identifies the occurrence/change assessed.
  Publication remains open; no parser, validator, or new software component is created.
