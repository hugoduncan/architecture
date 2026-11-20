# Implementation notes

## 2026-11-19 — Task creation

- The user requested consolidation after task 023 closed at `ccaff6d`. Worktree
  inspection was clean; task 024 was the next unused task number.
- Existing tools each compose a Decisions parser and invoke `systura_cli.main`.
  That shared boundary owns early help, repository lookup, locking, journal admission,
  and JSON reporting. Maintenance recovery is selected through `args.operation`.
- The viewer adapter targets `systura_review.py` and inserts `decisions` before its
  six supported read operations. Both executable path and command group must migrate.
- Read the admission-observation and dispatcher-lock memories before planning.
  Their direct-observation requirements are included in verification scope.
- CLI-D4 explicitly describes a transitional interface. The plan requires a successor
  decision and retirement rather than editing its established choice in place.
- The design selects a thin unified routing component, with an explicit Entities
  modeling obligation. No new model identity has been allocated and no runtime
  implementation, model mutation, or test execution has occurred.

## 2026-11-19 — Architecture design review

- No architectural review feedback; the frozen scope is unchanged.
- `ramora/META.md` and `doc/architecture.md` are absent. Architecture context came
  from `AGENTS.md`, `ramora/system-design/INDEX.md` and its relevant decision,
  embodiment, and principle documents, plus the governing Systura records cited
  in the design. These are the source paths for later review turns.

## 2026-11-19 — Ambiguity design review

- Ambiguity review added 2 new design steps. T4 resolves help-path selection;
  P3 selects the Entities model identity and boundary. The follow-ups carry these
  decisions into `design.md`; no scope change or runtime implementation was made.

## 2026-11-19 — Inconsistency design review

- No new inconsistency review feedback. The two existing ambiguity follow-ups
  remain open; no duplicate steps or decision changes were needed.

## 2026-11-19 — Design follow-up handoff

- Help evidence: `scripts/systura_cli.py` currently detects help before parsing
  and prints one tool-level document. Preserve that early admission barrier when
  specifying T4's new help-depth behavior. `tests/test_systura_protocol_scope.py`
  supplies the existing help and Git-access checks, not proof of hierarchical help.
- Model evidence: consult `systura-entities-protocol/model-boundary.md` and
  `systura-entities-protocol/identifiers-and-references.md`. Check both
  `systura/entities/models-index.tsv` and `systura/entities/archived/models-index.tsv`,
  including retained Git occurrences, before allocating UCLI. Current catalog absence
  alone does not establish that an ID has never been used.

## 2026-11-19 — Design follow-ups completed

- Design sections now live under `design/`; read all four links from `design.md`
  for the complete contract. This keeps each file below the project word limit.
- `scripts/systura_cli.py::parser` currently registers only `--root` and repeated
  `--known-conflict` as value-taking globals. Help-depth recognition must stay aligned
  with that option grammar rather than recognize values as command words.
- Rechecked active/archived catalog history reachable through `git log --all`: only
  DCLI and SCLI were found. UCLI remains selected, not created. No runtime tests were
  run in this documentation-only pass.

## 2026-11-19 — Architecture review after design follow-ups

- Rechecked the split design, including T4 help selection and P3's UCLI model
  obligation, against the architecture principles and governing Systura records.
  No new actionable architectural feedback; no new design steps or scope changes.

## 2026-11-19 — Ambiguity review after design follow-ups

- No new actionable ambiguity feedback after T4 and P3 were applied to the design;
  no additional decisions, design steps, or scope changes.

## 2026-11-19 — Inconsistency review after design follow-ups

- No new actionable inconsistency feedback. The split design agrees with P1–P3,
  T1–T4, and the governing records, including the explicit replacement of CLI-D4.
  No additional decisions, design steps, or scope changes.

## 2026-11-19 — Review handoff

- These three re-reviews establish design-level findings only. `plan.md` and
  `steps.md` were deliberately not reviewed; agreement with the revised design
  remains for plan review. No runtime verification was performed in these passes.

## 2026-11-19 — Plan ambiguity review

- No new actionable ambiguity feedback. Reviewed `plan.md` and read-only `steps.md`
  against the full design and referenced source, tests, and contracts. No new design
  steps; no runtime tests were run.

## 2026-11-19 — Plan inconsistency review

- No new actionable inconsistency feedback across the task files. Used the shared
  ambiguity-review context; no intervening task changes were found. No new design
  steps; `steps.md` remained unchanged. No runtime tests were run.

## 2026-11-19 — Plan review handoff

