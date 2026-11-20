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


## 2026-11-19 — Continuing requirement revision slice

No additional actor-step path, worktree, or PR metadata was supplied. Revised
CLI-R4/R11 materially to revision 2; identities, titles, paths, and links stay intact.
`python3 scripts/systura_review.py history CLI-R4` and the same command for CLI-R11
each returned two retained exact occurrences, all at revision 1, with no diagnostics.
Thus 2 is the next unused retained revision for each continuing requirement.

Reviewed CLI-R4's Related to CLI-R1 and CLI-R11's Refines CLI-R4 against their
proposed meanings: reliable caller-directed maintenance and the more specific safe
write obligation remain appropriate. Incoming CLI-R12/CLI-R17 refinements remain
compatible with navigation and invocation-local coordination. R22's refinement
remains historical task-012 allocation, not evidence for the new interaction. No
direct incoming Addresses or Depends on edges target either changed requirement;
no pins were changed. CLI-D1/D14 still conflict and need replacement next; this
slice does not claim complete model reconciliation or runtime conformity.

Verification: `python3 scripts/systura_relationships.py check` exited 0: 182 nodes,
455 edges, exact index match, only CLI-R4/R11 pending. It reports 163 existing
unassessed links, not approval. `git diff --check` passed. No runtime or test code
changed; no new tests or Clojure checks apply to this Markdown-only slice.
