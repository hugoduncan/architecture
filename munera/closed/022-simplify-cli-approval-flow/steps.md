# Steps

- [x] Orient from current state, task 021, CLI models, command guides, and entry points.
- [x] Create task design, plan, and decision records.
- [x] Review design and record explicit proposition dispositions in design-review.md.
- [x] Materially revise CLI-R4/R11 to revision 2 after retained-allocation checks;
  review their relationships and validate unchanged indexes.
- [x] Complete model reconciliation: replace CLI-D1/D14; record task-012
  applicability in the successor choice, review outgoing links, and validate
  successor/lifecycle allocations and indexes.
- [x] Specify command/result mappings and affected callers before implementation
  (interface-plan.md).
- [x] Implement direct guarded publication and remove saved-preview/token transport.
  - [x] Add and verify an invocation-local publication boundary.
  - [x] Verify real pin, init, and maintenance proposals through the new boundary,
    including unrelated staged/working preservation and lifecycle prerequisites.
  - [x] Expose the existing relationship-build proposal and verify direct drift repair
    with preview preservation and unchanged HEAD, index, and unrelated bytes.
  - [x] Route the temporary saved-preview adapter through the invocation-local
    publisher so all current writers exercise the shared execution boundary.
  - [x] Add public semantic-input usage checks independent of saved-request contents.
    Keep legacy tampering tests until their transport is removed.
  - [x] Add a shared invocation-local CLI result boundary with token-free preview/write
    payloads and post-write pending state; verify with real repositories.
  - [x] Correct canonical operation names at the shared result boundary and verify
    preview/write results across all ordinary write families, including no-op reindex.
  - [x] Preserve Proposal values through all three legacy adapter callers without
    tuple conversion and reconstruction.
  - [x] Switch all three entry points and public family checks; remove the old
    publisher signature, saved-request loader, schema module, and token transport.
  - [x] Migrate remaining legacy fixtures and suites; replace saved-request tampering
    checks with direct semantic/capture checks. Bounded CLI regression now passes.
    - [x] Migrate revision tests to explicit inputs, current-state allocation, and
      obsolete-syntax refusal; retain unavailable-history and judgment coverage.
    - [x] Migrate init-marker tests to direct inputs, current-draft application,
      obsolete-syntax refusal, and non-mutating semantic rejection.
    - [x] Migrate pin tests to explicit inputs, current-state application,
      invocation-local conflicts, and non-mutating semantic rejection.
    - [x] Migrate conflict tests to current invocation inputs and explicit path omission.
    - [x] Migrate lock-suite command admission checks to direct preview/apply and
      obsolete-syntax rejection before lock acquisition.
    - [x] Migrate relationship-build round-trip, input-change, and writer safety
      tests and the shared BuildRepository fixture to direct apply.
    - [x] Migrate remaining authoring shell examples, writer admission, and saved-request
      checks to direct inputs and obsolete-transport refusal.
    - [x] Migrate maintenance suites to direct inputs and current-state application.
    - [x] Remove or migrate remaining shared legacy fixture helpers and callers.
      Line-ending, unsafe-mode, numeric, model/storage, and catalog checks pass.
- [x] Align authoring, maintenance, relationship build, help, and obsolete-syntax errors.
- [x] Update maintained guidance and current model descriptions.
  - [x] Update the maintained revision-tooling authoring guide and check CLI help.
  - [x] Update navigation-maintenance for optional preview and direct apply.
  - [x] Update result-contract operation, input, coordination, and diagnostic pages.
  - [x] Audit current-policy descriptions; update CLI model navigation and viewer
    integration guidance without changing viewer policy.
  - [x] Resolve the stale DCLI Entities trial description as a separate model update
    or explicit historical-scope notice; do not silently rewrite its revision.
  - [x] Replace obsolete command names in authoring diagnostics; inspect internal
    operation descriptors separately from the public result contract.
- [x] Verify each write family, semantic rejection, preservation, races, and recovery.
  - [x] Verify rollback and later-edit refusal with a partial journal state from a real
    invocation-local maintenance proposal; preserve unrelated working/index bytes.
  - [x] Verify direct publication refuses changed HEAD, staged index, retained refs,
    and exact conflict-file bytes without writes or a leftover journal.
  - [x] Exercise partial-publication rollback and later-edit refusal through the public
    `recover --apply` command, preserving working/index bytes and the journal on refusal.
  - [x] Verify a destination replaced by an external symlink after capture is refused
    without changing the target, HEAD, index, or remaining working files.
  - [x] Verify pin publication rechecks pending-target and source-classification
    rules after invocation capture, with exact state preservation and journal cleanup.
  - [x] Verify competing public reads and maintenance calls remain locked out during
    direct publication recheck and result handling; verify release after success.
  - [x] Complete public-interface safety acceptance review after migration.
