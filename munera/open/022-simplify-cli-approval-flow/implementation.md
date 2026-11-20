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
