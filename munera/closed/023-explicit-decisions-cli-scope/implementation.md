# Implementation notes

## 2026-11-19 — Task creation

- The user requested explicit Decisions protocol selection in the current CLI after
  committing CLI-D3 at `4027c1c`.
- Inspection found three public argument parsers using the shared invocation boundary
  in `scripts/systura_cli.py`. That boundary parses arguments before worktree lookup
  and locking; it handles help before argument parsing.
- `scripts/systura_viewer_process.py` constructs public review-tool invocations for
  six read operations. Its protocol argument must change with the public interface.
- The task design selects required positional `decisions` on the current entry points.
  Executable consolidation and Entities support remain out of scope.
- Design, plan, steps, and decision artifacts were created. No runtime changes or
  implementation verification have been performed.

## 2026-11-19 — Architecture design review

- No architectural review feedback. Scope remains unchanged; no new design steps.
- `ramora/META.md` and `doc/architecture.md` are absent. Architecture context came
  from `AGENTS.md`, `ramora/system-design/INDEX.md`, its principles and decisions
  overviews, and the governing CLI and viewer records. CLI-D3 permits an explicit
  migration; retaining three entry points in this bounded transition does not
  select a competing architecture. No task plan or execution steps were reviewed.

## 2026-11-19 — Ambiguity design review

- No ambiguity review feedback. No decision changes or new design steps.

## 2026-11-19 — Inconsistency design review

- No inconsistency review feedback. No decision changes or new design steps.

## 2026-11-19 — Review handoff

- The ambiguity review checked help precedence by inspecting `main` in
  `scripts/systura_cli.py`, not by executing commands. This source check is not
  runtime evidence for the new scoped interface.

## 2026-11-19 — Plan update and review

- Updated the plan and unchecked implementation checklist into six ordered slices.
  No implementation work or runtime verification was performed.
- Plan ambiguity review treated `steps.md` as read-only after drafting. No actionable
  ambiguity was found. Local links and named test modules exist; `git diff --check`
  passed.
- Design inconsistency review found no internal conflict or conflict with CLI-D2/D3,
  CLI-R1/R6/R14/R16/R17, EM-D1, VIEW-R15/R16, or the current result contract.
  The design explicitly distinguishes the target syntax from current implementation.
- Non-blocking interpretation: the existing help scan takes precedence over invalid
  arguments before `--`; the plan preserves it. The three entry points remain an
  explicit transition, not full delivery of CLI-D3. No design change is needed.

## 2026-11-19 — Shared plan-review, turn 1

- No new actionable ambiguity feedback after checking the plan and read-only steps
  against the parser, dispatcher, viewer adapter, relevant tests, and result contract.
  Prior findings remain unchanged; no design steps added. Source review only.

## 2026-11-19 — Shared plan-review, turn 2

- No new actionable inconsistency feedback across the plan, read-only steps, design,
  decision records, and prior review notes. No design steps added.

## 2026-11-19 — Review handoff paths

- For caller migration, preserve
  `tests/test_systura_direct_publication.py::test_direct_publication_keeps_operation_lock_through_recheck_and_result`:
  its embedded child program pauses the dispatcher at publication recheck and write
  result construction. `tests/test_systura_operation_lock.py` alone does not cover
  both phases. The ownership rationale is in
  `mementum/memories/cli-lock-tests-must-exercise-dispatcher-ownership.md`.

## 2026-11-19 — Slice 1: inventory and baseline

Baseline: `0940aff`; clean worktree before this pass. No actor-step metadata or
alternate worktree was supplied. This pass used the named task in the current
worktree. No runtime code, dependencies, or design choices changed.

### Classified migration inventory

Searched tracked files with `git grep` for all three entry-point names, imports,
`main`/`arguments` calls, subprocess calls, and argument builders. Also searched
hidden `.psi` content with `rg --hidden`, and inspected the shared dispatcher,
viewer argument construction, and embedded lock-test programs.

- **Runtime boundary:** `scripts/systura_cli.py`; the `arguments` functions and
  help in `systura_review.py`, `systura_maintain.py`, and
  `systura_relationships.py`. Keep operation destinations unchanged.
- **Viewer caller:** `scripts/systura_viewer_process.py`, `ReadAdapter.read`.
  Insert the selector after repeated conflict options. Exact argument assertions
  are in `tests/test_systura_viewer_process.py` (conflicts and literal IDs).
  `tests/systura_viewer_barriers.py` forwards/reports arguments; the launcher test
  installs that barrier at the public script path. Preserve these process tests.
