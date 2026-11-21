# Plan

## Approach

This plan includes a contract-design gate. Draft commands and results are in
[operation-contract.md](operation-contract.md). The next slice must specify review
inputs and the remaining policies listed there before contract review. It is not an implementation-ready
command specification. Refine this plan when the contract selects component boundaries.

1. Settle every choice in operation-assessment.md. Write the command/result contract,
   prepared-change and review-input contract, coordination/recovery policy, and model
   disposition. Use examples for clean, pending, retired, historical, stale, and incomplete
   states. Review against every linked protocol rule; revise design and decision records.
2. Record enduring CLI decisions under Systura Decisions with valid derived catalogs.
   Do not invent pins or infer approval. Establish the component-model plan before coding.
3. Implement protocol-specific record, catalog, state, and validation behavior. Integrate
   Entities routing with one explicit execution owner without Decisions-data dependencies.
4. Implement discovery and current/history/resolve, including exact occurrence-local
   entity and relationship reads. Verify retained-state failure and preservation behavior.
5. Implement change/history checks and maintenance with explicit review inputs, safe
   preview/apply, allocation, bounded navigation repair, and interruption handling.
6. Complete public help/results documentation, current component models, isolation and
   Decisions/viewer regression evidence. Review implementation against acceptance criteria.

## Risks and controls

- Shared CLI infrastructure may embed Decisions assumptions. Inspect dependencies before
  reuse; share infrastructure rather than protocol interpretation.
- History checks can be expensive and cannot decide semantic equivalence. Preserve full
  provenance, distinguish mechanical findings from supplied judgments, and fail explicitly
  when required evidence is unavailable.
- Reindex must work on stale catalogs without treating missing content as deletion.
  Set the baseline and membership-review contract before implementing repair.
- Multi-file and directory writes can be interrupted. Select recovery and admission policy
  before implementing writes; test with real temporary repositories.
- Current example models may expose existing defects. Report defects rather than silently
  repair models to make tests pass or rewrite their historical claims.

## Verification

Map each acceptance item and operation to focused evidence. Use real Git histories for
multiple occurrences per revision, non-monotonic current revisions, path/lifecycle changes,
missing retained states, and staged/working divergence. Use small fixture collections for
structural errors. Observe public entry behavior for help, admission, results, isolation,
locking/recovery, and preservation. Record exact commands and limits in implementation.md.
No runtime tests have been run for this task at creation.
