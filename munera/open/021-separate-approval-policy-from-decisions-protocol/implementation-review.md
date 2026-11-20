# Implementation and acceptance review

## Basis and result

Reviewed commit `942e947e40731742bae955b921d26d56facfefbd` on 2026-11-19.
The initial worktree was clean. Read the task artifacts, committed protocol and
guidance changes, D39, and the scoped proposition conflict review. Rechecked D14,
D21/D22/D24/D33, R17/R28, and local CLI/viewer gate records against that boundary.

**No blocking defect or new actionable issue found. Recommend closure after user
acceptance.** The task remains open. This review does not reconcile model links,
approve propositions, or establish general product conformance.

## Acceptance criteria 1–7

Paths below refer to `systura-decisions-protocol/` unless stated otherwise.

1. **Pass — policy boundary.** The root `systura-decisions-protocol.md`,
   “Authorization policy,” assigns editor/reviewer selection, confirmation,
   automation, and Git publication to adopting policy. It explicitly requires no
   separate approval exchange or preview/apply gate and permits automatic publication
   without granting repository, operating-system, or agent permission. Four operation
   documents refer to this primary rule.
2. **Pass — semantic safeguards.** `versioning.md`, “Identity and change
   classification,” retains materiality, replacement, and outgoing-source review.
   `revision-tooling.md`, “Recording edits,” requires affirmative edge-specific
   reconciliation, a committed non-pending target, and an explicitly reviewed proposed
   source. `relation-aware-reviews.md`, procedure steps 2–6, retains provisional
   source-edit review, visible adverse/unresolved issues, and coherent publication.
   Its closing prohibitions and `navigation-maintenance.md` prevent maintenance from
   supplying bases, choosing replacements, or advancing pins. Reads cannot invent
   judgments or rewrite pins.
3. **Pass — mechanical meaning.** The commit diff preserves identity, allocation,
   retained-history, pending-state, relationship grammar, and freshness rules.
   `versioning.md`, “Pending state,” still distinguishes working/staged changes from
   durable records. `revision-tooling.md` retains complete proposed-catalog validation,
   unrelated-edit preservation, failure reporting, post-edit validation, and diff
   inspection. Maintenance retains collision/symlink rejection and invalid-partial-result
   rules. `review-reporting.md` and the primary boundary deny approval from fresh pins
   or commits. Preview, if offered, remains non-mutating.
4. **Pass — permitted workflows.** Scenarios A–C below apply the same semantic rules
   under three policies. No new approval record is required.
5. **Pass — rejected shortcuts.** Scenarios D–F reject number copying, pending-state
   reconciliation claims, and validation-only reconciliation claims.
6. **Pass — local gates.** `systure-README.md` retains project human review and labels
   CLI gates as local policy. The development model's revision and maintenance guides
   retain token-bound preview/apply and no staging/commit. Viewer integration guidance
   preserves VIEW-R7/R8 and VIEW-D2 human confirmation and endpoint checks; writes
   remain deferred. `.psi/workflows/extract-task-decisions.md` still permits preparation
   only, with no publication. `.psi/workflows/task-lifecycle.edn` retains review routing
   before knowledge extraction. The commit changes no scripts, viewer runtime, workflow
   definitions, agent permissions, or Entities protocol files.
7. **Pass within stated limits — modeled choice and checks.** D39 revision 1 has
   alternatives, selected boundary, rationale, consequences, and task/conflict-review
   citations. Its six assertions add only two unassessed Addresses links (R17/R28),
   two Related to links (D14/D33), and two Affects links (Q1/Q2). Existing propositions
   and pins are unchanged. D33 explicitly retains D14/D28 as tooling choices, supporting
   the conflict review's no-replacement conclusion. No software component is introduced.
   Checks and limitations follow.

## Scenario review

These are document-based semantic walkthroughs, not executed write operations.

- **A — direct developer edits: conforming.** Local policy permits the developer to
  edit and commit directly. The developer classifies materiality/replacement, reviews
  outgoing links, validates, inspects changes, and commits coherent records. No separate
  protocol approval exchange is needed. Unresolved issues remain visible.
- **B — standing permission: conforming with conditions.** Local policy authorizes
  automation and selects a reviewer. Explicit semantic judgments must still be supplied;
  automation cannot derive them from validation or numeric equality. Publication may be
  automatic under that permission. This does not bypass bundled CLI preview/apply or
  grant the extraction workflow commit authority.
- **C — per-change confirmation: conforming.** Local policy requires confirmation
  before publication. The same judgments and valid records apply; confirmation is an
  additional policy gate, not a new protocol approval record.
- **D — copy current target numbers: rejected.** Even with write permission and valid
  syntax, copying a report without affirmative source/relation/target judgment violates
  `revision-tooling.md`, “Recording edits,” and local review.
