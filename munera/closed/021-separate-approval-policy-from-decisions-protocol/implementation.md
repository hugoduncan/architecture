# Implementation notes

## 2026-11-19 — Task creation

The user requested a task to implement the recommendation: remove mandatory
approval gates from Systura Decisions, retain semantic review, and leave permission
policy to adopting workflows or tools. Created the design and execution artifacts;
implementation has not started.

Re-oriented after task 020 moved the protocol to `systura-decisions-protocol.md`
and the development models to `systura/decisions/`. Existing task 018 and model
edits are unrelated and must be preserved. No protocol or tool behavior changed.

## 2026-11-19 — Orientation and rule classification

The working tree was clean at session start. Read the current working state, task
plan, protocol entry point, and all task artifacts. Inspected operation, versioning,
maintenance, and local-review rules, then searched maintained guidance and model
records for permission and confirmation constraints.

Recorded [the rule audit](rule-audit.md). Mandatory approval gates occur in four
protocol detail files. Semantic confirmation and mechanical preservation rules must
not be removed with those gates. D14 needs a specific scope review because its
established choice includes preview-first maintenance and no automatic commits;
CLI and task-012 tooling propositions also retain local gates. Entities is separate
and unchanged. No protocol, model, runtime, or workflow changes have been made.

Next: complete proposition-level duplicate/conflict and materiality review, record
the new project decision, then revise the protocol and maintained guidance. No
validation, scenario-review, or implementation-review completion is claimed.

## 2026-11-19 — Proposition-level conflict review

On user request, completed the [scoped conflict review](proposition-conflict-review.md)
against HEAD `1d416f5b9872c5367083e526d51de23a5443a3c3`. D33 explicitly retains
D14 and D28 as tooling choices, which resolves the possible D14 scope conflict.
The proposed authorization boundary is distinct from D33's concurrency choice and
D29's semantic/mechanical separation. No inspected proposition needs replacement
or material revision to deliver the selected task design.

Preserve local CLI/viewer/task-012 gates and all existing pins. D21's serialized-write
status claim is an existing discrepancy with D33; it is recorded, not silently
repaired. This review does not reconcile D14's unassessed retired-D12 dependency or
other outgoing relationships. Canonical decision recording and protocol edits remain
open. No model definitions, indexes, runtime behavior, or workflow behavior changed.

## 2026-11-19 — Record D39

On user request, recorded D39, Leave Authorization Policy to Adopting Workflows and
Tools, at revision 1. Active/archived record search and retained D39-path history
search found no prior allocation. It is a distinct choice, not a replacement or
material revision of an existing proposition. Reviewed its fields and outgoing
relationship selection: Addresses R17/R28 states intended contributions only;
Related to D14/D33 states the policy connection; Affects Q1/Q2 asserts no measured
improvement. Both Addresses links remain unpinned and unassessed. All prior
propositions and pins are unchanged.

Full `systura_maintain.py reindex --non-material` preview failed before writing:
`invalid-catalog` at the existing `.psi/skills/terminology.md` symlink. Left that
path and maintenance behavior unchanged. Added only D39's type-index row from its
heading and canonical path. Used `systura_relationships.py build` preview and
token-bound apply to generate six new D39 edge rows; inspected the preview first.

Verification: relationship `check` and `validate --state working` exited 0:
182 nodes, 455 edges, 163 incomplete pins, pending ID D39. HEAD validation also
exited 0 (181 nodes, 449 edges, 161 incomplete pins); it does not validate D39's
working definition. The two added incomplete diagnostics are D39's unassessed
Addresses links. All links in the new definition resolve; `git diff --check`
passed. Structural success is not semantic approval or completed reconciliation.
No staging, commit, protocol implementation, runtime change, or workflow change
was performed. The task still needs protocol/guidance edits and scenario review.

## 2026-11-19 — Protocol and maintained-guidance edits

