# Implementation record — task 010

Append-only. Each entry is self-identifying (date, commit, or step reference).

## 2026-11-13 — planning pass

Created plan.md and steps.md from the committed design.md, governed by
R11–R16 and D17–D20 under `systura/task-010-relation-aware-reviews/`.
No runtime code was changed; no assessments were written; existing
assessment JSON is untouched. Governing choices were not altered.

Six slices planned: typed stream model, assess extension, review-need
derivation, report command + check scope field, acceptance fixtures and
matrix, documentation and validation.

Open items noted at planning time (not blockers):

- Retired-source governance blocking remains explicitly unresolved by
  design; report output and docs must state it unresolved.
- The acceptance matrix location is proposed as `acceptance-matrix.md` in
  this task directory; design requires only "a task acceptance matrix".
- R16's matrix maps "R11–R15 to automated cases"; R16 itself is satisfied
  by documentation/validation evidence rather than automated cases — the
  matrix should still name that verification for R16's own criteria.


## 2026-11-13 — runtime, acceptance, and documentation pass

Completed all six planned slices directly in the worktree. No stage, commit,
task closure, live judgment, or assessment migration. User's explicit no-commit
constraint takes precedence over generic autonomous commit instructions.

Typed identity/policy and predecessor validation live in systura_assessments;
authored_relations in systura_versions supplies validated triples, retaining the
dependency-pair projection. New writes are schema 2; schema-1 objects remain
original. Assess defaults to depends-on; inappropriate relation/outcome requests
return JSON errors before publication. Shared derivation feeds legacy check and
new relation_report. See usage for exact report fields and status precedence.

Implementation discoveries/choices:

- New report searches retained HEAD ancestry for inactive, never-assessed edges;
  check retains its old inactive-pair semantics. Full prior bases remain in history.
- Existing retention used text-mode comparison, which could hide CRLF byte edits.
  Raw Git blob hash comparison now enforces byte identity; regression proves it.
- Extracted atomic publication into a shared helper, tested under the real lock
  with filename collision, partial temp residue, and a process exiting while
  owning the lock. No production-only test hooks or mocked Git results.
- Relation/outcome CLI validation happens in record, not argparse choices, to
  preserve JSON operational errors for unsupported values.
- Tests are standard-library unittest, not pytest; invocation corrected in both
  plan and steps. Added a sibling real-Git suite and task-local artifact validator.
- Both usage documents are complete independently (883 words each); D16 status
  now describes implemented behavior. This intentionally makes D16 pending until
  a human commits the definition change. No new governing choice was selected.

Verification commands/results (repository root):

```sh
python3 -m unittest discover -s tests -p 'test_systura_*.py'
```

After runtime changes: 89 existing tests passed, exit 0, 32.122s.
After acceptance/docs: 103 tests passed, exit 0, 135.637s.

```sh
python3 -m unittest discover -s tests -p 'test_systura_typed_reviews.py'
```

14 new real-Git acceptance tests passed, exit 0, 87.805s. Includes mixed-schema
byte retention, both relations, retired sources, real branch/merge conflicts,
CLI JSON/exits, pending endpoints, historical validation, and publication guards.

```sh
python3 scripts/systura_relationships.py build
python3 scripts/systura_relationships.py check
```

129 relationships validated each, exit 0. Generated index unchanged.

```sh
python3 scripts/systura_review.py report > /tmp/task010-live-report.json
python3 scripts/systura_review.py check > /tmp/task010-live-check.json
```

Report exit 0; no clean field. Check exit 1, scope depends-on, clean false.
Both: 11 committed events, assessment_changes_pending false, pending [D16].
28 dependencies: 9 needs-review, 2 reviewed, 5 unassessed, 12 pending.
50 reconsiderations: 46 unassessed, 4 pending. No approvals inferred or authored.

```sh
python3 munera/open/010-systura-relation-aware-review-tooling/verify_artifacts.py --assessment-baseline /tmp/task010-assessments-before.json
git diff --check
```

Validator checks Systura/protocol/task Markdown word limits and relative file
links (not anchor semantics), plus the pre-pass SHA-256 assessment manifest.
The initial word-limit check caught an expanded systura.md exceeding the limit;
shortened prose without changing rules. Final counts/results recorded below.
All 11 live JSON files unchanged, no additions/deletions. Whitespace check exit 0.

The acceptance matrix maps every R11–R16 bullet. No concrete runtime/test/doc work
remains planned. Human review/acceptance and any commit remain outside this pass.
Retired-source governance blocking, normative-support tracking, abbreviation repair,
semantic validation, stable-worktree/cooperating-writer limits, and retained-ancestry
limits remain explicit; no universal satisfaction or measured benefit claim.

### Final re-verification and shared-worktree observation

Final full unittest rerun: **103 passed**, exit 0, **136.966s**. Relationship check:
129 validated, exit 0. Artifact validator: **64 Markdown files below 1,000 words,
243 local file links resolving**, 11 live assessment JSON files byte-identical,
exit 0. `git diff --check` exit 0; `git diff --cached --quiet` exit 0 (nothing staged).

During final verification, additional status-documentation edits appeared in the
shared worktree, not authored by this execution: protocol evolution requirements,
relationship docs, D10/D12, archived D13, and R10. Preserved them untouched; they
update unimplemented-status prose. They do not change the test results or assessment
bytes, but change live pending counts. The final read-only CLI rerun supersedes the
prior snapshot above: report exit 0, check exit 1; pending
[D10, D12, D13, D16, R10], 11 events, assessment_changes_pending false.
Dependencies: 24 pending, 2 reviewed, 1 unassessed, 1 needs-review (28 total).
Reconsiderations: 37 unassessed, 13 pending (50 total). No global report clean field.
Review shared-worktree documentation diffs along with this task before committing.

## 2026-11-13 — parent final review

Independent read-only runtime review found no actionable correctness, regression,
or security findings against R11–R16 / D17–D20. Parent reran all 103 Systura tests
successfully (134.984s), relationship check (129), and whitespace validation.
Parent authored and reviewed the concurrent status-documentation edits noted above:
R10 and its protocol counterpart, D10/D12, archived D13's current-status note,
relationship descriptions, and evolution/index navigation now describe implemented
behavior without implying completed live reviews. Historical assessment JSON is
unchanged. These status corrections explain the expanded pending proposition list;
they are not unexpected external edits. Task remains open and uncommitted.

## 2026-11-13 — user-authorized commit

User requested committing the verified implementation, tests, documentation, and
task artifacts. Task remains open for acceptance. No live assessment events were
created or changed. Earlier pending-state counts describe pre-commit verification.

## 2026-11-13 — accepted and closed

User requested “close 010” after implementation commit `b250f5d`. Moved this task
to munera/closed and removed its orchestration entry. Task-owned Systura propositions
remain active; closure does not retire them or approve live review streams. Deferred
policy and evidence limitations remain unchanged. No runtime changes accompany closure.