- For slice 1, `tests/test_systura_direct_publication.py::DirectRecoveryTests.interrupted_change`
  constructs a journal from the current maintenance proposal and publisher helpers.
  Reusing it after consolidation alone does not establish pre-consolidation recovery
  evidence; retain its baseline journal bytes and expected restored bytes before changes.

## 2026-11-19 — Slice 1 complete

- Source baseline: `e43ddcbb9dd0494bdf52302450dea797e79170e5`; clean worktree.
  No separate actor-step worktree, PR, or handoff metadata was supplied.
- [Inventory](baseline-inventory.md) maps all 18 operations, parser validation,
  handlers, result scopes, tests, and caller/history classifications. Design remains
  unchanged. No runtime component, API, schema, or dependency was added.
- Baseline command: `python3 -m unittest tests.test_systura_protocol_scope
  tests.test_systura_operation_lock tests.test_systura_review
  tests.test_systura_maintain tests.test_systura_viewer_process
  tests.test_systura_viewer_contract`. Result: 102 tests, 140.547 seconds, exit 0,
  no failures. This is the focused baseline, not the full acceptance suite.
- Captured existing journal bytes and expected restored bytes before consolidation;
  see `tests/fixtures/systura/task024/PROVENANCE.md`. Real legacy recovery restored
  the capture's original working bytes and index.
- Added fixed-byte recovery and external-edit refusal tests without mocks.
  `python3 -m unittest tests.test_systura_retained_journal`: 2 tests, 0.317 seconds,
  exit 0. An initial import of nonexistent `Repository` failed; corrected to the
  existing `PinRepository` fixture before the passing run.
- Next slice: preserve separate command/operation destinations and recovery admission.
  Later migrate the retained-journal test's explicit legacy process command, but
  never regenerate its journal from post-consolidation code. No blocker found.

## 2026-11-19 — Slice 2 parser preparation

- Extracted `register_commands(parser)` in all three capability modules. It returns
  operation-name/parser mappings for later help routing. Review and maintenance
  expose `validate_arguments(args)` separately. Existing entry handling delegates
  to these functions; no execution boundary or operation behavior changed.
- Nested-parser tests use real argparse objects without mocks. They check separate
  group/handler selectors, defaults, recovery `--apply`, and semantic rejections.
- Verification: `python3 -m unittest tests.test_systura_parser_composition
  tests.test_systura_protocol_scope tests.test_systura_review
  tests.test_systura_maintain`: 61 tests, 109.399 seconds, exit 0, no failures.
- Design is unchanged. No new component, dependency, or result schema was added.
  The public router, T4 help, raw admission coverage, and removal of legacy entries
  remain in slice 2. Old entries remain temporarily for regression continuity;
  this pass does not establish the unified public interface.

## 2026-11-19 — Slice 2 unified router and help

- Added `scripts/systura.py`: parser paths select capability handlers directly under
  `systura_cli.main`. No subprocess forwarding or nested dispatch was introduced.
  Protocol/group selectors remain separate from command/operation handler fields.
- Shared invocation accepts a help-text callback. The router selects help from the
  composed parser paths and shared global names before repository admission. No
  dependency, result schema, lock path, or journal format changed.
- Real-process tests cover four help levels, T4 fallback/value/delimiter cases,
  semantic rejection, and Git-trace positive controls for all groups and a literal
  help operand. Tests use no mocks. No Clojure or Babashka code was changed.
- Verification: `python3 -m unittest tests.test_systura_unified_cli
  tests.test_systura_parser_composition tests.test_systura_protocol_scope`: 11 tests,
  7.938 seconds, exit 0. `python3 -m unittest tests.test_systura_review
  tests.test_systura_maintain`: 53 tests, 104.628 seconds, exit 0. No failures.
  A real working-tree `decisions review graph --state working` call returned
  `systura/2`, scope `complete`, no error, exit 0.
- P2's selected routing component now exists; its enduring Decisions record and UCLI
  model remain required in slice 5. Design is unchanged. Legacy executable routes
  remain temporarily; remove them and migrate callers in the remaining slices.
  All-operation fixture coverage and lock/journal admission evidence are still open.

## 2026-11-19 — Slice 2 all-operation process coverage

- Added `tests.test_systura_unified_operations`: explicit public command arrays for
  all 18 operations, real Git fixtures, result scope/effect checks, handler-specific
  payload checks, and byte/index preservation for reads and previews. No mocks,
  prefix-inserting adapters, runtime changes, dependencies, or new components.
- Recovery uses the fixed pre-consolidation journal bytes, not a newly generated
  journal. Restore uses a committed retired record; init-marker uses a new draft.
  These successful route checks supplement, not replace, operation regressions.