- **Shared test callers:** `tests/systura_fixtures.py` has three builders (`cli`
  and two `run_cli` implementations). Their consumers need no blanket operation
  string replacement.
- **Local builders and raw calls:** `tests/test_systura_authoring.py` (including
  embedded shell commands), `test_systura_catalog.py`,
  `test_systura_direct_publication.py`, `test_systura_line_endings.py`,
  `test_systura_maintain.py` (including a direct review call),
  `test_systura_model_migration.py`, `test_systura_operation_lock.py`, and
  `test_systura_storage_layout.py`. `test_systura_review.py` also names the public
  entry point. Inspect raw invalid-invocation cases separately when migrating.
- **Embedded dispatcher programs:** operation-lock tests call
  `cli.main(review.arguments, ...)`; direct-publication tests call `review.main`.
  Both need scoped arguments. Preserve the latter test's publication-recheck and
  result-construction pauses. The imported `maintain.proposal` in recovery tests
  is an internal proposal call, not an invocation to rewrite.
- **Maintained guidance:** `systura/decisions/relationships.md`,
  `systura/decisions/systura-cli/result-contract.md`, and the protocol model's
  `revision-tooling.md`, `navigation-maintenance.md`, and
  `working-with-versions.md`; also `viewer/README.md`. Script-name-only references
  need context review, not automatic insertion of an argument. Update orientation
  in the later guidance slice, once runtime support exists.
- **Retained evidence:** closed Munera tasks; the DCLI/SCLI Entities trial models;
  `systura/decisions/kaos-skill/verification.md`; and
  `systura/decisions/systura-cli/tooling-observations.md` (explicit `e0cc082`
  inspection baseline). Preserve their recorded commands. The catalog module's
  comment naming review rechecks is not an executable caller.
- **No direct entry-point references found:** `skills/`, `.psi/`, and `ramora/`.
  Repeat the search after migration to catch other argument-building forms.

### Verification and next slice

Ran exactly:

```sh
python3 -m unittest tests.test_systura_review tests.test_systura_maintain tests.test_systura_operation_lock tests.test_systura_viewer_process tests.test_systura_viewer_contract
```

Exit 0: **96 tests passed in 122.863 seconds**. No pre-existing failure was found
in this bounded baseline. This is evidence for the old interface only, not the new
syntax or full conformance. Tests used existing real-process/repository coverage;
no mocks or new tests were added. Clojure standards were read; this slice changes
no Clojure or Babashka code.

Next: slice 2 must migrate valid CLI test calls with the parser change so safety
tests still reach their intended operations. Keep viewer migration as slice 3;
viewer tests can fail between those two commits. No blocker or plan deviation.
`git diff --check` passed before committing this slice; only task evidence and
slice-1 checklist state changed. The slice commit is discoverable in this file's
Git history as `docs: record task 023 caller inventory and baseline`.


## 2026-11-19 — Slice 2: required protocol boundary

- Added the required nested `decisions` parser within the existing shared CLI
  module. Operation destinations and result envelopes are unchanged. Help retains
  its pre-delimiter precedence and now describes the breaking grammar and limits.
  No new component or dependency was introduced; no Clojure code changed.
- Migrated CLI fixtures, local builders, and embedded dispatcher programs.
  `scoped_args` is test-only and places the selector after leading global options;
  raw protocol tests bypass it. Additional callers found during verification were
  conflict recovery and decimal-limit tests.
- Added real-process rejection/help tests outside Git and with a held lock, invalid
  journal, and absent/malformed conflict inputs. Checked repository/index bytes,
  journal bytes, stable lock identity, and no lock creation on fresh rejection.
  Parser checks preserve repeated globals and literal IDs after `--`.
- Verification: `python3 -m unittest` with modules
  `tests.test_systura_protocol_scope`, `tests.test_systura_review`,
  `tests.test_systura_maintain`, `tests.test_systura_operation_lock`,
  `tests.test_systura_conflicts`, `tests.test_systura_direct_publication`,
  `tests.test_systura_catalog`, `tests.test_systura_model_migration`,
  `tests.test_systura_authoring`, and `tests.test_systura_line_endings`: exit 0,
  156 tests in 200.049 seconds. After extending malformed-conflict coverage and
  migrating the decimal caller, protocol-scope and decimal-limit suites passed:
  exit 0, 6 tests in 7.233 seconds. `git diff --check` passed.
- An initial combined run exceeded its 200-second tool timeout. Smaller runs
  exposed missed callers and a test that omitted recovery's required `--apply`;
  these were corrected. This was not an external blocker.
