# Steps

Follow [plan.md](plan.md) in slice order. Record commands, outcomes, source commits,
and limits in [implementation.md](implementation.md); tick items only with evidence.
Commit each completed implementation step with its evidence. Planning does not
complete these items.

## Slice 1 — Inventory and baseline

- [x] Record an 18-operation matrix from the design to current parsers, validators, handlers, result scopes, and regression tests.
- [x] Inventory maintained raw/imported callers, embedded child programs, fixtures, viewer arguments, skills/workflows, and guidance; classify historical references separately.
- [x] Run `python3 -m unittest tests.test_systura_protocol_scope tests.test_systura_operation_lock tests.test_systura_review tests.test_systura_maintain tests.test_systura_viewer_process tests.test_systura_viewer_contract`; record baseline commit, counts, exit status, and failures.
- [x] Identify or capture an existing-format unfinished-journal fixture before consolidation; record its source baseline and expected recovered bytes.

## Slice 2 — Unified routing and admission

- [x] Separate review parser registration and argument validation from entry handling; verify unchanged defaults and semantic rejection cases.
- [x] Separate maintenance parser registration and validation from entry handling; verify `args.operation` and mandatory recovery `--apply` behavior.
- [x] Separate relationships parser registration from entry handling; verify check/build arguments and handler fields.
- [x] Add `scripts/systura.py` with explicit protocol/group routing to capability handlers under the shared invocation boundary; verify no subprocess forwarding or nested dispatch.
- [x] Implement T4 help selection at all four levels from shared command/global definitions; verify it completes before repository admission.
- [x] Add raw process cases for all 18 operation paths using valid fixtures; assert each reaches the intended handler and retains its result scope.
- [x] Add outside-Git help tests for every design example, both help flags, separated/equals global values, repeated globals, missing values, parent fallback, and the first `--`; assert help depth, stdout text, and exit 0.
- [x] Add raw rejection tests for missing/unknown command levels, flat operations, aliases, unsupported Entities/analysis, misplaced globals, and invalid operation inputs; assert one `systura/2` usage error and exit 2.
- [x] Verify global values and literal operands after `--`, including option-like IDs, help flags, and group names, through real public calls.
- [x] Extend Git-trace admission tests outside Git and beside lock/journal barriers; require empty traces for help/rejection and observed Git access for valid-call positive controls.
- [x] Remove old public entry functions and executable routes; verify retained modules fail nonzero without Git access on direct execution and removed paths fail as missing files.

## Slice 3 — Safety and operation contracts

- [x] Migrate lock-ownership child programs to production unified dispatch; prove competing real reads/maintenance fail with `writer-busy` during publication and result construction.
- [x] Verify successful, failed, and terminated dispatcher processes release ownership so a subsequent real operation succeeds.
- [x] Verify unfinished journals block normal reads/previews/writes while validated `decisions maintain recover --apply` retains its guarded exception.
- [x] Recover the pre-consolidation journal fixture through the new entry; compare recovered bytes and verify conflicting later edits are refused.
- [x] Migrate the shared Repo review helper and review/maintenance suite helpers; run their operation regressions through unified dispatch (53 tests).
- [x] Migrate raw retained-history calls and run capture, status, history, graph, and revision suites (93 tests).
- [x] Migrate remaining operation regression helpers to the unified entry; verify optional preview/direct apply, semantic inputs, capture checks, payloads, error codes, and exits remain unchanged.
  - [x] Migrate authoring, relationship-build, and conflict callers, including independent shell examples; run these suites plus pin/init (66 tests).
  - [x] Migrate catalog, decimal-limit, and line-ending process helpers; audit remaining imported dispatch callers (36 tests).
  - [x] Migrate protocol-scope tests that still call removed `module.arguments` and legacy process paths; require an explicit group in `scoped_args` (47 focused tests).
  - [x] Remove transitional legacy-path fixture constants after migrating their remaining safety-test and viewer-barrier consumers.