- Initial tests assumed incorrect read payload keys, allowed init on a committed ID,
  and allowed recovery without a journal. Corrected tests to the existing contracts.
  A second run exposed an unchanged fixture commit; it now permits an empty commit.
- Verification: `python3 -m unittest tests.test_systura_unified_operations
  tests.test_systura_unified_cli tests.test_systura_parser_composition`: 10 tests,
  5.574 seconds, exit 0, no failures. No Clojure/Babashka changes were needed.
- Design and selected decisions remain unchanged. Next: finish raw admission/barrier
  coverage and legacy-entry removal. Dedicated retained-journal conflict tests still
  need caller migration in slice 3. No blocker found.

## 2026-11-19 — Slice 2 raw admission matrix

- Added exact design help examples with both flags, all group help paths, repeated
  globals, missing values, parent fallback, and delimiter boundaries outside Git.
  Expanded raw rejection cases for selectors, aliases, misplaced globals, and
  semantic inputs. Empty Git traces verify no Git access for these cases.
- Real repository calls verify repeated root selection and literal help flags,
  option-like IDs, and group names after `--`; unknown IDs reach the handler unchanged.
  Repository bytes and index remain unchanged. No mocks or runtime changes.
- Corrected test assumptions: argparse accepts `--` before a group selector; the
  design does not require rejection there. Unknown-ID details are in the public
  error message, not an `error.id` field. No contract change was needed.
- Verification: `python3 -m unittest tests.test_systura_unified_cli
  tests.test_systura_unified_operations tests.test_systura_parser_composition`: 13
  tests, 10.164 seconds, exit 0, no failures after those test corrections.
- Design and decisions remain unchanged. No Clojure/Babashka changes or dependencies.
  Next: execution-time repeated conflict globals, lock/journal admission observations,
  then legacy-entry removal. The global/operand checklist item stays open until its
  remaining global cases are verified. No blocker found.

## 2026-11-19 — Slice 2 global values and admission barriers

- Real public processes now verify both repeated conflict files, separated/equals
  options, group names as file values, and resolution relative to caller cwd rather
  than repository root. Each assertion reaches the selected conflict error.
- Help and usage errors have empty Git traces with no barrier, a held lock, an
  unfinished journal, and both barriers. Valid calls for all three groups observe
  Git access and the expected success, writer-busy, or recovery-required result.
  Repository bytes/index and journal bytes remain unchanged. These test-owned locks
  establish admission order only, not production dispatcher lock ownership.
- Verification: `python3 -m unittest tests.test_systura_unified_cli
  tests.test_systura_unified_operations tests.test_systura_parser_composition`:
  15 tests, 18.187 seconds, exit 0. Initial run found a missing relationship index
  in the positive-control fixture; supplied its empty index, then reran successfully.
- No runtime, schema, dependency, component, or design change. No Clojure/Babashka
  changes were needed. Next: remove legacy public routes and migrate their callers;
  dispatcher ownership and recovery regression migration remain separate work.

## 2026-11-19 — Slice 2 legacy entry retirement

- Removed `main` and standalone `arguments` from all three capability modules.
  Parser registration, validators, and handlers remain available to the unified
  router. Direct file execution now fails with an internal-module diagnostic,
  including help and apply requests. No files were removed, so missing-file
  rejection is not applicable. Module guidance points to the unified entry.
- Real-process tests check rejection outside Git and inside a fixture repository,
  empty Git traces, and unchanged repository bytes/index. Imported modules expose
  capabilities but no legacy entry functions. No mocks, new components, dependencies,
  schemas, or design changes. Clojure standards were read; no Clojure code changed.
- Verification: `python3 -m unittest tests.test_systura_legacy_entries
  tests.test_systura_unified_cli tests.test_systura_unified_operations
  tests.test_systura_parser_composition`: 17 tests, 18.984 seconds, exit 0.
  The first run used RepoFixture as a context manager; corrected the test to use
  its existing unittest lifecycle before the passing run.
- Next slice must migrate old process commands and imported `main`/`arguments`
  calls, including protocol-scope tests and lock child programs. The old operation
  and viewer suites are not expected to pass until their planned caller migration;
  they were not run in this pass. Retained-journal fixture bytes are unchanged.

## 2026-11-19 — Slice 3 ownership and recovery

- Migrated lock, direct-publication, and retained-journal process calls to the
  unified entry. Both synchronized children now call `systura.main`; trace barriers
  pause real production execution without replacing handlers or acquiring test locks.
  Competing reads/maintenance are refused during recheck and write-result construction.
  Success, operation error, and process termination release ownership.
