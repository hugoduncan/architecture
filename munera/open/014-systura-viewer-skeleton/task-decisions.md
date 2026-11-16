# Task decisions

These decisions bound task 014. They do not set permanent viewer policy and are not
candidates for transfer into Systura. The separate
[project decisions](project-decisions.md) record choices that govern the product.
Both lists describe the selected design, not implementation or acceptance evidence.

## 1. Deliver a working read-only slice

- **Alternatives:** Static mock shell; working read-only application; complete viewer.
- **Choice:** Connect the browser, local service, and real CLI for exploration only.
- **Reason:** Test the main integration boundary without taking on the review workflow.
- **Boundary:** No review judgments, pin updates, source edits, staging, or commits.
  Reject unsupported operations at the service boundary, not only in the UI.
  Read-only scope does not replace the product's eventual write obligations.

## 2. Use only graph and definition reads in working state

- **Alternatives:** Graph only; graph plus definition reads; full CLI operation coverage.
- **Choice:** Support `graph --state working` and `node ID --content --state working`.
- **Reason:** These operations supply enough real data for selection, definition
  inspection, and relationship traversal, including pending work.
- **Boundary:** No committed-state selector, snapshot import, historical comparison,
  validation command UI, or freshness reports. Preserve diagnostics returned by the
  selected reads; their absence does not establish approval or freshness.

## 3. Start with a searchable list and detail view

- **Alternatives:** Spatial graph first; list/detail first; both representations together.
- **Choice:** Provide ID/title search, counts, clear-search, definition detail,
  incoming/outgoing relationships, endpoint traversal, and Back navigation.
- **Reason:** This supplies a small, keyboard-operable exploration route without a
  graph layout engine.
- **Boundary:** Include isolated and retired propositions. Defer spatial layout and
  entity/type/lifecycle filters; do not claim complete VIEW-R2 coverage.

## 4. Use manual refresh and disposable session state

- **Alternatives:** Manual refresh; automatic watching; persistent viewer sessions.
- **Choice:** Keep search, selection, and results in memory. Refresh graph and selected
  detail explicitly; preserve selection by ID where possible. Discard state on reload.
- **Reason:** Avoid watcher and persistence work while testing external-edit handling.
- **Boundary:** Handle removed selections, stale retained results, and late responses.
  Separate reads remain separate observations. No continuously synchronized model,
  persistent preferences, or general review-session mechanism is included.
  Manual refresh is already permitted by the product model; this task selects it.

## 5. Defer write-specific integration

- **Alternatives:** Implement token and publication infrastructure now; add it with
  the first write workflow.
- **Choice:** Defer write-token generation/delivery/lifetime and expected-value binding
  to CLI publication. Expose no write route or placeholder confirmation action.
- **Reason:** The read-only slice cannot exercise those mechanisms end to end.
- **Boundary:** Implement the selected read-service safety controls now. VIEW-D2/D3
  remain binding on future writes; this task neither satisfies nor relaxes them.

## 6. Verify bounded behavior, not full product conformance

- **Alternatives:** Mock-only demonstration; bounded integration/browser checks;
  complete product qualification and performance evaluation.
- **Choice:** Use real CLI/process tests with temporary Git repositories, browser
  interaction and accessibility checks, bounded offline-operation checks, safety checks,
  failure cases, and the existing CLI test suite, as specified in design.md.
- **Reason:** Establish that this slice works and preserves data without claiming
  evidence for deferred functionality.
- **Boundary:** Record exact tested versions and results. Do not infer production
  readiness, broad browser compatibility, performance guarantees, or complete
  requirement satisfaction from task completion.

## 7. Exclude spoken screen-reader testing from task acceptance

- **Alternatives:** Require operator-run speech checks; use bounded keyboard, focus,
  layout, and accessibility-tree checks for this skeleton.
- **Choice:** Use the bounded checks, as directed by the user. Do not require spoken
  output verification or desktop automation authorization.
- **Reason:** Speech verification exceeds the skeleton's required acceptance scope.
- **Boundary:** Keep existing accessible controls and tests. This is not evidence of
  spoken output or full VIEW-R11 satisfaction. The bounded offline check is defined below.

## 8. Verify offline operation, not browser-wide network silence

- **Alternatives:** Require zero external browser-process attempts; verify that the
  viewer works with external networking unavailable.
- **Choice:** Use the bounded offline-operation criterion in design.md, as directed
  by the user. Reuse recorded OS-isolated exploration and preservation evidence.
- **Reason:** Browser-service and resolver investigation is not needed to verify a
  local viewer prototype with no required external services.
- **Boundary:** Exclude browser-background suppression and all-process traffic proof.
  Keep packaged assets, local CLI reads, repository preservation, and the prohibition
  on model text executing scripts or causing external requests. This is a scope
  decision, not proof that previous browser-wide checks passed.

## Task completion

Keep these choices consistent with design.md. Record changed choices and supporting
evidence in implementation.md during execution. At completion, identify any deferred
work that remains; do not copy task limits into permanent Systura decisions. Apply
the separate project-decision handoff only to project-level choices.
