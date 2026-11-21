# Implementation notes

## Task creation — orientation and design

Inspected mementum/state.md, munera/plan.md, Ramora orientation, the standalone Entities
specification and all its non-example subject pages, the CLI product model and decisions,
task 024 design/decision records, current result guidance, scripts/systura.py, and the
CLI admission/help testing memories. The worktree was clean before task creation.

The protocol specifies logical operation behavior and explicitly leaves command syntax
to implementations. Current public routing supports Decisions only. Created an operation
assessment separating specified semantics from command, result, judgment-input, reindex,
history, coordination, navigation, and modeling choices. No blocking protocol contradiction
was established by this inspection; it was not a full independent specification review.

Created this task with a contract-design gate rather than making unreviewed interface
choices in code. No runtime implementation, product-model mutation, revision allocation,
or runtime tests occurred. Project decisions distinguish existing governing choices from
later refinements that still require explicit selection and recording.

## Architecture review — 2026-11-19

- No new actionable architectural review feedback. Scope unchanged; task plan and
  steps were not reviewed.
- `ramora/META.md` and `doc/architecture.md` are absent. Used AGENTS.md,
  `ramora/system-design/INDEX.md` and relevant architecture/principle pages, the
  standalone protocols, and the CLI product model with CLI-D3/CLI-D6 instead.
  The contract gate already covers coordination, recovery ownership, independent
  results, and component-model continuity; these remain design obligations, not
  additional architectural findings.

## Ambiguity review — 2026-11-19

- No new actionable ambiguity review feedback. Existing contract choices remain
  subject to the recorded pre-implementation gate; no new decisions or design steps.
  Scope unchanged; task plan and steps were not reviewed.

## Inconsistency review — 2026-11-19

- Inconsistency review added 1 new design step. Task decision T4 resolves state
  isolation versus required multi-state comparison; design wording remains to be
  aligned. Scope unchanged; task plan and steps were not reviewed.

## Design follow-up handoff — 2026-11-19

- For T4, read `systura-entities-protocol/retrieval-and-discovery.md`: “Scope and
  state” is under Discovery, while “Read operations” defines the multi-state
  `current` contract. Do not apply the discovery rule to every read operation.
  `systura-entities-protocol/revisions-and-lifecycle.md` (“Allocation and recording”)
  supplies the pending-state comparison rule; `systura-entities-protocol/validation.md`
  (“Change and history validation”) supplies the separate before/after basis rule.

## Design follow-up completion — 2026-11-19

- For the contract review, do not infer a general index-state selector from
  `current`'s required index observation. `validation.md` limits structural
  validation to HEAD, working content, or an exact retained commit.

## Inconsistency review — after state clarification

- No new actionable inconsistency review feedback. The revised invariant agrees
  with T4 and the referenced protocol rules; the earlier follow-up is complete.
  Scope unchanged; task plan and steps were not reviewed.

## Shared design-review handoff

- `27c39fb` (architecture) and `55d8f46` (ambiguity) are empty review commits:
  existing notes already covered their outcomes. `98a7279` records the final
  inconsistency review. These passes do not approve the still-unselected operation
  contract or authorize implementation past the contract-design gate.

## Plan ambiguity review — 2026-11-19

- No new actionable ambiguity review feedback on plan.md and steps.md. The existing
  contract-design gate covers the unresolved choices; this pass does not approve
  implementation readiness. steps.md was read-only. No runtime tests were run.

## Plan inconsistency review — 2026-11-19

- No new actionable inconsistency review feedback across plan.md, steps.md, and the
  other task artifacts. The contract-design gate remains in effect. steps.md was
  read-only. No runtime tests were run.

## Plan-review handoff

- For later contract work, `tests/test_systura_unified_cli.py` explicitly expects
  Entities to be unsupported in top-level help and rejects `entities` as a usage
  error. Distinguish these transitional expectations from Decisions behavior that
  must remain unchanged when selecting the regression checks.


## Contract slice — 2026-11-19

- Drafted the public command/result boundary and representative negative cases;
  retained the contract gate. No runtime code or component was created.
- Existing `systura_cli.main` uses Decisions envelope/error and repository helpers;
  `proposal_result` explicitly recaptures Decisions catalogs after apply. It cannot
  be reused unchanged for Entities. Shared lock/recovery names are in
  `systura_publish.py`; their safe reuse still needs inspection.
- Next slice: specify review basis binding, prepared revisions, reindex baseline,
  history/conflicts, coordination/recovery, navigation, and model disposition.
  Reserved file flags do not yet have an executable schema.
- Verification: manually compared grammar coverage with all assessment rows and
  retrieval/validation/maintenance rules; checked local Markdown links and
  `git diff --check`. No runtime tests were run for this documentation-only slice.