- Journal barriers now cover reads, maintenance preview/apply, and review apply.
  Validated recovery succeeds; fixed pre-consolidation bytes restore the tree/index
  without changing HEAD, and later edits retain all bytes and the journal. Fixture
  bytes were not regenerated.
- `PinRepository.run_cli` now selects `decisions review`. `scoped_args` accepts an
  optional group while remaining transitional for callers not yet migrated. Next
  slice must migrate the remaining helpers and operation/history suites; this pass
  does not establish their regression status.
- Verification: `python3 -m unittest tests.test_systura_operation_lock
  tests.test_systura_direct_publication tests.test_systura_retained_journal`: 28 tests,
  15.374 seconds, exit 0. `python3 -m unittest tests.test_systura_unified_cli
  tests.test_systura_unified_operations tests.test_systura_legacy_entries`: 15 tests,
  16.220 seconds, exit 0. No failures; `git diff --check` passed.
- No runtime, schema, dependency, component, or design change. No Clojure/Babashka
  changes were needed. No separate actor-step worktree or PR metadata was supplied.

## 2026-11-19 — Slice 3 operation and retained-history migration

- Migrated shared `Repo.cli`, review/maintenance suite helpers, and two raw history
  calls to `systura.py decisions review|maintain`. Existing assertions and real Git
  fixtures are unchanged. No mocks, runtime changes, dependencies, schema changes,
  or new components. Design remains unchanged; no Clojure/Babashka code changed.
- `python3 -m unittest tests.test_systura_review tests.test_systura_maintain`:
  53 tests, 113.776 seconds, exit 0.
- `python3 -m unittest tests.test_systura_capture tests.test_systura_status
  tests.test_systura_history tests.test_systura_graph tests.test_systura_revision
  tests.test_systura_revisions`: 93 tests, 77.914 seconds, exit 0. The first run
  exposed the two raw legacy history calls (one failure, one error); migrated them
  and reran the same complete set successfully.
- These suites retain capture, pending-state, revision/pin, historical provenance,
  maintenance publication, and preservation assertions. They are not full acceptance
  evidence. Remaining legacy helpers, Entities isolation, viewer migration, and model
  work remain listed in steps.md. No blocker or design deviation was found.

## 2026-11-19 — Slice 3 storage and model preservation

- Migrated storage-layout and model-migration process helpers to `systura.py` with
  explicit group selectors. Existing state/result assertions are unchanged. No runtime,
  schema, dependency, component, or design change; no Clojure/Babashka changes.
- Verification used `unittest.TestLoader.loadTestsFromModule` for
  `tests.test_systura_storage_layout` and `tests.test_systura_model_migration`, excluding
  only `test_viewer_adapter_reads_new_working_and_exact_old_occurrence` (slice 4).
  Final result: 20 tests, 34.129 seconds, exit 0. Two initial runs exposed leftover
  local `script` names after conversion to group selectors; corrected before rerun.
- `python3 -m unittest tests.test_systura_unified_cli`: 6 tests, 10.349 seconds,
  exit 0, including unsupported Entities/analysis rejection. `git diff --check` passed.
- Real Git/process tests compare complete results with absent versus malformed Entities
  data and preserve Entities bytes, index, and HEAD during Decisions maintenance.
  Retained layout/model metadata, literal content, revisions, and pins remain covered.
  No mocks were added. Full operation regression migration remains incomplete.
- Next slice: authoring/relationship/conflict helpers still use retired routes. The
  excluded storage-layout viewer case must run after adapter migration; do not treat
  this bounded run as full storage-layout or acceptance verification.


## 2026-11-19 — Slice 3 authoring and conflict migration

- BuildRepository now accepts a capability group rather than a legacy script path.
  Updated all its callers, authoring writer helpers, conflict recovery calls, and
  independent shell examples to the unified entry. Existing assertions are unchanged.
- Verification: `python3 -m unittest tests.test_systura_authoring
  tests.test_systura_conflicts tests.test_systura_pin tests.test_systura_init`:
  66 tests, 39.327 seconds, exit 0, no failures. `git diff --check` passed.
  Real Git/process checks retain preview/direct-apply, semantic rejection, capture,
  recovery, conflict input, and unrelated-byte/index/HEAD preservation evidence.
- No mocks, runtime changes, dependencies, components, or schema changes. Design
  and selected decisions remain unchanged. No Clojure/Babashka code changed.
