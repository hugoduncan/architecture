# Implementation notes

## 2026-11-19 — Task creation and orientation

Read mementum/state.md, munera/plan.md, the Decisions protocol entry point and
versioning rules, task 021's design/audit/review, CLI requirements and publication
choices, maintained command/result guides, and the three public CLI argument paths.
The worktree was clean before task creation. Task 022 is the next unused task ID.

Observed mandatory token-bound apply in authoring, navigation/lifecycle maintenance,
and relationship build. Recovery already uses one explicit `recover --apply` call.
The result contract explicitly says tokens bind inputs, not authorization or
reconciliation. CLI-R4/R11, CLI-D1, D14, and task-012 allocations require explicit
applicability review; D39 alone does not change them.

Selected task design: preview by default, direct `--apply`, no saved-preview mode,
required semantic inputs, unchanged execution-time publication protections. Optional
previews will not bind later writes. No runtime, protocol, model proposition, or
workflow has been changed. No implementation tests have been run for this task.

## 2026-11-19 — Pre-implementation review and interface slice

No actor-step handoff data was supplied beyond the requested task path. Confirmed
the repository worktree at /Users/duncan/projects/hugoduncan/architecture and a clean
starting state. Reviewed the requested coding/testing skills; this slice changes
Markdown only, so no Clojure-specific checks apply.

Recorded model dispositions and exact command/result mapping in design-review.md
and interface-plan.md. Model reconciliation remains open, not implicitly completed
by this review. Next slice must inspect retained allocations before replacing
CLI-D1/D14 or advancing CLI-R4/R11. Task-012 choices remain historical allocations;
the current CLI successor must explicitly delimit their applicability.

Key implementation finding: saved-preview transport and execution capture share the
request structure. Remove the public request/token payload and saved-request loader,
not the capture baseline or pre-publication recomputation. Omitted conflict files
will mean an empty invocation-local list, not inherited saved paths.

Verification: `python3 -m unittest tests.test_systura_review
tests.test_systura_viewer_contract` passed 20 tests (8.124 s), using existing tests.
This is baseline read/obsolete-event evidence only; no new write behavior is tested
or implemented. No dependencies, runtime APIs, or model propositions changed.