Added the primary authorization-policy rule to the protocol entry point. Updated
revision operations, maintenance, local review, and versioning to refer to adopting
policy instead of mandatory approval exchanges, preview/apply, or no-automatic-commit
gates. A preview remains non-mutating when offered. Maintenance still returns a JSON
changed-file list; the protocol no longer requires preview diffs as an approval gate.
Proposed-state validation, result inspection, unrelated-edit preservation, explicit
judgments, adverse issues, and pending/durable distinctions remain required.

Aligned the README, both CLI operation guides, viewer integration guidance, and
Decisions development index. CLI gates remain CLI policy. Viewer human confirmation
and no-commit choices remain product policy. The development index identifies the
extraction workflow's pending/uncommitted restriction as workflow policy; no workflow
file or runtime behavior changed. Updated the working-state snapshot for this real
protocol-boundary change, without task progress history.

D39's status wording now states that recording alone does not establish implementation
and that task 021 must align the documents, rather than claiming contradictory wording
still exists. This is non-material implementation-status wording on the pending new
revision-1 record. Its selected choice and six outgoing assertions are unchanged;
reviewed their continued scope and retained both Addresses links as unassessed.
No existing proposition, revision, or pin was edited. D21's previously reported status
discrepancy remains outside this edit pass.

Checks: relationship-index check and working validation exited 0 (182 nodes,
455 edges, 163 incomplete pins; D39 pending). A bounded local-link check excluded
code examples and verified 120 links in the changed protocol/guidance and D39,
including the new authorization-policy fragments. An initial version included inline
code examples and reported four false missing paths; excluding code resolved them.
Reviewed the remaining protocol permission/confirmation search hits: they are the
primary boundary, references to it, semantic confirmation, or evidence limits.
Changed-document word counts were kept at or below 1,000 by shortening guidance,
without moving operational rules out of the standalone protocol.

`git diff --check` passed. Runtime, workflow, Entities, and existing proposition files
are unchanged. No runtime regression or complete scenario review is claimed;
acceptance-scenario review and independent implementation review remain. All changes
are unstaged and uncommitted.

## 2026-11-19 — User-requested publication

The user requested a commit of the prepared task 021 changes. Included the rule audit,
conflict review, D39 and derived catalog rows, protocol/guidance edits, task progress,
and working-state snapshot. No unrelated changes were present. Addresses links remain
unassessed; publication does not establish approval, reconciliation, or task completion.
Acceptance-scenario review and implementation review remain open. This section's
containing Git commit identifies the publication.

## 2026-11-19 — Implementation review

Recorded [acceptance and scenario evidence](implementation-review.md) for `942e947`.
No new follow-up steps were needed.

## 2026-11-19 — Test-quality review

Added the test-quality assessment and repeat-check evidence to
[the review](implementation-review.md#test-quality-review-at-b546499).

## 2026-11-19 — Documentation review

Recorded the [documentation assessment](documentation-review.md); no new follow-up items.

## 2026-11-19 — Code-shaper review

Recorded the [code-shaper assessment](documentation-review.md#code-shaper-review-at-bf15037).

## 2026-11-19 — Final review confirmation

Independently confirmed criteria 1–7 and repeated focused checks from `85e0f76`;
see [final review](final-review.md). No blocker or new follow-up step was found.
The task remains open. No commit, model edit, pin reconciliation, or knowledge
extraction was performed in this final pass.

## 2026-11-19 — Closure

The user instructed closure and commit after the final review was recorded in
`69b3e79`. Closed task 021 as completed and removed it from the open plan. Prior
review statements that the task remained open describe their review-time state.

Repaired D39's two task-navigation links from open to closed. This is a non-material
path repair: its choice, revision 1, six outgoing relationship assertions, and pins
are unchanged. Reviewed those assertions for this source edit; their scope is
unchanged and the two Addresses links remain unassessed. Closure does not reconcile
those links or imply runtime conformance. No knowledge extraction was performed.

Closure checks: working catalog validation and relationship-index check exited 0
(182 nodes, 455 edges, 163 incomplete pins). D39 is pending only for its navigation
repair. Local link paths in the moved task and D39 resolve; staged and working diff
whitespace checks passed. The user-requested closure commit records these changes.