- Next: catalog, decimal-limit, and line-ending process helpers still use retired
  routes. Audit imported dispatch callers as well. Full preservation and acceptance
  runs, viewer migration, and model work remain open. No blocker was found.


## 2026-11-19 — Slice 3 catalog and byte-boundary migration

- Migrated catalog, decimal-limit, and line-ending process calls to explicit unified
  groups, including raw catalog calls. Existing assertions are unchanged. Real Git
  tests retain catalog rejection, numeric limits, preview/apply, exact line-boundary
  preservation, and byte/index/HEAD checks. No mocks were added.
- Verification: `python3 -m unittest tests.test_systura_catalog
  tests.test_systura_decimal_limits tests.test_systura_line_endings`: 36 tests,
  55.984 seconds, exit 0, no failures. `git diff --check` passed.
- Imported-dispatch audit found remaining `module.arguments` calls in
  `test_systura_protocol_scope.py`; its process callers also need migration. Shared
  legacy path constants remain for that suite and legacy-entry rejection tests.
  The viewer launcher still creates a barrier at the old script path; migrate it
  with the viewer adapter in slice 4. These suites were not run in this pass.
- No runtime, schema, dependency, component, or design change. The design remains
  synchronized without edits. No Clojure/Babashka code changed. No separate actor-step
  worktree or PR metadata was supplied. No blocker was found.


## 2026-11-19 — Slice 3 protocol-scope migration

- Protocol-scope process tests now invoke the unified entry with explicit groups;
  parser checks use `systura.arguments`. Git-trace positive controls and admission,
  literal-operand, and repository-preservation assertions remain. `scoped_args` now
  requires a group; it can no longer generate the transitional command grammar.
- Verification: `python3 -m unittest tests.test_systura_protocol_scope
  tests.test_systura_unified_cli tests.test_systura_parser_composition
  tests.test_systura_legacy_entries tests.test_systura_pin tests.test_systura_init`:
  47 tests, 38.958 seconds, exit 0. An initial focused run found that unified and
  legacy tests import the trace-call helper; preserved its script parameter and
  reran successfully. No mocks were added. `git diff --check` passed.
- Legacy fixture path constants remain in safety-test selectors and the viewer
  barrier. Remove them after those consumers migrate; do not remove the generic
  trace helper's script parameter while legacy rejection tests need it.
- No runtime, component, schema, dependency, or design change. No Clojure/Babashka
  code changed. No separate actor-step worktree or PR metadata was supplied.
  Full preservation verification, viewer migration, and model work remain open.


## 2026-11-19 — Slice 4 viewer migration

- The viewer adapter now invokes `systura.py decisions review`; root and conflict
  globals remain before protocol selection. Migrated the real socket-barrier child
  and disposable launcher checkout. All six read contracts and errors are unchanged.
- Verification: `python3 -m unittest tests.test_systura_viewer_process
  tests.test_systura_viewer_contract tests.test_systura_viewer_preservation
  tests.test_systura_viewer_launcher tests.test_systura_storage_layout`: 60 tests,
  63.527 seconds, exit 0. This includes the previously excluded storage-layout
  viewer case. The first run had two import errors from an assumed fixture constant;
  corrected the barrier to use existing SCRIPTS before the complete passing rerun.
- No mocks, components, dependencies, schema changes, or design changes. No
  Clojure/Babashka code changed. No separate actor-step worktree or PR data was supplied.
- Next: remove remaining safety-test legacy-path selectors/constants and run full
  preservation verification. Maintained guidance, Decisions records, UCLI, and the
  final acceptance audit remain open; this run is not full task acceptance.


## 2026-11-19 — Slice 3 legacy fixture cleanup

- Safety tests now select capability groups directly instead of deriving them from
  retired script names. Removed REVIEW, MAINTAIN, and RELATIONSHIPS fixture constants;
  retained-journal calls use SCRIPTS directly. No consumers of those constants remain.
- Verification: `python3 -m unittest tests.test_systura_operation_lock
  tests.test_systura_direct_publication tests.test_systura_retained_journal
  tests.test_systura_legacy_entries`: 30 tests, 20.537 seconds, exit 0, no failures.
  Real dispatcher barriers and fixed journal bytes remain unchanged; no mocks added.
  `git diff --check` passed.
- No runtime, component, schema, dependency, or design change. No Clojure/Babashka
  code changed. No separate actor-step worktree or PR metadata was supplied.
- Next: run full preservation/history verification and audit maintained callers.
  Guidance, Decisions records, UCLI, and final acceptance remain open. This focused
  run does not establish full task acceptance.


## 2026-11-19 — Slice 3 preservation/history verification