- [x] Migrate storage-layout and model-migration callers; verify 20 non-viewer preservation tests through unified dispatch. The storage-layout viewer case remains for slice 4.
- [x] Run preservation/history regressions; record evidence for unrelated bytes, Git index, HEAD, retained history, pins, and revisions within each operation's guarantees (196 tests; see preservation-verification.md).
- [x] Test Decisions reads and maintenance with absent and malformed unrelated Entities data; verify isolation and unsupported Entities/analysis routes.

## Slice 4 — Callers and viewer

- [x] Migrate remaining maintained automation, fixtures, imported dispatch calls, and embedded process programs; audit them against the slice-1 inventory (see caller-audit.md).
- [x] Change the viewer adapter to `scripts/systura.py` with `decisions review`; verify globals still precede protocol selection.
- [x] Exercise graph, node, validate, status, history, and resolve through real viewer-adapter child processes; assert unchanged decoded results and errors.
- [x] Run viewer process, contract, preservation, and launcher suites in the foreground; record unchanged launch syntax, counts, exit codes, and any failures.

## Slice 5 — Records and guidance

- [x] Inspect active/archived Decisions indexes and retained allocations; record unused IDs for the interface and component decisions without reusing identities (CLI-D5/CLI-D6; see record-allocation-and-source.md).
- [x] Author the enduring P1/P2 choices with an explicit CLI-D4 replacement; verify CLI-D2/CLI-D3 meanings and prototype maturity are preserved.
- [x] Retire CLI-D4 at its next unused revision and repair indexes/navigation under protocol rules; preserve incoming targets/pins and list unresolved review needs.
- [x] Commit the implemented source baseline for UCLI evidence; record its full commit ID and routing/handler contract source locations (existing f83d8a0 baseline; see record-allocation-and-source.md).
- [x] Recheck UCLI uniqueness across active, archived, and retained model catalogs; report any collision and stop model creation rather than choose another ID.
- [x] Author UCLI model/entity definitions and local vocabulary under the Entities rules with P3's purpose, membership rule, exclusions, and source evidence.
- [x] Derive UCLI catalogs and check local relationships, IDs, paths, revision, and source coverage; verify DCLI/SCLI content is unchanged and record verification limits.
- [x] Update maintained CLI/viewer guidance, skills/workflows, and orientation to the new grammar; retain historical evidence and unsupported-feature/maturity notices.

## Slice 6 — Acceptance and audit

- [x] Run filesystem-discovered non-viewer `test_systura_*.py` modules plus the viewer contract suite; record exact modules, counts, exits, failures, and exclusions.
- [x] Rerun viewer process, preservation, and launcher suites in the foreground against the final tree; record exact results.
- [x] Search for old script names and public `main` routes; classify each remaining reference as internal implementation or historical evidence and eliminate supported legacy usage.
- [x] Map acceptance criteria 1–8 to recorded evidence; identify unverified claims and unresolved review pins without claiming semantic approval or runtime conformance.
- [x] Review staged and unstaged changes for unintended scope and historical-model changes; commit the final evidence and leave any remaining limits explicit.

## Implementation review follow-up — 2026-11-19

- [x] Make the exact-help gate the only route to informational help. In
  `scripts/systura_cli.py::Parser` and the composed parsers in
  `scripts/systura.py::command_tree`, argparse's automatic help action still accepts
  abbreviated or clustered flags outside the shared exact-token gate. Reproduced
  outside Git: `--hel`, `decisions review graph --hel`,
  `decisions maintain recover --hel`, and `decisions review graph -hh` all print
  usage text and exit 0, with empty stderr and Git traces. None contains an exact
  `-h` or `--help` token. This violates T4 and acceptance criterion 2: invalid
  non-help input must return one `systura/2` JSON `usage` error and exit 2 before
  repository admission. Prevent parser help actions from bypassing that gate;
  disabling long-option abbreviation alone does not cover `-hh`. Add raw process
  regressions at each command depth, including lock/journal barriers, and retain
  exact-help and literal-operand behavior. Review verification passed 68 tests in
  the unified CLI/operations, parser composition, legacy entry, operation lock,
  retained journal, and viewer process/contract/preservation/launcher suites;
  those tests do not cover these malformed help tokens.

