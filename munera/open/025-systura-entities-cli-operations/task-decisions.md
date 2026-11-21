# Task decisions

## T1 — Require complete logical coverage, not invented CRUD

- Subject: implementation scope.
- Alternatives: read-only first release as completion; mirror Decisions commands;
  implement the logical operations specified by Entities.
- Choice: cover the operation assessment, including maintenance and change/history
  validation. Leave authoring in Markdown; do not assume generic CRUD is required.
- Rationale: the request is for required Entities operations, not a second Decisions API.
- Consequences: incremental implementation is allowed, but a read-only subset does not
  complete this task. Extra convenience commands need an explicit scope decision.
- Source: user request and published Entities operation contracts.

## T2 — Put a contract-design gate before coding

- Subject: task readiness and unresolved interface choices.
- Alternatives: infer behavior during implementation; require a separate specification
  task now; resolve bounded interface choices within this implementation task first.
- Choice: keep one implementation task with a contract-design gate. Settle each listed
  choice and review command examples and negative cases before runtime changes.
- Rationale: the protocol is detailed enough to guide design, but is not CLI syntax.
- Consequences: the initial plan is not permission to start coding. New protocol semantics
  or a material scope change require user direction and task-design revision.
- Source: operation assessment.

## T3 — Use bounded evidence through the public interface

- Subject: verification scope for a prototype CLI.
- Alternatives: parser-only tests; exhaustive cross-product tests; focused protocol
  fixtures and real public-process tests with safety observations.
- Choice: combine focused deterministic tests with representative public CLI tests for
  each logical operation, historical-state behavior, admission, and write recovery.
- Rationale: exit codes alone cannot establish no Git access, write preservation, or
  correct lock ownership. Full Cartesian test matrices add cost without equal evidence.
- Consequences: include Git-access positive controls, exact help-depth assertions,
  independent result expectations, and before/after repository observations. Bound
  claims to executed evidence; retain Decisions/viewer regression coverage.
- Sources: task 024 evidence; mementum memories on CLI admission and help assertions.

## T4 — Apply state isolation to each observation, not to a comparison operation

- Subject: state selection and comparison evidence.
- Alternatives: limit every read operation to one state; permit the required comparisons
  while keeping each observation tied to its own state.
- Choice: use one explicit repository per operation. Each observation uses only its
  selected state's catalogs and content. `current` observes HEAD, index, and working
  states separately and reports their comparison. Change/history validation identifies
  its before/after states and retained-history basis separately. Historical operations
  retain each occurrence's state and provenance.
- Rationale: design acceptance criterion 4 and the protocol require `current` to compare
  states. The single-state invariant must prevent mixed-state evidence, not prohibit
  that comparison or the comparisons required by acceptance criterion 6.
- Consequences: clarify the design invariant without changing operation coverage.
  Ordinary discovery still selects HEAD or working content; this decision adds no new
  state selector or operation. It does not settle the deferred command/result syntax.
- Sources: design invariants and acceptance criteria 3–6; Entities
  retrieval-and-discovery.md, revisions-and-lifecycle.md, and validation.md.