- Source: `64cf12a2bb437622e86bb78ab8e047249f9737ea`. All 196 tests in the
  bounded preservation/history run pass, exit 0, 310.115 seconds, no skips or
  failures. [Verification record](preservation-verification.md) gives the exact
  command, covered guarantees, and limits. `git diff --check` passed.
- Existing real Git/process and state-based tests cover this slice; no new tests,
  mocks, runtime changes, components, dependencies, or schema changes were needed.
  Design and decisions remain unchanged. Clojure standards were read; no
  Clojure/Babashka code changed. No separate actor-step worktree or PR data was supplied.
- Next: audit remaining maintained callers against the baseline inventory, then
  complete the Decisions records, UCLI, and guidance. This run does not replace
  the final filesystem-discovered regression run or establish semantic approval.


## 2026-11-19 — Slice 4 caller audit complete

- Reconciled executable callers with the baseline inventory; see [caller-audit.md](caller-audit.md)
  for classifications and search scope. No additional caller changes were needed.
  Internal parser/proposal imports and intentional legacy rejection tests remain.
- Verification: `python3 -m unittest tests.test_systura_legacy_entries
  tests.test_systura_parser_composition tests.test_systura_unified_operations
  tests.test_systura_viewer_contract`: 30 tests, 14.444 seconds, exit 0, no failures
  or skips. No mocks or new tests were needed; `git diff --check` passed.
- Design and selected decisions remain unchanged. No runtime, schema, dependency,
  or component change; no Clojure/Babashka code changed. No separate actor-step
  worktree or PR metadata was supplied.
- Next: slice 5 Decisions allocation/replacement, UCLI source evidence and model,
  and maintained guidance. Do not treat the completed executable-caller audit as
  guidance acceptance or the final full regression run. No blocker was found.


## 2026-11-19 — Slice 5 allocation and source basis

- Checked 71 distinct current/legacy active/archived catalog blobs across 60
  catalog-changing commits reachable from all refs. CLI-D5/CLI-D6 are unused;
  CLI-D4 has only retained revision 1, so retirement next uses 2. See
  [allocation and source evidence](record-allocation-and-source.md) for method and limits.
- Selected existing committed baseline `f83d8a04e6636849c244dccc638dd9ae5514d6b4`
  for UCLI. Source inspection distinguishes guarded result construction from JSON
  serialization after lock release. Do not claim serialization is lock-protected.
- Design is unchanged. No records, runtime code, dependencies, or tests changed;
  no mocks or Clojure/Babashka changes. Verification was Git catalog/definition
  inspection and `git diff --check`, not a new runtime regression run.
- Next: author CLI-D5/CLI-D6 and retire CLI-D4 with unchanged incoming targets/pins.
  Recheck allocation if intervening model work occurs. UCLI creation and guidance
  remain open; shared dispatch has a stale “three entry points” docstring to fix.
  No blocker or separate actor-step worktree/PR metadata was supplied.

## 2026-11-19 — Slice 5 Decisions replacement

- Authored CLI-D5 (P1) and CLI-D6 (P2/P3), revision 1. No model changes occurred
  after the recorded allocation scan. Retired CLI-D4 through unified maintenance
  at revision 2; its choice is unchanged. Reindex and retire both returned exit 0.
- Reviewed navigation repairs: the closed task-023 link still targets CLI-D4 and
  retains its revision-1 evidence claim. No incoming reviewable CLI-D4 edges exist.
  CLI-D4 differs only in lifecycle revision and outgoing relative paths. CLI-D2,
  CLI-D3, and historical DCLI/SCLI content are unchanged.
- CLI-D5 Addresses CLI-R6/CLI-R14 and CLI-D6 Addresses CLI-R17 remain unassessed
  without pins. Their appropriateness review is unresolved, not implied by checks.
  Related to and Replaces links carry no pin-review stream. UCLI is not yet authored.
- Verification: `python3 scripts/systura.py decisions relationships check --state
  working`: exit 0, matching index, 187 nodes, 476 edges, 172 incomplete links
  (including the three new unassessed links). `python3 -m unittest
  tests.test_systura_maintain tests.test_systura_unified_operations`: 59 tests,
  95.445 seconds, exit 0, no failures. `git diff --check` passed. Real Git/process
  tests were reused; no mocks or new tests were needed for this record-only change.
- Design choices remain unchanged; navigation, plan, steps, and recorded disposition
  are synchronized. No runtime, dependency, schema, or Clojure/Babashka change.
  Next: recheck UCLI identity and author the bounded model, then migrate remaining
  guidance and run final acceptance verification. No blocker was found.