- Next slice: viewer invocation construction is intentionally unchanged. The
  storage-layout suite's viewer-adapter test currently fails because that caller
  lacks `decisions`; migrate it through the production adapter in slice 3. The
  other 16 storage-layout tests passed in the diagnostic run. Do not treat this
  intermediate commit as full task acceptance or complete CLI-D3 delivery.

## 2026-11-19 — Slice 3: viewer migration

- `ReadAdapter.read` now places `decisions` after all global options and before
  the fixed operation. Read parameters, literal-ID delimiter, decoder, and result
  schema are unchanged. No new component, dependency, or Clojure code was added.
- Reused real-process coverage for all six reads, Working/HEAD, status `--all`,
  known conflicts, busy locks, unfinished journals, and process errors. Extended
  literal-ID coverage with `decisions` and `entities`; both remain data. Updated
  exact argument checks and added index preservation to the six-read contract test.
  No mocks were introduced.
- Verification: `python3 -m unittest tests.test_systura_viewer_process
  tests.test_systura_viewer_contract tests.test_systura_viewer_preservation
  tests.test_systura_viewer_launcher`: exit 0, 43 tests in 28.213 seconds.
  Repository tree, HEAD, and index preservation checks passed.
- Additional verification: `python3 -m unittest tests.test_systura_storage_layout`:
  exit 0, 16 tests in 23.172 seconds. The prior viewer-adapter failure is resolved.
  This corrects the prior diagnostic note's implied 17-test total; the current
  module runs 16 tests. This run does not complete slice 4's new isolation coverage.
- Next: slice 4 must add absent/malformed Entities isolation evidence and run the
  safety regression set. Guidance and the enduring transition decision remain
  pending. No blocker or design deviation. `git diff --check` passed; only the
  adapter, its tests, task artifacts, and current orientation changed.

## 2026-11-19 — Slice 4: safety and protocol isolation

- Added a real-process storage-layout test that compares complete read, preview,
  and apply results with absent Entities storage and malformed unrelated Entities
  files. The same root and HEAD permit exact result comparison without filtering
  provenance. Graph, validate, relationship check/build, maintenance reindex, and
  material revision results and published Decisions bytes match. Preview preserves
  the tree; apply preserves HEAD, index entries, and exact Entities bytes.
- The first regression run found two raw history calls missed by slice 2 (shallow
  clone and actual-repository resolution). Added explicit `decisions` to both;
  they now reach history checks instead of failing with usage errors.
- Verification: the new test alone passed (exit 0, 1 test, 5.235 seconds). Ran:

  ```sh
  python3 -m unittest tests.test_systura_direct_publication tests.test_systura_operation_lock tests.test_systura_capture tests.test_systura_authoring tests.test_systura_pin tests.test_systura_revision tests.test_systura_revisions tests.test_systura_maintain tests.test_systura_history tests.test_systura_status tests.test_systura_conflicts tests.test_systura_storage_layout tests.test_systura_review
  ```

  Initial run: exit 1, 228 tests, one failure and one error from the missed callers.
  After migration: exit 0, **228 tests in 233.013 seconds**, no failures or skips.
  Existing checks cover preview/write envelopes and scopes, unstaged publication,
  explicit recovery and journal barriers, dispatcher-owned locks through recheck
  and result construction, capture, pins/revisions, conflicts, and preservation.
- No runtime semantics, schema, dependency, component, or design choice changed.
  Tests use real repositories and processes, without mocks. Clojure standards were
  read; no Clojure or Babashka files changed. No blocker or scope deviation.
- Next: slice 5 must migrate maintained guidance and record P1 in the CLI model.
  Slice 6 still requires the full bounded acceptance run and evidence mapping.
  These checks do not establish semantic approval, full conformance, or completion
  of CLI-D3. `git diff --check` passed; the slice diff contains only tests, task
  evidence, and task-plan orientation. Commit: `test: verify scoped Decisions safety and Entities isolation`.


## 2026-11-19 — Slice 5: guidance and transition record

- Migrated the maintained command guides, relationship guide, result contract, CLI
  orientation, and viewer instructions. Globals precede `decisions`; operation
  arguments follow the operation. Viewer launch syntax is unchanged. Design and
  plan now distinguish the implemented interface from the original starting state.
- Recorded P1 as CLI-D4 revision 1. Index search and retained-index history found no
  prior CLI-D4 allocation. CLI-D2/D3 inspection found no competing choice: this is
  a bounded transition, not replacement of either decision. Its two Related to
  links state context only; no pins, existing definitions, or revisions changed.
  No new component, dependency, or Clojure/Babashka code was introduced.