- **E — pending edits are reconciled: rejected.** A reviewed proposed source may be
  used, but its review is provisional until coherent commit. A pending target cannot
  supply the current reconciliation basis. Staging is not durable publication.
- **F — validation establishes reconciliation: rejected.** Exit 0 establishes only
  the checked structural result. It supplies neither a semantic judgment nor a commit;
  even committed matching pins do not prove source review or clear adverse evidence.

## Checks and non-blocking limits

At the reviewed HEAD, these commands each exited 0:

- `python3 scripts/systura_relationships.py check --state head`
- `python3 scripts/systura_relationships.py check --state working`
- `python3 scripts/systura_review.py validate --state head`
- `python3 scripts/systura_review.py validate --state working`

All returned 182 nodes, 455 edges, 288 reviewable edges, 163 incomplete pins, and
no pending IDs. Both relationship checks returned `index_matches: true`.
A bounded Python link scan checked 120 local inline links in the 11 changed
protocol/guidance/D39 Markdown files: no missing paths or heading fragments. It
excluded fenced/inline code and external URLs; it is not a full Markdown parser or
external-link check. `git diff-tree --check 942e947^ 942e947` passed.

`python3 scripts/systura_maintain.py reindex --non-material` exited 2 with
`invalid-catalog`: `.psi/skills/terminology.md` is not a regular file. No apply ran.
This reproduces the disclosed symlink limitation; full reindex is not verified.
Successful independent catalog/index checks are sufficient for this documentation
change. D21's old serialized-write status claim also remains disclosed; D33 and the
standalone protocol clearly separate concurrency policy. Neither existing issue
blocks this authorization-boundary change or justifies unrelated repair here.

No runtime regression, full historical-pin availability check, requirement-satisfaction
assessment, or quality measurement was performed. Structural success does not resolve
the 163 incomplete pins. No model proposition or pin was changed by this review.

## Test-quality review at b546499

Applied `task-test-review` to the documentation change at `942e947`. The review
started with a clean worktree at `b546499ad273ad27bca1679d8f397acb349d8f8a`.
The difference from `942e947` contains only this task's review and progress artifacts;
protocol, guidance, model, runtime, and workflow inputs are unchanged.

The criteria and scenarios above provide appropriate coverage for this change.
A–C test the three permitted policies against the same judgments and validity rules;
D–F test the prohibited shortcuts. These are semantic document reviews, not runtime
tests. No new executable tests, infrastructure dependencies, mocks, stubs, test-only
production paths, or test-only options were introduced. Injection and nullability
requirements therefore have no new test dependency to assess. Runtime regression
would not establish these semantic claims and is not required for this scope.

Repeated both documented catalog commands for `head` and `working`: all four exited
0, with 182 nodes, 455 edges, 288 reviewable edges, 163 incomplete pins, and no pending
IDs. Both index checks returned `index_matches: true`. A fresh bounded inline-link
scan of the 11 changed protocol/guidance/D39 files found 121 local links and no missing
paths or heading fragments. This scan strips fenced and inline code, ignores external
URLs, and uses a simple heading-slug rule; its count is not a reproduction of the
previous scanner's 120-link count. Neither scan proves general Markdown validity.
`git diff-tree --check 942e947^ 942e947` also passed.

Diff inspection confirms no changes to scripts, viewer runtime, workflow definitions,
or agent instructions in the implementation commit. Rechecked the retained CLI gates,
VIEW-D2 confirmation conditions, and extraction workflow's pending-only permission.
The existing D21 status discrepancy and failed reindex preview remain non-blocking
for this documentation scope. This pass did not repeat reindex or claim historical-pin
availability, runtime conformance, or reconciliation. No new actionable issue was
found; the closure recommendation above stands.

## Test-shaper confirmation at 9597f0e

Reviewed `942e947` again from clean HEAD `9597f0e1999567463f1583b27aa54c45f6401891`
using `.psi/skills/test-shaper/SKILL.md`. Only task review artifacts differ between
these commits. Criteria 1–7 and scenarios A–F above remain supported by the inspected
protocol, guidance, D39, conflict review, and retained local gates. The six scenarios
cover distinct policy and semantic boundaries without redundant runtime tests.

Repeated the four catalog commands listed above: each exited 0 with 182 nodes,
455 edges, 288 reviewable edges, 163 incomplete pins, and no pending IDs; both
relationship checks reported `index_matches: true`. A bounded scan of the 11 changed
protocol/guidance/D39 files checked 121 local inline links with no missing paths or
heading fragments. It excludes code and external URLs and uses simple heading slugs,
not a complete Markdown parser. The implementation diff whitespace check passed.
Reindex and runtime tests were not repeated. The existing evidence limits and
non-blocking dispositions above still apply. No new issue or follow-up step was found;
the existing closure recommendation stands.