## 2026-11-19 — Slice 5 UCLI identity recheck

- UCLI is unused in current and reachable retained active/archived catalogs at
  `2b855edfe5652384dba523d6e674135accd84734`. The scan covered 1 catalog-changing
  commit and 2 distinct catalog blobs; supplementary retained-header inspection
  found only DCLI/SCLI. See record-allocation-and-source.md for method and limits.
- Verification: real Git object inspection and current catalog reads completed with
  exit 0; `git diff --check` passed. No runtime tests were needed for this evidence-only
  step. No model, code, schema, dependency, or historical model content changed.
- Design and selected decisions remain unchanged. Clojure standards and mock-free
  testing guidance were read; no Clojure/Babashka changes or mocks were needed.
- Next: author UCLI with the Entities field, vocabulary, relationship, storage,
  revision, and validation rules. Recheck identity if collection changes intervene.
  Model creation, guidance migration, and final acceptance remain open. No blocker
  or separate actor-step worktree/PR metadata was supplied.


## 2026-11-19 — Slice 5 UCLI authoring

- Authored independent UCLI revision 1: 9 entities and 19 local relationships.
  Direct callback contracts have their own identities; individual operations and
  publication internals remain excluded. No new runtime component was introduced.
- Source locators use f83d8a0. All five cited Python modules still match that baseline.
  The model explicitly separates guarded handler results from unguarded JSON output
  and exception-result construction. DCLI/SCLI bytes are unchanged.
- One-off read-only Python structural/source checks and Git preservation checks
  passed, exit 0; git diff --check passed. See ucli-verification.md for scope and
  limits. No runtime code, dependencies, schemas, mocks, or Clojure/Babashka changed;
  no runtime tests were required for this model-only slice.
- Design and selected choices remain unchanged. Next: migrate maintained guidance
  and orientation, then run final acceptance suites and reference audit. Existing
  Addresses links remain unassessed. No blocker or separate actor-step metadata.


## 2026-11-19 — Slice 5 guidance migration

- Migrated maintained CLI examples, result/help contract, viewer prerequisites, and
  orientation to explicit unified groups. Corrected the shared boundary docstring;
  runtime behavior is unchanged. Skills/workflows contain no old script references.
- Kept KAOS verification and CLI tooling-observation commands as dated historical
  evidence. Closed tasks, retained fixtures, and DCLI/SCLI model bytes are unchanged.
  UCLI source evidence remains tied to its recorded commit; the later shared-module
  change is a docstring only. Final repository-wide classification remains in slice 6.
- Verification: `python3 -m unittest tests.test_systura_unified_cli
  tests.test_systura_legacy_entries tests.test_systura_viewer_contract`: 27 tests,
  20.237 seconds, exit 0, no failures or skips. `git diff --check` passed. Existing
  real-process checks were sufficient; no new tests or mocks were needed.
- Design and selected decisions remain unchanged. No component, dependency, schema,
  or Clojure/Babashka change. No separate actor-step worktree or PR data was supplied.
  Next: run the filesystem-discovered acceptance suites and final reference audit;
  this focused run does not establish complete task acceptance. No blocker found.


## 2026-11-19 — Slice 6 acceptance complete

- Final discovered regression run: 358 tests, 389.762 seconds, exit 0. Separate
  viewer process/preservation/launcher run: 24 tests, 19.999 seconds, exit 0.
  No failures, errors, or skips. Exact modules, exclusions, reference classifications,
  acceptance mapping, and limits are in acceptance-verification.md.
- No code or test changes were needed. Existing real-process checks were reused;
  no mocks, dependencies, schema, component, or design changes. No Clojure/Babashka
  code changed. No separate actor-step worktree or PR data was supplied.
- Historical DCLI/SCLI bytes are unchanged. The three new Addresses links remain
  unassessed; tests do not establish approval or model/runtime conformance.
  Implementation work is complete; independent review and closure remain separate.

## 2026-11-19 — Implementation review

- Added 1 step to be addressed.

## 2026-11-19 — Review follow-up

- Addressed 1 review step. Disabled automatic argparse help in the shared Parser;
  all composed parsers retain help guidance but only the exact-token gate prints it.
  T4 is unchanged; no new component or design decision.
- Added raw malformed-help cases at all four depths and across all groups, outside
  Git and with lock/journal barriers. Exact help, literal operands, Git positive
  controls, and repository preservation remain covered. The new outside-Git test
  reproduced 32 failures before the fix. Help assertions now ignore line wrapping.