- Repeated tracked invocation searches and hidden Markdown searches across scripts,
  tests, skills, `.psi`, Ramora, viewer, and Systura. Remaining unscoped commands in
  Systura are retained KAOS verification and CLI tooling observations. DCLI entity
  references describe historical source symbols. Closed tasks and historical models
  are unchanged. Test helpers inject the selector; raw negative tests intentionally
  omit it. Help without a selector remains valid. No active compatibility alias is
  documented. Full caller regression remains slice 6 work.
- Verification (all exit 0): `python3 scripts/systura_maintain.py decisions reindex
  --non-material --apply` changed only the two derived indexes; relationship
  `check --state working` and review `validate --state working` reported 185 nodes,
  468 edges, and 169 existing incomplete pins. Those pins remain unassessed.
  `python3 -m unittest tests.test_systura_protocol_scope` passed 4 tests in 5.014s,
  using real processes without mocks. No new tests were needed for documentation.
  `git diff --check` passed. Diff inspection confirmed no historical-evidence edits,
  automatic staging, schema changes, or unsupported feature claims.
- Next: run slice 6's full expanded CLI regression and four viewer-boundary suites;
  record acceptance mapping and limits. No blocker or design deviation. This slice
  does not establish semantic approval, protocol conformance, or full CLI-D3 delivery.
  Commit: `docs: migrate scoped Decisions guidance and record CLI-D4`.


## 2026-11-19 — Slice 6: acceptance verification

- Baseline: `a396bbb`, clean worktree and index. Used the named task in the current
  worktree; no actor-step metadata or alternate worktree was supplied. No runtime,
  schema, dependency, component, or decision changes were needed. Clojure standards
  were read; no Clojure/Babashka code changed. Existing real-process/repository tests
  were sufficient; no mocks or new tests were added.
- Exact filesystem-expanded bounded command:

  ```sh
  python3 -m unittest tests.test_systura_authoring tests.test_systura_capture tests.test_systura_catalog tests.test_systura_conflicts tests.test_systura_decimal_limits tests.test_systura_direct_publication tests.test_systura_directory_modes tests.test_systura_graph tests.test_systura_history tests.test_systura_index_modes tests.test_systura_init tests.test_systura_line_endings tests.test_systura_maintain tests.test_systura_model_migration tests.test_systura_navigation tests.test_systura_operation_lock tests.test_systura_pin tests.test_systura_protocol_scope tests.test_systura_review tests.test_systura_revision tests.test_systura_revisions tests.test_systura_status tests.test_systura_storage_layout tests.test_systura_viewer_contract
  ```

  Completed with exit 0: **337 tests in 416.178 seconds**, no failures or skips.
  The first foreground attempt ended with tool exit 137 and no test summary; it
  is not counted as a passing run. The complete rerun used a background process
  with a captured log to avoid the tool execution limit.
- Viewer command:

  ```sh
  python3 -m unittest tests.test_systura_viewer_process tests.test_systura_viewer_contract tests.test_systura_viewer_preservation tests.test_systura_viewer_launcher
  ```

  Foreground execution: exit 0, **43 tests in 31.049 seconds**, no failures or skips.
  An earlier background execution ran 43 tests in 72.368 seconds with four Ctrl-C
  shutdown timeout errors (exit 1). Background shell signal inheritance can disable
  SIGINT; the same unmodified suites passed in the foreground. Use foreground
  execution for launcher shutdown checks. No browser asset or browser caller changed,
  so no additional browser smoke matrix was needed.

### Acceptance mapping

| Criterion | Evidence |
|---|---|
| 1 — explicit selection and retained operation semantics | `test_systura_protocol_scope` exercises all three entry points; `test_systura_direct_publication`, authoring, and maintenance suites exercise reads, preview/apply families, and explicit recovery. |
| 2 — early structured rejection | Protocol grammar/admission tests cover outside-Git rejection, busy lock, unfinished journal, absent/malformed conflict files, unchanged tree/index/journal, stable lock identity, and no new lock on fresh rejection. |
| 3 — help and grammar | Protocol grammar tests cover top-level/scoped/operation help, help precedence, repeated globals, misplaced arguments, and literal operands after `--`; viewer real-read tests confirm option-like and protocol-like IDs remain data. |
| 4 — contracts and viewer reads | Viewer `test_fixed_read_table_matches_real_cli` compares all six reads through real processes, including status `--all`, history and resolve; process and contract suites cover unchanged `systura/2`, conflicts and error handling. Production diff adds no result fields. |
| 5 — safety regressions | Bounded suites cover dispatcher-owned locks through publication/result construction, capture, conflicts, pins/revisions, retained history, journals/recovery, unstaged writes, and unrelated-file preservation. Viewer preservation and launcher suites also pass. |
| 6 — maintained guidance and historical evidence | Slice-5 classified search plus full `0940aff..a396bbb` diff inspection: maintained commands use positional scope; no closed-task or historical DCLI/SCLI evidence changed. Breaking syntax and unsupported features are explicit. |
| 7 — Entities independence | Storage-layout `test_scoped_results_are_identical_without_or_with_malformed_entities` compares complete results and Decisions bytes for reads and preview/apply; unrelated Entities bytes remain unchanged. Help explicitly excludes Entities and analysis. |
| 8 — decisions and limits | P1 is recorded as CLI-D4; T1–T3 remain unchanged. No new component is introduced. CLI-D3 executable consolidation remains separate work. |