- [x] Run relevant regressions, viewer read-contract checks, and model/link validation.
  All 331 CLI/viewer-contract tests and 18 viewer-process tests pass; relationship
  indexes match. Full browser discovery is outside this bounded verification.
- [x] Review acceptance evidence and record remaining limits.

Final evidence and limits: [acceptance-review.md](acceptance-review.md).
Implementation and review are complete. The task is closed as completed on user instruction.

## Implementation review follow-up

- [x] Correct the stale implementation-status sentence in
  `systura/decisions/systura-cli/decisions/CLI-D2-use-optional-preview-and-direct-guarded-apply.md`
  (Consequences: “task 022 runtime work remains open”). Remove transient task status
  or link to the current acceptance evidence. Preserve the selected decision,
  revision, and unassessed relationships; do not imply semantic approval.
- [x] Update the module guidance in `scripts/systura_authoring.py:7`: it still names
  the removed `publish.apply` round trip. Describe the current
  `systura_cli.proposal_result` / `systura_publish.apply_proposal` boundary and its
  invocation-local recheck, without implying saved-preview transport.

## Test review follow-up

- [x] Give the public write-family tests independent inputs and expected results.
  In `tests/test_systura_direct_publication.py`, `DirectFamilyTests.apply_current`
  builds CLI arguments from a production proposal and computes expected `changed`,
  `operation`, and `diffs` through the same production code used by the CLI.
  This can hide a shared result defect and couples public tests to the private
  request representation. Use explicit command cases and fixture-derived expected
  paths, arguments, and diff content. Keep internal capture tests separate.
- [x] Verify the direct-write lock lifetime through the shared CLI dispatcher.
  `test_direct_publication_keeps_operation_lock_through_recheck_and_result` holds
  `operation_lock` in the test itself and never calls `cli.main` or
  `proposal_result`. Its competing processes must fail even if the CLI releases
  its lock before publication or post-write result construction. Exercise the
  production dispatcher and result path with real repository/process state and
  deterministic synchronization; do not supply the lock from the test or replace
  collaborators with mocks/stubs. Assert contention during recheck and post-write
  result construction, then successful admission after release.
- [x] Extend the migrated semantic rejection checks to direct apply, with state
  preservation checked separately for each mode. `Revision.assertError` in
  `tests/test_systura_revision.py` and `MaintenanceFixture.assert_rejected` /
  `assert_reindex_rejected` in `tests/test_systura_maintain.py` still invoke only
  previews. Thus prepared-allocation, maintenance conflict, and several complete
  catalog rejection cases do not verify the new write path. Reuse these cases in
  both modes; require the expected error, unchanged working bytes, index and HEAD,
  and no journal. In `tests/test_systura_init.py`, capture preservation state before
  the preview in `Init.assertError`, rather than after it, so preview mutation
  cannot become the baseline for the apply assertion.
- [x] Remove redundant apply-only calls to `MaintenanceFixture.assert_rejected`
  in `tests/test_systura_maintain.py` (lines 189–191, 231–233, 284–285,
  and 336–338). The helper now runs preview and apply itself. Each second call
  repeats apply and then passes `--apply --apply`, adding two subprocess runs
  per case and requiring acceptance of a repeated flag unrelated to this task.
  Keep one helper call per case, with no mode flag in its arguments. Retain
  separate error and preservation assertions for both modes; rerun the
  maintenance suite.
- [x] Verify the remaining identity-conflict rejection cases through direct apply.
  `ConflictTests.test_source_target_and_prior_pin_identities_block` and
  `test_prepared_number_blocks` in `tests/test_systura_pin.py`, and
  `JudgmentTests.test_any_reported_conflict_for_id_blocks_allocation` in
  `tests/test_systura_revision.py`, still check rejection only in preview mode.
  The current-input pin test covers a current target conflict on apply, but not
  source, prior-pin, prepared-source, or revision-allocation conflicts. Run these
  existing cases in both modes with explicit conflict-file inputs. Check the
  expected conflict identity and unchanged working bytes, index, HEAD, and absent
  journal separately after each invocation. Retain the unrelated-conflict success
  cases. This completes the direct-write conflict coverage for design criterion 2;
  it does not require new conflict rules or production test hooks.
