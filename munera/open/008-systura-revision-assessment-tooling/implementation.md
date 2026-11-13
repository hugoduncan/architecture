# Implementation record

## Scope and boundaries

The user authorized closing the tooling gap. Implement D12-compatible Git-backed
resolution and assessment records, not the experimental sequential ledger. Mechanical
navigation-link maintenance remains separate. No commits or automatic approvals.

## Production implementation and regression evidence

Added systura_versions.py (Git states/refs), systura_assessments.py (immutable events
and currency), and systura_review.py (JSON CLI). D13 records first-parent merge
provenance, immutable event ordering, explicit concurrent-review conflicts, and
remaining boundaries. Protocol and development usage copies are independently complete.

Initial review reproduced four defects: committed event deletion/rewrite reviving
old validity, ignored events counted as durable, missing historical relationship
validation, and staged-only new IDs rejected by current lookup. Fixed all four with
regressions. Event retention now checks all HEAD ancestors including merge parents;
evidence durability uses committed event identity rather than Git status alone.

31 new real-Git tests and 30 existing tests pass (61 total). Tests cover compact
resolution, all-object ambiguity, non-commit/tag rejection, invalid historical
indexes/relationships, requirement/Unknown changes, staged/working/new/deleted
records, first-parent merges, shallow-history rejection, retirement/restoration,
review outcomes/supersession/conflicts, removed dependencies, immutable history,
ignored evidence, locks, and JSON CLI exits. One combined test invocation was killed
with exit 137; separate and subsequent full reruns passed. No runtime result was
inferred from that interrupted invocation.

Live smoke: R6 resolves as R6@620c6fd; D7 resolves through its archived index. A
lookup using D7@620c6fd correctly rejects that unrelated commit rather than treating
any snapshot containing D7 as a version. Live check reports 11 unassessed declared
dependencies and pending D10/D12/D13 documentation; no invented project assessments.
No project assessment events or automatic commits were created.

## Follow-up review and handoff

The reviewer verified all four fixes and found no remaining release-blocking issues.
Additional independent checks covered concurrent assessment merge conflicts, staged
assessment mutations, and committed rewrite followed by restoration. Review passed
with 61 tests and 72 relationships. A subsequent graft-history rejection regression
raises the final count to 62 tests (32 new). Current checklist and state were updated.

Production code reads original Git objects with replacements disabled and rejects
shallow/grafted history. Tools assume retained history and a stable worktree; they
do not authenticate reviewers or coordinate arbitrary external Git/editor writers.
No automated navigation-link repairs, semantic assessments, or commits were added.