- Reviewed the complete task implementation diff from `0940aff` through `a396bbb`:
  changes are limited to the selected argument boundary, maintained callers/guides,
  tests, transition record/indexes, and orientation/task evidence. No historical
  evidence, existing definition revision/pin, or result schema was rewritten.
  Git status and index were clean after verification, before task evidence edits:
  no CLI operation staged repository changes. Both range and working-tree
  `git diff --check` passed.
- All implementation checklist items are complete. No blocker or remaining concrete
  implementation slice is known. This is bounded prototype evidence, not protocol
  conformance, semantic approval, production readiness, or full CLI-D3 delivery.
  Independent review and closure are not performed by this pass. Commit this slice
  as `docs: complete task 023 acceptance verification`; its SHA is in Git history.

## 2026-11-19 — Independent implementation review

- No new actionable issues; no follow-up steps added. Focused protocol-scope,
  direct-publication, operation-lock, storage-layout, and four viewer-boundary
  suites passed: 90 tests, exit 0. Task-range `git diff --check` passed.

## 2026-11-19 — Independent test review

- Added 2 steps to be addressed.

## 2026-11-19 — Review follow-up: Git observation

- Addressed 1 review step. Real per-process Git traces are empty for invalid
  selections and help, outside Git and at repository barriers, on all three entry
  points. Valid scoped controls record `rev-parse` on each entry point.
- `python3 -m unittest tests.test_systura_protocol_scope`: exit 0, 5 tests passed.
  `git diff --check` passed. No runtime or design changes.

## 2026-11-19 — Review follow-up: valid negative-case operands

- Addressed 1 review step (2 total). Operation tuples now include `recover --apply`
  throughout protocol-negative and misplaced-global cases. A separate test checks
  rejection of scoped recovery without `--apply`. Git-observation step: `91566cb`.
- `python3 -m unittest tests.test_systura_protocol_scope`: exit 0, 6 tests passed.
  `git diff --check` passed. Only tests and task evidence changed; no blockers.

## 2026-11-19 — Test-review follow-up verification

- Both prior test-review findings are resolved; no new actionable issues found.
  Protocol-scope, storage-layout, viewer-process, and viewer-contract suites passed:
  60 tests, exit 0.

## 2026-11-19 — Independent documentation review

- Added 2 steps to be addressed.

## 2026-11-19 — Documentation-review follow-up: main README

- Addressed 1 review step: documented scoped invocation, help, and unsupported
  features in the main README. Checked the example and link against the current
  command contract; `git diff --check` passed. Documentation only; no tests run.

## 2026-11-19 — Documentation-review follow-up: viewer summary

- Addressed 1 review step (2 total): documented all six scoped adapter reads,
  unchanged launch/results, and historical evidence limits. Checked against
  `ReadAdapter.read` and the current command contract; `git diff --check` passed.
  Documentation only; no tests run or blockers. README step commit: `aaa366e`.

## 2026-11-19 — Documentation-review follow-up verification

- Both prior documentation findings are resolved; no new actionable issues found.
  Protocol-scope tests passed: 6 tests, exit 0.

## 2026-11-19 — Code-shaper review

- No new actionable issues. Focused protocol-scope, storage-layout, viewer-process,
  and viewer-contract suites passed: 60 tests, exit 0.

## 2026-11-19 — Closure

- Closed as completed on explicit user instruction after implementation, independent
  reviews, review follow-ups, and knowledge extraction. All checklist items are complete;
  no unresolved blocker is recorded.
- Moved the task to `munera/closed/023-explicit-decisions-cli-scope/` and removed it
  from the active plan. Existing verification evidence and limits remain unchanged.
- Closure does not claim full CLI-D3 delivery, Entities support, cross-protocol
  analysis, protocol conformance, or semantic approval. No runtime changes were made
  and no tests were rerun for this administrative closure.