- [x] Check pin semantic rejection results and preservation separately for each mode.
  `Repository.error` in `tests/test_systura_pin.py` runs preview and apply before
  checking repository state, compares only their error codes, and returns only the
  preview error to `PreconditionTests.assertReason`. Thus direct apply can report
  the wrong rejection reason without failing these tests, and preview mutation is
  not checked before the next invocation. Run the existing precondition cases in
  both modes with the expected code and applicable reason checked for each result.
  Check working bytes, index, HEAD, and journal absence immediately after each
  invocation. Retain the separate identity-conflict checks; do not add duplicate
  cases or production test hooks. Rerun the pin suite.

- [x] Isolate numeric admission failures in the migrated CLI tests and check direct
  apply. In `tests/test_systura_decimal_limits.py`, the oversized pin-option cases
  omit required classification/affirmation inputs; the prepared-revision case also
  omits `--revision`. They can therefore report `usage` even if the numeric guard
  is missing. Start from valid pin arguments, use `prepared-material` with its
  required inputs for the prepared-revision case, and change only the tested
  number. Check the numeric rejection diagnostic in both preview and `--apply`
  modes. Run the existing maximum-allocation overflow case in both modes as well.
  Require unchanged working bytes, Git index and HEAD, and no journal after each
  invocation. Keep the existing marker/pin/selector read checks; no production
  test hooks or new numeric rules are needed.


## Documentation review follow-up

- [x] Update the bundled-tool guidance in `systure-README.md` (lines 60–63
  and 85–93). It still says every write requires preview then token-bound apply
  and that publication requests remain version 1. Describe optional preview,
  current-input direct `--apply`, removal of saved-request/token transport, and
  the breaking authoring command changes. Keep the unchanged read contract,
  semantic judgments, execution safeguards, and separate human acceptance limits.
- [x] Correct `ramora/systura-viewer.md` under “CLI result migration” (lines 15–23).
  “Publication requests remain version 1” describes removed transport, and
  “Command names ... are unchanged” needs explicit task-019/storage-migration
  scope. Link to the current direct-apply contract and distinguish unchanged
  viewer reads from task 022's breaking write interface. Do not imply viewer
  writes or new browser verification.
- [x] Align maintained model indexes with the implemented CLI policy and evidence.
  `systura/decisions/INDEX.md:152–157` still presents retired D14 as providing
  current “preview-first maintenance”; cite CLI-D2 and optional preview instead,
  retaining D14 only as history. `systura/decisions/systura-cli/INDEX.md:96–97`
  says acceptance review remains open although the task records completed
  implementation acceptance review and bounded regression. Remove transient
  status or link to scoped evidence; distinguish implementation review from
  human acceptance, full browser regression, and semantic approval.
- [x] Resolve stale CLI assumptions in the linked viewer decisions without changing
  viewer policy. `VIEW-D2-check-material-revisions-and-pins-before-confirmation.md`
  still instructs callers to preserve CLI preview/apply tokens and cites CLI-D1
  as current protection; `VIEW-D3-use-a-request-token-and-localhost-by-default.md`
  still compares its secret token with an existing CLI preview/apply token.
  Both are under `systura/decisions/systura-viewer/decisions/` and conflict with
  the updated `INDEX/integration-boundary.md`. Record an explicit historical
  applicability notice or use the protocol's revision/replacement rules as
  appropriate. Preserve viewer confirmation, expected-value binding obligations,
  and its separate secret request-token choice; do not claim direct apply
  implements those deferred guarantees or silently rewrite a selected choice.

## Code-shaper review follow-up

- [x] Enforce agreement between a Proposal's captured digests and its publication
  bytes in `scripts/systura_publish.py` (`Proposal` and `apply_proposal`). The frozen
  dataclass contains mutable dictionaries. The recheck compares only `request`,
  but `publish` writes `before`/`after` without checking their agreement with
  `request["proposal"]`. A real revision proposal whose `after[R1]` is changed to
  invalid definition bytes still passes recomputation, publishes those bytes, and
  removes the journal. This is an internal invariant gap, not a demonstrated public
  CLI input path. Validate the byte maps against their bound digests before journal
  creation, or make their agreement hold by construction. Preserve capture rechecks
  and no-op behavior. Add a real-repository regression that changes a proposal's
  byte map and requires refusal, unchanged working bytes/index/HEAD, and no journal;
  keep normal direct-publication and recovery tests passing.

## Closure

- [x] Close as completed on user instruction after implementation review and knowledge extraction.
