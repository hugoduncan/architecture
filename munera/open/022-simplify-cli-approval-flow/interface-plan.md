# Command and result mapping

This mapping was set before implementation and is now implemented. The boundary
and caller sections below retain the migration plan; see acceptance-review.md for
completion evidence.

## Commands

Global `--root` and repeatable `--known-conflict FILE` remain before the command.
An omitted conflict option means no caller-supplied conflict files for this invocation;
there is no saved request from which to inherit paths.

| Entry point | Former command | Current command |
|---|---|---|
| systura_review.py | preview-pin / apply-pin | pin SRC KIND TARGET --revision N --affirm-reconciled --source-classification CLASS [--prepared-revision N] [--apply] |
| systura_review.py | preview-revision / apply-revision | revision ID (--material --reason REASON \| --non-material) [--prepared-revision N] [--apply] |
| systura_review.py | preview-init-marker / init-marker --preview | init-marker ID --path PATH [--apply] |
| systura_maintain.py | change | change ID [--title TITLE] [--path PATH] --non-material [--apply] |
| systura_maintain.py | retire / restore | retire ID [--apply] / restore ID [--apply] |
| systura_maintain.py | reindex | reindex --non-material [--apply] |
| systura_relationships.py | build | build [--apply] |

Keep existing classification, reason, positive revision, and conditional prepared-revision
rules. Change still requires a title or path. Keep `recover --apply` unchanged.
All read commands, defaults, payloads, and viewer operations remain unchanged.

Reject removed command names and all `--preview` and `--token` options with the
existing structured `usage` error and exit 2. In particular, `init-marker` without
ID/path must fail; do not interpret its old spelling as sufficient write intent.
Old files are not read, deleted, or migrated.

## Results

Keep the `systura/2` envelope. Ordinary operations use `state: working`, the canonical
operation name as scope, and `effect: preview` or `effect: write`. Keep `applied`,
`changed`, and `diffs`. Keep the operation descriptor (name, explicit arguments,
normalized conflict paths). Remove public `request` and `token` fields. Capture
manifests remain internal publication data, not caller-carried approval artifacts.
Retain existing operation-specific result fields unless the implementation review
identifies a field whose only purpose is token transport; document such a change.

Execution-time changes must report capture/publication failure, not claim that an
optional earlier preview became stale. Exact error naming must agree across tests
and the maintained result guide. No new read-envelope version is selected.

## Implementation boundary

- `systura_cli.py` already locks before HEAD capture and keeps the lock through result
  construction. Retain this boundary and unfinished-journal refusal.
- `systura_authoring.py` constructs proposals; `systura_capture.py` captures catalogs;
  `systura_publish.bound_request` checks capture stability. Keep these responsibilities.
- Replace `systura_publish.apply`'s saved-request comparison with an invocation-local
  baseline from proposal computation. Recompute/recheck against that baseline just
  before publication. Keep complete catalog validation and `publish`/recovery guards.
- `systura_review.py` currently reconstructs apply arguments from `load_preview`.
  Replace this dispatch with explicit parsed inputs, not an additional publication mode.
- Maintenance and relationship build also call `publish.apply`. Change all callers
  together before removing the old signature.
- `systura_request.py` validates caller-carried requests. Its only production importer
  found is `systura_publish.py`. Remove it if no internal consumer remains. Do not remove
  capture structures, strict journal loading, hashes, or recovery validation with it.

## Callers and verification

Public tests and `tests/systura_fixtures.py` transport previews today. Update fixtures
and family tests together. Token-tampering tests must not survive as tests of a removed
interface. Replace their relevant guarantees with direct semantic-input rejection and
invocation-local capture/publication tests. Test obsolete syntax separately.

Affected suites include authoring, pin, revision, init, maintain, conflicts, decimal
limits, directory/index modes, line endings, model migration, storage layout, and
operation lock. Keep capture and navigation tests. Viewer process tests include old
write syntax used to verify a read-only barrier; preserve their intent when updating.
Use real temporary repositories and assert output and repository state, not mock calls.
Include preview/edit/apply success and execution-time change refusal as distinct tests.

Update three entry-point help strings, authoring module guidance, the maintained
revision-tooling and navigation-maintenance guides under the Decisions model, and
result-contract operations/compatibility pages. Audit CLI tooling observations and
model indexes for current-policy claims. Do not rewrite closed-task evidence or the
standalone protocol to prescribe CLI syntax. Entities model descriptions are outside
this task's behavior-change scope; flag stale descriptions rather than silently
revising their independently maintained model.
