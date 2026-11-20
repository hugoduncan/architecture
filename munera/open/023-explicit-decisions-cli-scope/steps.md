# Implementation steps

All items are implementation work. Planning and source inspection do not complete
these items. Record verification and commit references in
[implementation.md](implementation.md) as each slice completes.

## Slice 1 — Inventory and baseline

- [x] Record a classified inventory of all three script names, imported entry points, argument builders, and embedded process calls in scripts, tests, skills, `.psi`, viewer, Ramora, and current Systura guidance; identify retained evidence that must not change.
- [x] Run `python3 -m unittest tests.test_systura_review tests.test_systura_maintain tests.test_systura_operation_lock tests.test_systura_viewer_process tests.test_systura_viewer_contract`; record baseline results and distinguish pre-existing failures from task changes.

## Slice 2 — Required protocol boundary

- [x] Add the required `decisions` parser boundary in `scripts/systura_cli.py` and attach the existing operation parsers in all three entry points; verify parsing retains operation destinations and rejects misplaced global options before repository lookup.
- [x] Update the three entry-point help texts with global-options/`decisions`/operation grammar, breaking-syntax notice, and unsupported Entities/analysis limits; verify top-level, scoped, and operation help outside Git.
- [x] Migrate shared fixtures, local CLI test builders, parser calls, and embedded dispatcher programs from the inventory; retain explicit raw calls for intentionally missing or invalid protocol selectors.
- [x] Add raw process tests for all three entry points covering no arguments, missing/unknown/unsupported/misplaced protocol, legacy operations, `--protocol`, and valid `decisions` with an invalid operation; assert one `systura/2` JSON usage error and exit 2 outside Git.
- [x] Extend admission-order tests to repeat invalid selections with a busy lock and an unfinished journal, including invalid conflict-file inputs; assert usage wins and repository/index/journal bytes and existing lock identity remain unchanged, with no lock file created for rejection in a fresh repository.
- [x] Add grammar tests for ordered `--root` and repeated `--known-conflict`, misplaced globals, and literal operands after an operation's `--`, including `decisions`, `entities`, and `--help`; verify operands reach the operation unchanged rather than selecting a protocol or help.
- [x] Add help-precedence tests for `-h` and `--help` before `--` beside invalid arguments and with repository barriers; assert informational success without repository admission, and retain non-help behavior for `--help` after the delimiter.
- [x] Run the changed CLI parser/process suites and operation-lock suite; record results that show valid scoped calls reach their intended operations rather than fail with usage errors.

## Slice 3 — Viewer migration

- [x] Insert `decisions` into `ReadAdapter.read` after all global options and before the operation; update exact argument assertions without changing read parameters or decoding.
- [x] Extend real-process adapter coverage for graph, node, validate, status, history, and resolve, including status `--all`, known conflicts, and literal IDs; verify the unchanged envelope and existing CLI-error handling.
- [x] Run `python3 -m unittest tests.test_systura_viewer_process tests.test_systura_viewer_contract tests.test_systura_viewer_preservation tests.test_systura_viewer_launcher`; record results and repository-preservation evidence.

## Slice 4 — Safety and protocol isolation

- [x] Run scoped representative review reads and authoring preview/apply, relationship check/build preview/apply, and maintenance reindex preview/apply/recovery in temporary repositories; assert effects, operation scopes, defaults, JSON fields, and unstaged publication remain unchanged using existing integration suites.
- [x] Extend storage-layout coverage to run representative Decisions reads and preview/apply with no Entities store and with malformed unrelated Entities content; assert identical Decisions results apart from repository provenance and unchanged Entities bytes.
- [x] Run existing direct-publication, operation-lock, capture, authoring, pin, revision, maintenance, history, status, conflicts, and storage-layout suites; retain tests of dispatcher-owned locking through publication and result construction, recovery barriers, revisions/pins, and unrelated-file preservation.

## Slice 5 — Guidance and decision record

- [x] Update each maintained caller and command guide from the inventory, including revision-tooling, navigation-maintenance, working-with-versions, current result guidance, and viewer instructions where applicable; verify each new example has globals before `decisions` and operation arguments after the operation.
- [x] Record P1's bounded positional transition in the enduring CLI decision model after duplicate/conflict checks; use the protocol's definition, revision, and relationship rules, regenerate required indexes, and link its disposition from `project-decisions.md` without changing CLI-D3's meaning or claiming relationship approval.
- [x] Reconcile `task-decisions.md` with implemented choices and check that no new component was introduced; if one was necessary, record its creation decision and model it before acceptance.
- [x] Update current CLI orientation and `mementum/state.md` to state that explicit Decisions selection is implemented but executable consolidation, Entities, and analysis are not; preserve historical DCLI/SCLI trial descriptions and prototype maturity.
- [x] Repeat the invocation search and record the disposition of remaining old syntax; verify that retained historical evidence was not rewritten and active instructions do not rely on compatibility aliases.

## Slice 6 — Acceptance review

- [x] Run the bounded regression set with `python3 -m unittest`: all filesystem-discovered `tests/test_systura_*.py` modules excluding `test_systura_viewer_*`, plus `tests.test_systura_viewer_contract`; record the exact expanded module list, exit code, count, and failures rather than assuming the task-022 count still applies.
- [x] Rerun the four viewer-boundary suites listed in slice 3 after all caller and guidance changes; record any additional existing smoke test needed by an affected caller, without adding a browser feature matrix.
- [x] Map each of design acceptance criteria 1–8 to concrete test or inspection evidence in `implementation.md`, including early rejection, isolation, unchanged contracts, and explicit limits on conformance, approval, and CLI-D3 completion.
- [x] Run `git diff --check` and review the complete task diff and Git status for unrelated edits, historical-evidence changes, accidental staging by CLI operations, schema changes, and unsupported feature claims; record the outcome and commit the completed slice.

## Test-review follow-up

- [x] Strengthen `tests/test_systura_protocol_scope.py` to detect repository access before argument rejection or help. The current outside-Git assertions cannot distinguish parser rejection from `catalog.worktree_root` rejection: both return `usage`, exit 2, and a null repository. The busy-lock and unchanged-file checks also permit an early read-only Git lookup. Use real Git tracing (as in `tests/systura_viewer_barriers.py`) or equivalent observation, without replacing collaborators, and assert no Git invocation for invalid selections and help across all three entry points. Include a valid scoped call as a positive control for the observation.
- [x] Make each protocol-negative case otherwise valid in `tests/test_systura_protocol_scope.py`. `ENTRIES` selects maintenance `recover`, but `invalid(operation)` omits its required `--apply`. If protocol rejection regresses, recovery's separate apply check can still produce the expected usage error and conceal the defect, including misplaced-global cases. Use a valid operation argument tuple such as `recover --apply`, then vary only the protocol/global placement under test; retain separate coverage for missing operation arguments.

## Documentation-review follow-up

- [x] Update `systure-README.md` (the main Systura README), under bundled tools or CLI migration, to describe the required positional `decisions` selector after global options and before the operation. Its migration summary currently stops at task 022. Include a scoped example and state that unscoped operations are rejected, help remains available without a selector, and executable consolidation, Entities operations, and analysis remain unimplemented. Link to the current command contract rather than duplicate its full reference.
- [ ] Update `ramora/systura-viewer.md` under CLI migration to describe task 023's invocation change. The summary currently covers tasks 019–022 but omits the required `decisions` selector and the viewer adapter migration. State that all six public reads now insert the selector after global options, while viewer launch syntax and `systura/2` read results remain unchanged. Keep historical verification claims separate from this current behavior.