## Test review follow-up — 2026-11-19

- [x] Strengthen the public help assertions in
  `tests/test_systura_unified_cli.py`. The help matrices currently check only
  `startswith('usage: systura.py' + depth + ' ')`; a deeper command's usage also
  matches its parent's prefix. They do not check the required help content:
  supported/unsupported protocols at the top level, all three Decisions groups,
  each group's operations, and operation arguments. The migrated
  `tests/test_systura_protocol_scope.py` also removed its unsupported-feature
  notice assertion without replacing it. Add focused real-process assertions
  for these observable requirements and an unambiguous check of the selected
  help level, including parent fallback. Keep assertions independent of line
  wrapping and argparse internals. Verify that wrong-level help and missing
  command/argument/support guidance cause failures, while retaining exit,
  stderr, and no-Git-access checks. This closes the acceptance-criterion-2 gap;
  the current 69-test routing/admission/safety/viewer run passes without checking
  these content requirements.

## Test-shaper review follow-up — 2026-11-19

- [x] Reduce redundant process combinations in
  `tests/test_systura_unified_cli.py::UnifiedBarrierAdmissionTests.test_help_and_rejection_precede_repository_barriers`.
  The test launches 452 CLI processes: 40 malformed-help cases plus 5 other
  invalid cases across 4 barrier states and 2 conflict inputs, 80 help calls,
  and 12 valid-call controls. It passed in 18.634 seconds on this review run.
  The full malformed-help matrix already runs outside Git in
  `test_malformed_help_never_admits_repository`; repeating each spelling and
  command depth against every repository condition adds cost without a distinct
  admission contract. Keep the full grammar matrix outside Git. Use representative
  malformed-help, semantic-error, and exact-help cases for the repository barriers,
  retaining all three capability groups, missing/malformed conflict inputs,
  lock/journal precedence, Git-trace positive controls, and preservation checks.
  Give each selected case a subtest label with its arguments and conflict input
  so a failure identifies the violated boundary. Record the reduced process count
  and focused test results; do not remove the exact-help regression coverage.

  Completed: 108 CLI processes instead of 452; focused verification passed.
  See the test-shaper follow-up entry in implementation.md.

## Documentation review follow-up — 2026-11-19

- [x] Update the current invocation description in `ramora/systura-viewer.md`
  under “CLI result migration.” It still attributes current behavior to task 023
  and describes only a `decisions` selector before the operation. State that
  task 024 uses `scripts/systura.py [GLOBAL_OPTIONS] decisions review OPERATION`
  for all six reads. Keep the unchanged launcher/result contract and historical
  evidence limits explicit. `scripts/systura_viewer_process.py::ReadAdapter.read`
  and `viewer/README.md` already use this route. Review verification passed
  `AdapterTests.test_conflict_paths_are_ordered_global_options_for_every_read`
  and `UnifiedAdmissionTests.test_help_documents_public_commands_and_arguments`
  (2 tests, exit 0).
- [x] Correct the storage status in `systure-README.md` under “Decisions storage
  and retained reads.” It calls `systura/entities/` “proposed only, not a selected
  or implemented store,” which contradicts the published Entities storage rules,
  the model catalog, and this task's UCLI record. Describe the selected Markdown
  model store separately from unimplemented Entities CLI operations. Preserve
  protocol independence and do not imply runtime conformance from model presence.
  Check agreement with `systura-entities-protocol/storage-and-indexes.md`,
  `systura/INDEX.md`, and `systura/entities/unified-cli-routing/model.md`.