- `python3 -m unittest tests.test_systura_unified_cli
  tests.test_systura_unified_operations tests.test_systura_parser_composition
  tests.test_systura_legacy_entries tests.test_systura_operation_lock
  tests.test_systura_retained_journal tests.test_systura_viewer_process
  tests.test_systura_viewer_contract tests.test_systura_viewer_preservation
  tests.test_systura_viewer_launcher`: 69 tests, exit 0, no failures or skips.
  This focused run does not replace the earlier full acceptance run.

## 2026-11-19 — Implementation re-review

- No new actionable findings. Focused routing, admission, lock, recovery, and viewer
  verification passed: 69 tests, exit 0.

## 2026-11-19 — Test review

- Added 1 step to be addressed.


## 2026-11-19 — Test-review follow-up

- Addressed 1 review step. Help matrices now distinguish the exact command level,
  including parent fallback, and check protocol support, all groups and operations,
  and representative option/positional arguments without line-wrap dependence.
  Exit, stderr, and Git-trace checks remain, including repository barriers.
- Verification: `tests.test_systura_unified_cli`: 8 tests passed;
  protocol-scope, unified-operations, parser-composition, and legacy-entry suites:
  17 tests passed (`python3 -m unittest`, both exit 0). A read-only sensitivity
  experiment rejected 121 wrong-level or missing-guidance mutations of real process
  output. `git diff --check` passed. No runtime or design changes.

## 2026-11-19 — Test re-review

- No new actionable findings. Focused routing, admission, recovery, and viewer tests:
  76 passed, exit 0.

## 2026-11-19 — Test-shaper economy review

- Added 1 step to be addressed.

## 2026-11-19 — Test-shaper follow-up

- Addressed 1 review step. Reduced barrier calls from 452 to 108: 6 rejection
  cases and 6 exact-help cases × 4 barriers × 2 conflict inputs, plus 12 valid
  controls. All groups, both help flags, lock/journal precedence, Git traces,
  and preservation checks remain. Subtests identify arguments and conflict input.
  The full outside-Git grammar and exact-help matrices are unchanged.
- `python3 -m unittest tests.test_systura_unified_cli`: 8 tests passed, 11.221s.
  Barrier test plus protocol-scope, unified-operations, parser-composition, and
  legacy-entry suites: 18 tests passed, 16.340s. Both runs exited 0;
  `git diff --check` passed. No runtime, design, or component changes.

## 2026-11-19 — Test-shaper review after barrier-matrix reduction

- No new actionable findings. Focused routing, admission, recovery, and viewer
  verification at `4bf014d`: 76 tests passed, exit 0 (54.842 seconds).

## 2026-11-19 — Documentation review

- Added 2 steps to be addressed.

## 2026-11-19 — Documentation follow-up: viewer invocation

- Addressed 1 review step. Corrected the current route; launcher, result, and
  historical evidence limits are unchanged. Verified against ReadAdapter.read
  and viewer/README.md. The two focused tests named in the review step passed
  with `python3 -m unittest` (2 tests, exit 0). No runtime or design changes.

## 2026-11-19 — Documentation follow-up: Entities storage

- Addressed 1 review step. Distinguished the selected Markdown/TSV store from
  unimplemented Entities CLI operations. Checked the storage rules, family index,
  model catalog, and UCLI header; all five storage-section link targets exist.
  Protocol independence and runtime-conformance limits remain explicit.
  `git diff --check` passed. No runtime, model, or design changes.

## 2026-11-19 — Documentation re-review

- No new actionable findings. Focused help, legacy-entry, and viewer-adapter
  verification passed: 24 tests, exit 0.

## 2026-11-19 — Code-shaper review

- No new actionable findings. Focused routing, admission, recovery, and viewer
  verification passed: 76 tests, exit 0.

## 2026-11-19 — Closure

- Closed as completed on explicit user instruction after implementation, independent
  reviews, resolved review follow-ups, and knowledge extraction. All implementation
  and design checklist items are complete; no unresolved blocker is recorded.
- Knowledge extraction created exact-help and hierarchical-help memories and updated
  the admission-test memory in commits `ddfccaf`, `6234e16`, and `0c20565`.
- Moved the task to `munera/closed/024-single-systura-cli-entry-point/` and removed it
  from the active plan. Existing verification evidence and limits remain unchanged;
  the full acceptance suites were not rerun after every review follow-up.
- The three new Addresses links remain unassessed. Closure does not establish semantic
  approval, production readiness, Entities runtime conformance, or implemented Entities
  or analysis operations. No runtime changes or test reruns were made for this closure.
