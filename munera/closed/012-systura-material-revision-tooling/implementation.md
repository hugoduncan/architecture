# Implementation record

Append-only entries are organized below; prior entry text is preserved verbatim.

- [Initial design and plan reviews](implementation/initial-reviews.md)
- [Plan reconciliation and subsequent reviews](implementation/reconciled-plan-reviews.md)

## 2026-11-13 — Follow-up implementation pointers

- For reindex, inspect `scripts/systura_maintain.py::old_index_records` and `plan`:
  prior rows establish path ownership/origins for navigation, not current definition
  truth. Preserve that distinction in any preparation adapter. Concrete regressions:
  `tests/test_systura_maintain.py::test_reindex_manual_move_uses_old_index_to_repair_links`
  and `test_reindex_repairs_authoritative_title_and_new_definitions`.
- For retained-read input boundaries, compare the separately specified read operations
  in `systura-protocol/revision-tooling.md` with historical retrieval in
  `systura-protocol/versioning.md`; do not inherit working-state validation merely
  through a shared helper. The existing SHA-era `scripts/systura_versions.py::Repository`
  is implementation context, not authority for the new pending-output contract.

## 2026-11-13 — Retained-read plan follow-up

- Starting HEAD `1785a6c` was clean. Resolve/history now require independently valid
  current context before retained lookup because their envelope promises pending IDs;
  this is repository-wide, not a filter to the requested historical ID. Current input
  failures are attributed separately from unavailable retained history. No optional
  uninspected-context mode or result-schema expansion was introduced.
- Added planned subprocess cases for staged-only/unrelated edits, malformed current
  input and capture races. No runtime suite or CLI smoke was run; S1–S7 remain pending.

## 2026-11-13 — Reindex plan follow-up

- Reindex's exception is working-only: preserve raw prior rows for navigation and
  capture, derive definition metadata separately, then strictly validate the repaired
  proposal. Missing old paths are not missing IDs. Staged edits must already form a
  complete valid catalog. The old maintenance fixtures must gain numbered markers;
  their former unnumbered additions are not valid acceptance fixtures for this task.
- Preview/apply match applies to operation/token/changed/diffs, not pending: repairing
  stale rows can clear pending, while rewriting incoming definition links can add it.
  Results/publication/snapshot contracts now make this distinction explicit.
- Consistency review preserved reindex idempotence after an already coherent lifecycle
  preparation: compare working lifecycle to prior working rows, not blindly to HEAD.
  Only reindex's own repair moves must retain lifecycle. Derived TSV drift alone is
  also not grounds for ordinary structural reads to fail; `check` tests equality.
- Documentation checks passed: 13 plan/checklist/record Markdown files below 1,000
  words, 55 local links resolve, both follow-ups checked, S1–S7 unchecked. Design,
  acceptance-design and product-allocation remain byte-identical to `1785a6c`;
  implementation.md retains its original prefix. `git diff --check` passed.
  This is plan follow-up completion only: no tooling/tests/model/protocol/assessment
  changes, runtime conformance, implementation review or knowledge extraction.

## 2026-11-13 — Bounded-follow-up plan ambiguity review

- No new actionable ambiguity review feedback against clean HEAD `b386b8c`.
  Reviewed plan contracts/steps, prior findings, governing task/product records and
  relevant protocol/code/tests; retained-read context and reindex preparation now
  resolve the two prior findings. No design-step duplication or plan/steps edits;
  named cases remain planned, not executed. No runtime verification, implementation
  review, knowledge extraction or task closure was performed.

## 2026-11-13 — Bounded-follow-up plan inconsistency review

- No new inconsistency review feedback against clean HEAD `d4dddfb`. Reused the
  ambiguity-review context and checked cross-contract retained-read/reindex rules;
  no new design steps or plan/steps edits. No runtime verification or implementation
  acceptance is implied; S1–S7 remain pending and the task remains open.

## 2026-11-13 — Review-to-implementation handoff

- `tests/test_systura_maintain.py::test_recovery_cannot_interrupt_live_transaction_owner`
  currently invokes `--apply recover` and checks stderr. When carrying this safety
  regression forward, use the frozen `recover --apply` invocation and JSON stdout
  error contract; retain the real held-lock and unchanged-journal assertions. An
  obsolete CLI usage failure must not masquerade as evidence of lock exclusion.

## 2026-11-13 — S1 shared catalog + relationship CLI

- `scripts/systura_catalog.py` (pure, D25): `Snapshot(state, files{path:bytes},
  symlinks, commit)` → `parse_catalog(snapshot, draft=None)` → `Catalog(records{id:Record},
  edges(sorted Edge), diagnostics(incomplete-pin))`; `Catalog.tsv()` bytes. Errors are
  `CatalogError(code, msg, **detail)` (codes `invalid-catalog|missing-model|usage|
  index-drift`), detail carries result-schema diagnostic fields + `input_state`.
  Adapters: `commit_snapshot(root, sha)` (ls-tree by SHA + one cat-file batch,
  mode 120000 → symlink), `index_snapshot` (rejects stage≠0), `working_snapshot`
  (fixed indexes, TSV, all canonical `systura/*/<type>[/archived]/*.md`, indexed paths;
  rejects symlinked ancestors), `repository(root)` → (root, full HEAD). Git calls set
  `core.useReplaceRefs=false`, `GIT_NO_REPLACE_OBJECTS`, `GIT_OPTIONAL_LOCKS=0`.
  `pending(head, index, working)` compares `Record.key()` (metadata+exact bytes).
- Decisions: marker = first non-blank line after heading, ≥1 blank line between;
  any other `revision:`-like line (case-insensitive, outside fences) is duplicate/
  misplaced. Final-@ split: reviewable kinds split unless the whole token is an
  indexed ID whose prefix is not; unreviewable kind with `X@N` where X indexed →
  "does not permit a pin". Refines cycle check is DFS over refines-only edges.
- `prepare_init(snapshot, id, path)` returns the complete proposed working snapshot
  (marker inserted after heading, index row added/sorted) after validating the
  bounded draft view and then the full proposal; publication is S4's job.
- `systura_relationships.py`: `check [--state head|working]` (default working) and
  `build` preview (JSON `content`, `content_sha256`, `changed`); `build --apply…`
  returns `usage` until S4. Every invocation validates head/index/working and reports
  repository-wide pending. Legacy `assertions()` tuple shim kept only for
  `systura_versions`/`systura_maintain` until S2/S5.
- Removed `tests/test_systura_relationships.py` (old API/writes); coverage moved to
  `tests/test_systura_catalog.py` (26 tests: pure grammar, init prep, real-Git
  subprocess CLI, actual-repo parse ≥90 pins/≥22 incomplete). Actual repo HEAD check:
  273 relationships, 46 incomplete-pin diagnostics, pending [] at 0edcf29.
- Evidence: `python3 -m unittest tests.test_systura_catalog` → 26 OK (~1.3s);
  legacy suites still OK: review, revisions (`python3 -m unittest tests.X`), maintain,
  typed_reviews (need `cd tests && PYTHONPATH=..:. python3 -m unittest X`).

## 2026-11-13 — S2 retained history + numbered reads

- `scripts/systura_history.py`: `load(root, head) -> History(roots, order, catalogs)`.
  Roots = `for-each-ref` minus `refs/replace/*`, tags peeled to commits, plus HEAD;
  `rev-list --topo-order --reverse --parents --stdin`; per-commit `systura` subtree OID
  via one `cat-file --batch-check` and classification cached per subtree
  (`absent|empty|unnumbered|numbered`). All Git calls add `--no-replace-objects`; Git
  failures/missing blobs → `history-unavailable`. Any invalid retained commit (malformed
  marker, partial adoption, unnumbered/absent after numbered ancestry, broken index)
  fails the whole read: `invalid-catalog`, `input_state: retained`, `commit`.
  `History.occurrences/pre_numbering_commits/allocations/known`; `resolve`, `history_of`,
  `parse_reference`. Actual repo: 182 commits (127 absent/30 unnumbered/25 numbered), ~0.5s.
- `catalog.load_records(..., require_markers=False)` admits absent markers (history only).
- `scripts/systura_cli.py`: shared `Usage/Parser/parser/envelope/error_result/main`
  (JSON stdout, exit 2); `systura_relationships.py` now uses it — S4/S5/S6 entry points should too.
- `systura_review.py`: `current/resolve/history` per results.md. Order: repository →
  reference syntax → pre-fingerprint → validate head/index/working → retained load →
  recheck fingerprint (raw HEAD, HEAD sha, roots, raw index, shallow, grafts, working
  bytes) → `capture-race`. `assess/check/report` still dispatch to the legacy event
  runtime (old argparse, stderr errors) until S4; event `history`/SHA refs now fail usage.
  Legacy tests migrated: typed_reviews uses `assessments.load(...)` instead of CLI history.
- Exact selection codes: non-full-SHA → `usage`; not retained (incl. replacement-only)
  → `history-unavailable` reason `not-retained`; retained without ID@N → `exact-mismatch`.
  Unknown = absent from all retained and current catalogs. Unnumbered-only → `revision-unavailable`.
- Evidence: `python3 -m unittest tests.test_systura_history` 22 OK (~9s);
  catalog 26 OK, review OK, revisions OK; typed_reviews 14 OK, maintain OK (tests/ cwd).

## 2026-11-13 — S3 freshness status

- `systura_review.py status (ID|--all) [--state head|working]` (default working); scope
  `relationship-freshness`, state = selected; diagnostics = selected catalog's
  `incomplete-pin` entries (filtered to source for ID). Payload `id` (null for --all),
  `dependencies`, `addresses` per results.md; loads retained history every call.
- Pin validity: target has a retained numbered occurrence at N, OR target is pending and
  N equals its selected revision (prepared revision). Otherwise `revision-unavailable`
  with source/kind/target/location/line/input_state detail — errors precede pending.
- Pending flags are repository-wide (head ∪ index ∪ working), so `--state head` also
  reports `pending` when an endpoint has uncommitted changes; comparison still uses the
  selected pin vs committed target. New target: `no-committed-target` (pinned) or `missing`.
- Unknown ID in selected state → `unknown-id` (message distinguishes other-state IDs).
- Known-conflict handling deferred to S4 (follow-up in steps.md).
- Evidence: `python3 -m unittest tests.test_systura_status` 13 OK (~4s); with history+catalog
  61 OK; review, revisions, typed_reviews, maintain OK. Actual repo `status --all --state
  head`: 125 fresh, 46 unassessed, no error.

## 2026-11-13 — S4 pass 1: shared publisher + build apply

- New `scripts/systura_publish.py`: `canonical/token/strict_load` (dup keys, floats, NaN
  rejected); `capture(root, head, writes, navigation, allocations, conflicts)` →
  `(manifest, working Snapshot)` with exactly the publication.md manifest keys; the
  snapshot holds the very bytes hashed (cross-checked against `catalog.working_snapshot`,
  mismatch → `capture-race`). `request/presentation/load_preview/apply(root, file, tok,
  operation, compute)`; `compute()` returns `(request, before, after)` from fresh inputs.
- Apply order: saved token/hash → repository (`reason: repository`) → operation equality
  (`reason: operation`) → `writer_lock` (`writer-busy`) → `refuse_journal`
  (`recovery-required`) → recompute+compare (`stale-preview reason: inputs`) → journal →
  recompute again (recheck) → atomic writes → verify bytes → unlink journal. Empty
  proposal: recheck only, no journal (repeatable no-op).
- Lock/journal unchanged on disk (`systura-maintenance.lock/.json` Git paths, base64
  journal), so maintain `recover --apply` rolls back build journals too. Recovery errors
  are `unsafe-recovery`; maintain's main still prints them to stderr (S5 migrates).
- Build preview result changed: `changed` is now the sorted path list (was bool), adds
  `operation/request/token/diffs/applied`; `content`/`content_sha256` removed.
- Manifest stat binding means rewriting identical bytes still invalidates (intended).
- Evidence: all 8 `tests/test_systura_*.py` modules OK (authoring 13, catalog 26), ~2m13s
  total (PYTHONPATH=repo:tests). Actual repo `build` preview: no change, 273 rels, 102 files.
- Next S4: known-conflict schema/capture (manifest `conflicts` already supports
  `{path,sha256,document}`), then pin/revision/init authoring via `publish.apply`.

## 2026-11-13 — S4 pass 2: known-conflict input

- `scripts/systura_conflicts.py`: `validate/read/absolute/load/error`; `Conflicts.blocked(id, n)`.
  Paths resolve against caller cwd (not ROOT); repeated path → `usage`; unreadable/absent,
  malformed or duplicate ID@N across files → `invalid-conflict` (detail.location = path).
  ID syntax = `catalog.ID`; revision must be `type(...) is int` (rejects booleans).
- `cli.parser` adds global `--known-conflict` (append); `cli.known_conflicts(args)` → sorted
  absolute list or None if omitted (None matters at apply: saved paths stay mandatory).
- `publish.capture(conflicts=)` now takes pre-validated `conflicts.read` entries (no
  import cycle: conflicts → publish). `publish.apply` substitutes saved conflict paths when
  operation.conflicts is None and calls `compute(paths)`; supplied-but-different set →
  `stale-preview reason: operation`. Callers must build the request operation from `paths`.
- Review blocking: resolve checks ID@N before lookup (so exact selection too); history
  any returned revision; current selected or committed record revision (pending_record
  case not blocked); status per edge source/target selected+committed then pin, raised
  before revision-unavailable/pending with source/kind/target/location/line/id/revision.
- Conflict file entries in the manifest carry no stat; but rewriting identical bytes is
  still harmless there (digest only). Model-file stat binding unchanged.
- Evidence: all 9 `tests/test_systura_*.py` OK (conflicts 10) ~2m12s, PYTHONPATH=.:tests.
  Actual repo with empty conflict file: status --all --state head 125 fresh/46 unassessed.

## 2026-11-13 — S4 pass 3: preview-pin / apply-pin

- `scripts/systura_authoring.py`: `pin_arguments` (publication.md key naming, `revision` int,
  `affirm-reconciled: true`), `pin_proposal(root, head, arguments, paths)` → `(request, before,
  after, proposed working Catalog, pending)`; reused as the `publish.apply` compute (`[:3]`).
  Future revision/init proposals belong in the same module with the same shape.
- New error code `invalid-pin` with `detail.reason` ∈ `edge | target-revision | target-pending |
  target-provenance | classification`; non-material source whose working marker ≠ HEAD →
  `prepared-revision-required`; missing source/target → `unknown-id`.
- Target: HEAD revision == N, index AND working record key == HEAD (staged-only change blocks),
  retained occurrence at N. Source: `new` = no HEAD/retained identity and working revision 1;
  `prepared-material` = working marker == P, P > max(retained ∪ HEAD), staged ≤ P.
  Conflicts block source working/committed, prepared P, target N and the prior pin.
- Rewrite only the assertion line (`- Label: [T@N — title](link)`), validate the complete
  proposed working catalog. Manifest `allocations` = `{id,retained,index,working}` for src+tgt.
- `apply-pin` takes operation from the saved request (no ordinary args); name ≠ preview-pin →
  `stale-preview reason: operation`. CLI usage: `--affirm-reconciled` required;
  `--prepared-revision` required iff prepared-material; `--revision` positive, no leading zero.
- Evidence: 10 modules / 187 tests OK (~2m20s, PYTHONPATH=.:tests; pin 14). Actual repo
  `preview-pin D10 depends-on D4 --revision 1 ... non-material` previewed one-line diff, no write.

## 2026-11-13 — S4 pass 4: preview-revision / apply-revision

- `authoring.revision_arguments/revision_target/revision_proposal` (same compute shape as pin).
  Arguments: `{id, material: true, reason}` or `{id, non-material: true}` + optional
  `prepared-revision`. New code `invalid-revision`, `detail.reason` ∈ `uncommitted | reason |
  prepared` (results.md now lists `invalid-pin`/`invalid-revision`).
- Rules: ANY `--known-conflict` entry for ID blocks (`Conflicts.revisions(id)`; error reports
  the lowest). No HEAD identity → `uncommitted` (init/pin rules). Without the flag, working ≠ HEAD
  → `prepared-revision-required`; material allocates max(retained ∪ head ∪ index ∪ working)+1;
  non-material is a no-op. With the flag, same checks as pin's prepared-material, no change.
  `continuing-requirement` only for type `requirements`.
- Reusing a consumed revision token fails `prepared-revision-required` (fresh recompute runs
  before the request comparison), not `stale-preview`; either way no double allocation.
- `systura_review.author` replaces `pin`: `FAMILIES` scope → (preview command, args builder,
  saved-arguments proposal). Init-marker should register there as `init-marker`.
- Evidence: revision 12 OK; all 11 `tests/test_systura_*.py` modules OK (PYTHONPATH=.:tests,
  ~2m15s). Actual repo `preview-revision R6 --non-material`: changed [], pending [].

## 2026-11-13 — S4 pass 5: preview-init-marker / init-marker

- `authoring.init_arguments/init_files/init_proposal`; `systura_review` FAMILIES scope
  `init-marker` (AUTHORING is now an explicit map: write command is `init-marker`, no `apply-`).
- New code `invalid-init`, `detail.reason` ∈ `committed | retained | staged | marker`. Draft
  shape errors (heading, existing/malformed marker, extra unindexed draft, unresolved refs,
  staged unnumbered draft via normal index parse) stay `invalid-catalog`.
- Order: ANY conflict for ID blocks first (before capture); then HEAD, retained, staged (omit or
  rev 1 at PATH). Working that already parses with ID active rev 1 at PATH → no-op; otherwise
  `prepare_init`. Decision: init also regenerates `relationships-index.tsv` from the proposed
  catalog (plan: "derive ... relationship TSV"), so writes = definition, type index, TSV.
- Evidence: init 11 OK; all 12 `tests/test_systura_*.py` modules, 210 tests OK (~2m29s).

## 2026-11-13 — S4 pass 6: remove event runtime

- Deleted `scripts/systura_assessments.py`, `tests/test_systura_typed_reviews.py`,
  `AssessmentTests` + fixture `assess/report/status` helpers; `systura_review.py` lost
  `LEGACY`/`LegacyCommand`/`legacy()`. Old commands now fall through argparse → `usage`, exit 2.
- `systura_versions.py` kept: still imported by `systura_maintain.py` and `VersionTests`
  (remove in S5 with the maintenance migration). `GitFixture.ref` still uses its `Repository`.
- New `ObsoleteCommandTests`: assess/check/report/bare history/SHA resolve exit 2 with
  committed malformed `systura/assessments/old.json` byte-identical and git status unchanged.
- Evidence: 11 modules, 175 tests OK (~46s, PYTHONPATH=..:. from tests/; count fell from 210
  by removed event tests).

## 2026-11-13 — S4 pass 7: authoring family tests, S4 closed

- `tests/test_systura_authoring.py` extended (reuses `test_systura_pin.Repository`/`CLEAN`):
  `CrossProcessExampleTests` runs plan/cli.md examples verbatim via `sh` (resolve/history/status/
  preview-pin → independent-python TOK → apply-pin → relationships check); `CliUsageTests` (bad
  `--state`, unknown option, missing classification/token/preview/scope args → `usage`, exit 2,
  JSON); `AuthoringWriterTests` (pin contention, journal refusal, interrupted recovery, later-edit
  refusal). Note: `resolve --content` puts content in `occurrences[].content`, not top level.
- Examples for init-marker/maintain reindex are not in the sh script (reindex is S5).
- Evidence: authoring 17 OK; all 11 modules, 179 tests OK (~48s, PYTHONPATH=..:. from tests/).
- Open S4 follow-ups remain on S5 (maintain conflicts/tokens) and S7 (revision-tooling.md).

## 2026-11-13 — S5 pass 1: pin-aware navigation labels

- `systura_navigation.prose`: canonical label regex `ID(@N)? — title` (N positive, no leading
  zero); title repair keeps `@N` verbatim. Prefix-collision guarded (`AB@3 — …` not repaired as A).
  Bare `[ID@N](link)` / `[ID@sha](link)` stay fully literal (exact citation; link not rebased).
- Tests: `test_pinned_labels_keep_number_while_title_and_path_are_repaired`,
  `test_archived_source_pins_survive_target_rename` (pure `rewrite`, no fixture).
- Evidence: all 11 modules, 181 tests OK (~49s, PYTHONPATH=..:. from tests/).
- Next: migrate `systura_maintain.plan` off `systura_versions` to numbered catalog, then
  preview-token change/retire/restore with lifecycle revision allocation, then reindex view.

## 2026-11-13 — S5 pass 2: maintenance on shared catalog

- `systura_maintain`: imports `systura_catalog` (INDEXES/KINDS aliased); new `parse(files)` =
  `catalog.parse_catalog(Snapshot('working', files))`; `validate_output` sets TSV from
  `Catalog.tsv()`. Non-reindex ops validate the input catalog strictly (markers required).
- Reindex now rejects unnumbered new definitions (`missing revision marker`) — init-marker is
  the only marker-insertion path. Still the legacy permissive `definitions()`/`old_index_records`
  preparation view; the reindex.md preparation view is a later S5 item.
- Test fixture: `MaintenanceTests.write_records` overrides GitFixture to add `Revision: 1`.
- Retire/restore still keep the marker unchanged (lifecycle revision allocation not yet done).
- Evidence: maintain 29 OK; all modules 183 tests OK (~49s, PYTHONPATH=..:. from tests/).

## 2026-11-14 — S5 pass 3: delete SHA-era version module

- Deleted `scripts/systura_versions.py`, `systura_relationships.assertions` shim,
  `test_systura_review.VersionTests` and `GitFixture.ref`. Their SHA/compact-reference
  semantics are retired (R24); safety intents (shallow/grafts, blob/tag/unknown selectors,
  historical index errors) are covered by `tests/test_systura_history.py`.
- `GitFixture` (unnumbered records) survives only for `ObsoleteCommandTests` and as the
  base of `MaintenanceTests` (which overrides `write_records` to add markers).
- Evidence: all 11 modules, 171 tests OK (~45s, PYTHONPATH=..:. from tests/); 12 fewer
  than pass 2 = removed VersionTests.
- Next S5: preview-token change/retire/restore with lifecycle revision allocation, then
  reindex preparation view and maintain `--known-conflict`.

## 2026-11-14 — S5 pass 4: lifecycle revision allocation

- `systura_maintain.lifecycle_revision(ident, catalogs, retained_numbers)` (pure) requires
  HEAD/index/working records with identical `(lifecycle, revision)`; returns
  `max(retained ∪ {head}) + 1`. `allocate(root, ident)` captures fresh catalogs + `history.load`.
  `plan(..., revision=N)` rewrites only the moved definition's marker (retire/restore only).
- CLI retire/restore call `allocate`; opposite transition before commit → exit 2
  "commit the pending transition first". Pure `plan` without `revision` keeps the marker
  (existing round-trip tests rely on that).
- Allocation is computed outside the lock and not yet bound into a token manifest; the
  token/`publish.apply` adoption item must move it into the proposal's `allocations`.
- Not yet: `--known-conflict` blocking for lifecycle allocation (existing S5 follow-up).
- Evidence: maintain 32 OK; all 11 modules 174 tests OK (~47s, PYTHONPATH=..:. from tests/).

## 2026-11-14 — S5 pass 5: token-bound maintenance CLI

- `systura_maintain` CLI now on `systura_cli.main` (JSON stdout, exit 2) with global
  `--root/--known-conflict`. Subcommand form: `change ID [--title] [--path] --non-material`,
  `retire|restore ID`, `reindex --non-material`, each with `--apply --preview FILE --token TOK`
  AFTER its arguments; `recover --apply` (old `--apply recover` is a usage error).
- `proposal(root, head, operation)`: snapshot → (retire/restore: `lifecycle_revision` +
  `authoring.allocation` into manifest `allocations`) → `plan` → `publish.capture(writes=changed,
  navigation=sorted(snapshot))` → byte recheck vs snapshot (`capture-race`) → `publish.request`.
  Apply = `publish.apply` (stale-preview on args/inputs/token change). `allocate()` removed.
- Plain `ValueError` from `plan` maps to new stable code `invalid-maintenance` (results.md updated).
- `--known-conflict` is validated and bound into the capture only; blocking still the S5 follow-up.
- Reindex preview `pending` uses the proposed catalog (follow-up recorded in steps).
- Docs: `systura/systura/navigation-maintenance.md` examples updated; its SHA-era
  "implementation boundary" prose is left for S7.
- Evidence: maintain 34 OK; all 11 modules 176 tests OK (~50s, PYTHONPATH=..:. from tests/).

## 2026-11-14 — S5 pass 6: reindex preparation view + pre-repair pending

- `catalog.prepare_reindex(snapshot) -> Preparation(definitions, rows)`: definitions parsed
  from canonical files only (heading/location, unique IDs, marker REQUIRED, no symlinks);
  rows = prior index rows `(entity,type,title,path,lifecycle)` with ownership checks
  (existing old path must head with its ID). Errors carry `input_state: working`.
- `catalog.reindex_pending(head, staged, prep)`: staged pending ∪ IDs whose definition key
  OR prior row differs from HEAD. Used only for reindex preview pending; apply still
  reports post-write pending from the strict repaired catalog.
- `maintain.reindex_admission(head, prep, history)`: missing indexed/HEAD IDs, HEAD ID
  without prior row, entity/type reassignment, row/definition lifecycle mismatch,
  retained-ID reuse (`history.known`), new ID not at 1 → `invalid-catalog` (not
  `invalid-maintenance`). Reindex proposal now strictly parses HEAD and staged first
  (staged drift → `input_state: index`).
- `plan()`'s legacy `old_index_records`/`definitions` remain for rebasing (duplicated
  checks; could be folded onto `Preparation` later).
- Evidence: maintain 42 OK; all modules 184 tests OK (~54s, PYTHONPATH=..:. from tests/).

## 2026-11-14 — S5 pass 7: remaining reindex CLI cases

- Added subprocess tests `test_reindex_manual_move_preparation` (retired C incoming → `../A-renamed.md`),
  `test_reindex_complete_proposal_required` (unknown target, duplicate triple, bad pin, Refines
  cycle, reference-style link after move → exit 2, no write/journal), `test_reindex_capture_and_idempotence`
  (prior-row / definition / staged / ref change → `stale-preview`; unrelated bytes + `git ls-files -s`
  preserved; repeat preview no changes, no allocations) and idempotence after prepared retire.
- All passed without production changes: the pass-6 preparation view already covered them.
- Evidence: all modules 188 tests OK ×3 (~52s); one earlier full run reported 1 unidentified
  failure that did not reproduce in 3 reruns — possible flake, watch in S7.
- Remaining S5: maintenance tests list (old-index repair/collisions/missing old paths/symlinks via
  token CLI), maintain `--known-conflict` blocking, full maintain-suite evidence item.

## 2026-11-14 — S5 pass 8: maintenance CLI safety tests

- Added token-CLI tests `test_cli_old_index_repair_rebases_links_and_is_idempotent`,
  `test_cli_change_rejects_collisions_and_invalid_destinations` (`invalid-maintenance`),
  `test_cli_malformed_catalog_rejected`, `test_cli_missing_old_path_rejected`,
  `test_cli_symlinked_definition_rejected` (`invalid-catalog`); helper `tree_state()` compares
  bytes/link text + `ls-files -s` because `snapshot()` itself refuses symlinks.
- Behaviour change: `maintain.snapshot` symlink/escape now raises
  `CatalogError('invalid-catalog', location, input_state='working')` (was plain ValueError →
  `invalid-maintenance`).
- Evidence: maintain 51 OK; all modules 193 tests OK (~56s, PYTHONPATH=..:. from tests/).
- Remaining S5: maintain `--known-conflict` blocking; full maintain-suite evidence item.

## 2026-11-14 — S5 pass 9: maintenance known-conflict blocking (S5 complete)

- `maintain.block_conflicts(name, id, files, after, changed, known)` runs in `proposal`
  (so preview AND apply's fresh re-proposal): retire/restore → any `known.revisions(id)`;
  change/reindex → `(ID, current revision)` of each definition whose file is in `changed`
  OR whose prior index row (`prepare_reindex(...).rows`) differs before/after (covers
  reindex of a manual title edit, where only the index row changes). Error `known-conflict`
  exit 2, `input_state: working`, location = definition path.
- Link-label navigation rewrites count as rewritten definitions (source file bytes change).
- Tests: `test_cli_lifecycle_blocks_any_conflict_for_allocated_id`,
  `test_cli_change_and_reindex_block_rewritten_definition_conflicts`.
- Evidence: maintain 53 OK; all modules 195 tests OK (~57s, PYTHONPATH=..:. from tests/).
- Next: S6 (graph) incl. the deferred capture-race follow-ups in S1/S2.

## 2026-11-14 — S6 pass 1: discovery/graph projections

- `scripts/systura_graph.py`: pure functions over `Catalog`s (`node`, `find`, `neighbourhood`,
  `graph`, `validate`); `systura_review.node` is now an alias of `graph.node`.
- CLI: `find QUERY [--id]`, `node ID [--content]`, `graph`, `validate`, all `--state head|working`
  (default head). Scopes: find/node/validate = command, graph = `complete`. Diagnostics: graph/
  validate = selected incomplete pins; node = pins whose source is ID; find = none.
- Known conflicts are loaded/validated but do NOT block projections (plan/authoring.md:89).
- Same capture path as current/status: all three catalogs validated, then existing
  `fingerprint` recheck (no lstat yet) — full capture boundary remains the open S6 item.
- Test helper fix: `Repo.write` (test_systura_history) now emits ONE `## Relationships`
  section per definition (multiple links previously produced duplicate sections → invalid).
- Evidence: graph 11 OK; all modules 206 OK (~63s, `cd tests && PYTHONPATH=..:. python3 -m unittest …`).

## 2026-11-14 — S6 pass 2: capture boundary + capture-race hook (S6 complete)

- `catalog.working_snapshot` reads each file between two identical lstat observations
  (`(fmt, mode, dev, ino, size, mtime_ns, ctime_ns)`; mismatch → `capture-race`) and returns
  `Snapshot.inventory` (field `compare=False`, so Snapshot equality is unchanged): file/absent/
  dir entries + sorted listings (`systura/` all names; type dirs `.md` names only). Symlinked
  entity/type directories now raise `invalid-catalog` at listing time.
- `review.fingerprint` now returns a dict: symbolic HEAD, HEAD, retained roots, raw index,
  `sharedindex.*` backing bytes, `ls-files -s`, shallow, grafts, `--known-conflict` bytes,
  working (files, symlinks, inventory). `recheck` compares the whole dict.
- Test hook: env `SYSTURA_CAPTURE_HOOK=<executable>` runs (cwd ROOT) in `review.capture_boundary`
  just before the final recheck of read commands (current/status/resolve/history/find/node/
  graph/validate). Not used by authoring/maintenance (they recheck via publish manifests).
- `Repo.cli(..., env=)` added in test_systura_history.
- Tests: `CaptureRaceTests.test_snapshot_races_both_states` (graph; HEAD move, staged-only,
  ignored+unindexed addition, deletion, inode replacement, same-size restored-mtime edit, ×head/
  working), `RetainedCaptureRaceTests.test_retained_capture_races` (resolve/history; ref, symbolic
  HEAD, grafts, conflict bytes, working edit/addition).
- Evidence: all 12 modules 209 tests OK (72s). Actual repo graph/graph --state working/history R1
  exit 0, no tree changes.
- Next: S7 (acceptance matrix, full smoke, docs incl. revision-tooling.md rewrite).

## 2026-11-14 — S7 pass 1: usage guide rewrite

- `systura/systura/revision-tooling.md` rewritten for the numbered/pinned CLI (705 words);
  `navigation-maintenance.md` boundary paragraph no longer claims SHA tooling. Claims
  checked against `--help` and `systura_review.freshness_entry` (stale = pin ≠ committed
  target revision, so higher pins are stale too).
- Other status docs still say "existing commands use SHA" (see steps S7 docs item).
  R10 body mentions retired tooling — it is a proposition; editing it needs a revision
  judgment, so left untouched.
- Evidence: `python3 -m unittest discover -s tests -p 'test_systura_*.py'` → 209 OK, 71s.

## 2026-11-14 — S7 pass 2: status docs

- Replaced stale "tools still use SHA/assessment events" claims in `systura/INDEX.md`,
  `working-with-versions.md`, `protocol-prototype-background.md` with task-012 status,
  explicitly "acceptance pending". `systura/relationships.md` does not exist (step text was wrong).
- Prose-only edits; `systura_review.py validate --state working` and
  `systura_relationships.py check` exit 0. Remaining S7: matrix, full suite, smoke, review.

## 2026-11-14 — S7 pass 3: full suite + actual-repo smoke (H=da691bfa2ba00e16ac319c62d23e983e39fa9d15)

- Env: Darwin 27.0.0 arm64, Python 3.14.6, git 2.56.0. Clean tree (`git status --porcelain=v1` empty before/after).
- Suite: `python3 -m unittest discover -s tests -p 'test_systura_*.py'` → 209 OK, 74.6s, exit 0, no re-runs.
- Smoke (all `--root .`, outputs kept in /tmp, all exit 0): validate/relationships check head → 273
  relationships, 46 `incomplete-pin` diagnostics (pre-existing D4/D10–D16/D5/D7/KAOS-D3 + new task
  D25–D32 Addresses), pending []. find R6 --id / node R6 --content → incoming 11, outgoing 1.
  graph head ≡ working: 95 nodes, 273 edges, 2 reviewable kinds, pending 0; repeat head bytes identical.
  current R6 → R6@1 active; current D4 → D4@1 retired (archived path). resolve R6@1 / history R6 →
  1 occurrence, 49 commits; history D4 → 2 occurrences (48+1 commits, same revision 1, not merged).
  resolve R6@1 --commit 33f57a7304326d75f52912302d645035407868df --content → 1 occurrence/1 commit.
  status --all head ≡ working: dependencies 72 (67 fresh, 5 unassessed), addresses 99 (58 fresh,
  41 unassessed); no clean/approval verdict.
- Nonmutation: `.git/index` sha256 unchanged; 11 assessment/event JSON sha256 unchanged.
- Remaining S7: acceptance matrix, adverse-prose byte check, implementation review, S6 follow-up.

## 2026-11-14 — S7 pass 4: preservation check + relationships.md

- Base = first task commit e0cc082. `git diff --numstat e0cc082 HEAD`: 11 `systura/assessments/*.json`
  zero diff; every pre-existing record file has 0 deleted lines except docs (INDEX, relationships.md,
  revision-tooling/navigation/working-with-versions/background) and task-012 D25–D30/R19–R25 bodies.
  No pin added to pre-existing unresolved edges: validate still reports the 46 `incomplete-pin`
  (D4/D5/D7/D10–D16/KAOS-D3 + task D25–D32). Task D25–D32 Addresses remain unpinned (not cleared).
- Correction: `systura/relationships.md` DOES exist (pass-2 note wrong); its "tools use SHA / Refines
  unimplemented / older grammar only" text replaced with task-012 status ("acceptance pending").
  `relationships check` / `review validate --state working` exit 0.
- Remaining S7: acceptance matrix, S6 publish.capture follow-up, implementation review.

## 2026-11-14 — S7 pass 5: acceptance matrix

- `acceptance-matrix.md` maps every R19–R27 satisfaction bullet to named tests / Smoke / Preserve checks.
- Gap found + closed: R20 "rebase" had no test → `test_rebase_and_merge_keep_unchanged_revision_identity`
  (history; rebased+merge commits share D1@1 group; pre-rebase commit unreachable, not returned).
- Suite: `python3 -m unittest discover -s tests -p 'test_systura_*.py'` → 210 OK, 73.8s, exit 0.
- Stdlib-only verified by grep of script imports (fcntl = Unix lock, allowed by R24).
- Remaining S7: S6 publish.capture follow-up (optional), implementation review, drop "acceptance pending" after human acceptance.

## 2026-11-14 — S7 pass 6: S6 capture follow-up closed

- Decision: no `inventory` reuse in `publish.capture`. Apply recomputes the full manifest under the
  lock and compares to the saved one; `path_sets.model` derives from `catalog.working_snapshot`
  discovery, so added indexed definition files already invalidate previews (`stale-preview`/`inputs`).
  Unindexed additions fail earlier as `invalid-catalog` (no `reason`).
- Added `test_systura_pin.RoundTripTests.test_definition_file_added_after_preview_is_stale`.
- Suite: `python3 -m unittest discover -s tests -p 'test_systura_*.py'` → 211 OK, 80.4s.
- Remaining: implementation review; drop "acceptance pending" wording only after human acceptance.

## 2026-11-14 — Implementation review

- Added 8 R1 steps; suite 211 OK (74s) at `ac71a30`.

## 2026-11-14 — R1 review follow-ups

- addressed 8 R1 review steps.
- `publish._head` re-reads HEAD; mismatch with caller HEAD → `capture-race` (tests: detached
  capture + apply whose pre-write recheck sees moved HEAD writes nothing; both fail pre-fix).
- `catalog.current_catalogs` is the single HEAD/index/working construction (review, relationships,
  maintain `catalogs_for`, authoring `capture_inputs`/`bound_request`).
- `catalog.canonical_path` = single ownership predicate (load_records, reindex defs/rows, maintain
  destinations); `UNSAFE_PATH` gains `\`. Maintain parsers replaced by `prepare_reindex`.
- Legacy `maintain.apply` + aliases removed; 4 library-apply tests ported to token CLI.
- `Edge.as_json` replaces `history.edge_json`/`graph.edge`; `review.node` alias and
  `history.POSITIVE` removed. `History.revisions(id)` memoized (one pass per distinct tree);
  `allocations()` deleted; `load_records` hoists index split + path set.
- README tool/maturity sections rewritten (acceptance pending); R10 + D22 listed as stale status prose.
- Suite: `python3 -m unittest discover -s tests -p 'test_systura_*.py'` → 213 OK, 77s. Actual repo:
  validate 95 nodes/273 edges/46 incomplete; relationships check exit 0; status --all 72/99 (0.7s);
  reindex preview changed [].

## 2026-11-14 — Implementation review 2

- Added 2 R2 steps; suite 213 OK (78s) at `7fa854c`.

## 2026-11-14 — R2 review follow-ups

- addressed 2 R2 review steps.
- `publish.bound_request(..., expected, writes=, navigation=, allocations=, conflicts=)` is the single
  recapture → exact-bytes `capture-race` → request helper; authoring wrapper removed; maintenance uses
  it with `navigation=sorted(files)` (compare now bidirectional: recaptured files ≡ first capture).
- README: "Implementation review and human acceptance are pending".
- Suite: `python3 -m unittest discover -s tests -p 'test_systura_*.py'` → 213 OK, 75s. Actual repo:
  `systura_maintain.py reindex --non-material` preview exit 0, changed [], tree unchanged.

## 2026-11-14 — Implementation review 3

- Added 4 R3 steps; suite 213 OK (74s) at `b00f3b8`.

## 2026-11-14 — R3 review follow-ups

- addressed 4 R3 review steps.
- Relationship build `compute`: first `publish.capture` → one `current_catalogs` (single working
  parse) → `publish.bound_request`; top-level capture now only for `check`. Test
  `test_bound_request_rejects_working_change_since_first_capture`.
- `maintain.snapshot`/`maintain.git` deleted; `maintain.capture` = `publish.capture(navigation=
  catalog.markdown_paths(root))` (lstat-bracketed bytes over `working_snapshot` + `.md` set); same
  navigation list bound into `bound_request`. Post-apply pending uses `catalog.working_snapshot`.
- Shared observer in `systura_catalog`: `git_path`, `read_optional`, `observe_head` (symbolic via
  `rev-parse --symbolic-full-name`), `observe_history`, `observe_index` (+ `index_entries`, also
  used by `index_snapshot`), `observe_repository`. `publish._head/_index/_history_configuration`
  project it to manifest JSON; `review.fingerprint` = observation + roots + conflicts + working;
  `history.history_configuration` checks it (errors still `history-unavailable`).
- `authoring.set_marker` (replaces `marker_index` and `maintain.set_marker`); `authoring.prepared_problem`
  shared by `check_source`/`revision_target` (each keeps its own error code/reason).
- Fixed pre-existing flake: `test_error_codes_remain_distinct` used `R1@{sha[:7]}`, a valid N when
  all digits; now `R1@1a2b3c4`.
- Suite: `python3 -m unittest discover -s tests -p 'test_systura_*.py'` → 214 OK, 80s. Actual repo:
  validate/relationships check exit 0 (273); build and reindex previews changed []; tree unchanged.

## 2026-11-14 — Implementation review 4

- Added 7 R4 steps; suite 214 OK (80s) at `ebbf81a`.

## 2026-11-14 — R4 review follow-ups

- addressed 7 R4 review steps.
- `relationships check`: `graph.validate` counts + `index_matches: true` (no `relationships`); runs
  through new `review.read_capture` (one working capture → fingerprint → catalogs/pending) and
  `review.recheck` (capture hook) — test `test_check_rechecks_capture_boundary`. Build keeps `relationships`.
- `review.run` uses `read_capture`: one working capture instead of three; `recheck(root, before, paths)`.
- Diagnostics sorted once in `cli.main` (`cli.diagnostic_order`: location, line, code, source, kind,
  target; null → empty/0). Location sort is lexical (D10 < D14 < D5).
- `recover --apply` adds `journal` = `publish.journal_location` (root-relative Git path, absolute if
  outside root); `refuse_journal` reports the same location.
- Journal refusal: uniform `publish.refuse_journal` at every preview entry (authoring `author`, build,
  maintenance). Not in `bound_request`: apply's in-journal `recheck` calls it.
- `working_snapshot` reads index-row paths only when `canonical_path(path, id)`; others fail in `load_records`.
- Docs: revision-tooling (check payload), navigation-maintenance (preview refusal, recovery result).
- Suite: `python3 -m unittest discover -s tests -p 'test_systura_*.py'` → 218 OK, 86s. Actual repo:
  `relationships check` exit 0 (95 nodes, 273 edges, 171 reviewable, 46 incomplete); tree unchanged.

## 2026-11-14 — Implementation review 5

- Added 4 R5 steps; suite 218 OK (83s) at `f2304a4`.

## 2026-11-14 — R5 review follow-ups

- addressed 4 R5 review steps.
- Build preview/apply no longer emit `relationships` (removed, not frozen); test asserts absence.
- New non-CLI `scripts/systura_capture.py`: `fingerprint`, `CAPTURE_HOOK`, `capture_boundary`,
  `recheck`, `read_capture`, plus `current_state(root, head, working=None)` → (snapshots, catalogs,
  pending). `systura_relationships.py` no longer imports `systura_review`; build compute, build/
  maintain/authoring apply and `read_capture` all use `current_state`.
- Maintenance preview emits the proposed working catalog's diagnostics (`proposal` returns them);
  apply emits post-write working diagnostics. Frozen in plan/results.md for all previews/applies.
  Test `test_preview_and_apply_emit_working_catalog_diagnostics`.
- Suite: `python3 -m unittest discover -s tests -p 'test_systura_*.py'` → 219 OK, 84s. Actual repo:
  relationships check/build and reindex preview exit 0, 46 diagnostics each, changed []; tree unchanged.

## 2026-11-14 — Implementation review 6

- Added 2 R6 steps; suite 219 OK (83s) at `cf87051`.

## 2026-11-14 — R6 review follow-ups

- addressed 2 R6 review steps.
- New `capture.first_capture(root, head, conflicts, navigation=, writes=, parse_working=)` →
  (working Snapshot, catalogs): the one writer first capture (`publish.capture` + `current_catalogs`),
  used by authoring (pin/revision/init; `authoring.capture_inputs` deleted), maintenance
  (navigation-aware; `maintain.capture`/`catalogs_for` deleted) and relationship build. Plus
  `capture.pending(catalogs)`.
- `maintain.proposal`: HEAD/index parsed once per call; working parsed pre-write except reindex
  (drift; keeps pre-repair `reindex_pending`); proposed bytes parsed once for diagnostics.
  Preview pending is now pre-write (results.md). Test
  `test_preview_reports_pre_write_pending_and_apply_post_write` (change/retire: preview [] vs
  apply ['A','B']; fails on prior code). Test `snapshot` helper uses `publish.capture` directly.
- Suite: `python3 -m unittest discover -s tests -p 'test_systura_*.py'` → 220 OK, 84s. Actual repo:
  reindex/build previews exit 0, pending [], changed [], 46 diagnostics; tree unchanged.

## 2026-11-14 — Implementation review 7

- Added 1 R7 step; suite 220 OK (84s) at `8cf5a00`.

## 2026-11-14 — R7 review follow-ups

- addressed 1 R7 review step.
- `maintain.propose(files, prior, …)` → (proposed bytes, proposed catalog) over the already
  validated working catalog and its one preparation view; `plan` is now a thin pure wrapper
  (validates + prepares, for unit tests). `validate_output` returns (bytes, catalog);
  `index_files` takes the already-parsed definitions; `block_conflicts` takes the preparation
  and proposed catalog (`row_key` of its records replaces a `reindex_rows` re-parse).
  `proposal` prepares once and reuses the proposed catalog's diagnostics.
- Test `test_proposal_parses_each_working_byte_set_once` (change/retire: 2 working parses,
  reindex: 1; one preparation each); fails on prior code (4/4/1).
- Suite: `python3 -m unittest discover -s tests -p 'test_systura_*.py'` → 221 OK, 84s. Actual repo:
  reindex preview exit 0, pending [], changed [], 46 diagnostics; tree unchanged.

## 2026-11-14 — Implementation review 8

- Added 2 R8 steps; suite 221 OK (88s) at `ad278b8`.

## 2026-11-14 — R8 review follow-ups

- addressed 2 R8 review steps.
- `navigation-maintenance.md`: SHA/event-era "acquire new versions … reassess" and "New review
  events" prose replaced with numbered-revision/pin guidance (non-material keeps revision/pins,
  retire/restore allocate; `status --all`, explicit `preview-pin`/`apply-pin`); post-apply checks
  named (`systura_relationships.py check`, `systura_review.py validate`/`status --all`).
- `authoring.pin_proposal`/`revision_proposal` use `capture.pending(catalogs)` (init keeps its
  proposal-based pending).
- Suite: `python3 -m unittest discover -s tests -p 'test_systura_*.py'` → 221 OK, 85s.

## 2026-11-14 — Implementation review 9

- Added 2 R9 steps; suite 221 OK (83s) at `e3429b6`.

## 2026-11-14 — R9 review follow-ups

- addressed 2 R9 review steps (docs only; no code/tests changed).
- `glossary.md` "legacy version / assessment" and `attachments.md` boundary rewritten for the
  numbered CLI ("acceptance pending"; attachments never assigned revisions).
- `systure-README.md` stale-tool-status list now R10, D10, D15, D21, D22, D23, D24 (D21:99
  "Python tools still use D12/D16's format" found too); proposition bodies untouched.

## 2026-11-14 — Implementation review 10

- Added 1 R10 step; suite 221 OK (85s) at `97ca7c6`.

## 2026-11-14 — R10 review follow-ups

- addressed 1 R10 review step (matrix only; no code/tests changed).
- R20 cite → `retained_revisions_cover_side_branches_not_only_head`. R22 ambiguous
  `pin/revision:` label split (`revision: edit_after_preview_is_stale; pin:
  source_edit_after_preview_is_stale`). Scripted check: all 125 cited names resolve to
  `def test_…` in their labelled `tests/test_systura_<file>.py`.

## 2026-11-14 — Implementation review 11

- Added 3 R11 steps; suite 221 OK (88s) at `b935446`.

## 2026-11-14 — R11 review follow-ups

- addressed 3 R11 review steps.
- `capture.read_capture(root, head, known.entries)` fingerprints the loaded entries'
  `(path, sha256)`; `recheck(root, before)` re-reads those paths and compares digests
  (no second pre-capture read). Tests: `ReadCaptureBindingTests` in
  `test_systura_conflicts.py` (edit between `conflicts.load` and capture → `capture-race`).
- `working-with-versions.md`: adoption-time totals scoped to adoption; current totals via
  `validate`/`status --all`.
- `systura_navigation.rewrite` uses `catalog.fence_state` (local `FENCE` deleted);
  `History.roots` dropped.
- Suite: `python3 -m unittest discover -s tests -p 'test_systura_*.py'` → 223 OK, 83s.

## 2026-11-14 — Implementation review 12

- No new steps; suite 223 OK (84s) at `074d8cd`.

## 2026-11-14 — Test review

- Added 3 T1 steps.

## 2026-11-14 — T1 test review follow-ups

- addressed 3 T1 review steps.
- Deleted spy test `test_proposal_parses_each_working_byte_set_once`.
- Deleted production `systura_maintain.plan`; `test_systura_maintain.plan` is now a test
  helper composing production `parse` → `preparation` → `propose` (`proposal` order), so
  no-revision marker cases still fail in the strict parse.
- `adopted_repository_parses_without_writes`: asserts `systura/` working bytes + index
  entries unchanged; diagnostics are exactly the `incomplete-pin` set of unpinned
  reviewable edges (no count thresholds); skips on `CatalogError` (invalid uncommitted edits).
- Suite: `python3 -m unittest discover -s tests -p 'test_systura_*.py'` → 222 OK, 83s.

## 2026-11-14 — Test review 2

- Added 5 T2 steps; suite 222 OK (83s) at `44a621c`.

## 2026-11-14 — T2 test review follow-ups

- addressed 5 T2 review steps.
- Deleted `capture.capture_boundary`/`CAPTURE_HOOK` (no production test hook). New
  `tests/test_systura_capture.py` mutates real repository state between
  `capture.read_capture` and `capture.recheck` (graph `RACES` + retained-history races incl.
  conflict bytes) → `capture-race`; hook tests in catalog/graph/history deleted. Capture is
  state-independent, so `snapshot_races_both_states` is one in-process race set.
  `plan/verification.md`, `plan/follow-up-verification.md`, matrix R27 updated.
- Deleted `test_detached_head_movement_before_publication_writes_nothing`.
- `DiagnosticOrderTests`: subprocess `validate` (review) and `check` (relationships) on a
  fixture whose D1 line order (R3, D2, R2) differs from edge order.
- New non-test `tests/systura_fixtures.py` holds all shared builders/repositories
  (`Model`/`base`/`link`/`snapshot`, `Repo`/`RepoFixture`/`numbered`/`chain`,
  `BuildRepository`, `PinRepository`/`pin_model`, numbered `RecordsFixture`); no test module
  imports another. Maintenance and review use numbered `RecordsFixture` (no override).
  Every module passes standalone (`python3 -m unittest tests.test_systura_<x>`).
- Dropped the "preview must not write" assertion after the `plan` helper.
- Suite: `python3 -m unittest discover -s tests -p 'test_systura_*.py'` → 219 OK, 79s.

## 2026-11-14 — Test review 3

- Added 3 T3 steps; suite 219 OK (79s) at `f161179`.

## 2026-11-14 — T3 test review follow-ups

- addressed 3 T3 review steps.
- Dropped vacuous `before == snapshot` asserts after the pure `plan` helper in 4 maintain
  tests; renamed `…_fail_without_writing` → `test_reference_style_affected_links_fail`,
  `…_rejected_without_corruption` → `test_angle_bracket_destination_rejected` (matrix R23 cite updated).
- History: replaced in-process `retained_revisions_cover_side_branches_not_only_head` with
  subprocess `test_current_from_definition_despite_higher_side_branch_allocation`
  (`current R1` → `R1@1`; `history R1` lists side-branch revision 3); matrix R20 cite updated;
  all matrix test names resolve.
- Authoring round trip asserts the literal plan/publication.md manifest key set.
- Suite: `python3 -m unittest discover -s tests -p 'test_systura_*.py'` → 219 OK, 86s.

## 2026-11-14 — Test review 4

- Added 3 T4 steps.

## 2026-11-14 — T4 test review follow-ups

- addressed 3 T4 review steps.
- `maintain recover --apply` now validates `--known-conflict` (`conflicts.load`) before
  recovering; plan/authoring.md and `revision-tooling.md` state it. New conflicts tests
  `structure_commands_validate_but_do_not_block` (find/node/graph/validate: malformed →
  `invalid-conflict`; matching ID/N succeeds) and `recover_validates_conflict_input`; matrix R22 cites them.
- Deleted maintain `test_changed_preconditions_abort_apply`, conflicts
  `test_unchanged_conflict_file_rechecks_cleanly`, and `Repo.cli`'s unused `env`.
- History shallow/grafts legs assert exit 2 + `history-unavailable`.
- Suite: `python3 -m unittest discover -s tests -p 'test_systura_*.py'` → 219 OK, 79s.

## 2026-11-14 — Test review 5

- Added 3 T5 steps; suite 219 OK (80s) at `a2bac75`.

## 2026-11-14 — T5 test review follow-ups

- addressed 3 T5 review steps.
- Maintenance CLI nonmutation (`assert_reindex_rejected`, apply-refuses, usage-errors,
  preview/apply reindex, reindex capture/idempotence, complete-proposal) now uses the
  independent `tree_state` (filesystem bytes + `git ls-files -s`), not `publish.capture`.
- Deleted recovery copies (authoring `interrupted_pin_recovers_and_later_edit_refuses`,
  maintain `recovery_restores_partial_transaction_but_refuses_later_edits`); matrix R22/R23
  cite the authoring subprocess pair. Deleted 3 `plan`-helper duplicates of CLI cases.
- Suite: `python3 -m unittest discover -s tests -p 'test_systura_*.py'` → 214 OK, 82s.

## 2026-11-14 — Test review 6

- Added 4 T6 steps; suite 214 OK (75s) at `9b66278`.

## 2026-11-14 — T6 test review follow-ups

- addressed 4 T6 review steps.
- graph `refines_cycle_and_unknown_endpoint_fail` gains a subprocess unknown-endpoint leg
  (committed link to unindexed R7: graph/validate → `invalid-catalog`, head, target R7, no nodes/edges).
- status: new `committed_retire_allocation_makes_incoming_pins_stale`,
  `unpinned_edges_with_retired_endpoints_are_unassessed`, `pending_retire_is_pending_until_committed`
  (retired source/target × stale/unassessed/pending; fresh already covered); matrix R21 cites them.
  Retire simulated by committing archived + revision N+1 (as history tests do).
- Deleted maintain `revision_rejected_for_non_lifecycle_operation` and the unreachable guard in
  `maintain.propose` (only `proposal` calls it, passing a revision for retire/restore only).
- maintain title-change apply and live-owner recovery now compare independent `tree_state`.
- Suite: `python3 -m unittest discover -s tests -p 'test_systura_*.py'` → 216 OK, 77s.

## 2026-11-14 — Test review 7

- Added 5 T7 steps; suite 216 OK (77s) at `0d70418`.

## 2026-11-14 — T7 test review follow-ups

- addressed 5 T7 review steps.
- pin `source_target_and_prior_pin_identities_block` gains a repin leg (committed `D2@1` pin,
  D2 at 2: conflict `D2@1` blocks `preview-pin … --revision 2`; unrelated conflict passes).
- conflicts: new `status_blocks_pin_identity_distinct_from_current_target` (conflict `A@1` blocks
  `status --all --state head` where B pins A@1 and A is 2; working, pinning A@2, succeeds); matrix R21 cite.
  maintain rewritten-definition test: conflict `B@1` blocks `change A --title New` (label repair only).
- Literal expectations in catalog `check_both_states_is_read_only` (3/2/1/0) and authoring
  round-trip TSV; review obsolete commands assert `usage` exactly; conflict-binding comment fixed.
- Suite: `python3 -m unittest discover -s tests -p 'test_systura_*.py'` → 217 OK, 78s.

## 2026-11-14 — Test review 8

- Added 2 T8 steps; suite 217 OK (78s) at `de4f046`.

## 2026-11-14 — T8 test review follow-ups

- addressed 2 T8 review steps.
- maintain: new `retire_and_restore_leave_incoming_pins_unadvanced_and_stale` (token CLI; active B
  and archived C pin `A@1`; retire → A `Revision: 2`, restore → 3; paths repaired, `[A@1 — A]` kept;
  after each commit `status --all` reports both edges `stale`). Matrix R23 cites it.
- maintain title-change test asserts literal bytes of the touched files (A, archived B, requirements
  index, plus the relationships index apply publishes since the fixture has none); `plan` leg dropped.
- Suite: `python3 -m unittest discover -s tests -p 'test_systura_*.py'` → 218 OK, 79s.

## 2026-11-14 — Test review 9

- Added 4 T9 steps; suite 218 OK (80s) at `bb5c9ad`.

## 2026-11-14 — T9 test review follow-ups

- addressed 4 T9 review steps.
- history: new `exact_commit_selection_returns_each_state_path_after_move` (R1@1 moved across
  entities, same `Revision: 1`; `resolve --commit <each> --content` returns that commit's location
  and bytes). Matrix R20 cites it.
- graph `invalid_catalog_fails_with_attributed_state` covers find/node/graph for head and working.
- `systura_fixtures.Repo.write` takes an `entity` key (default `ex`); graph complete export adds a
  second-entity R3 with a cross-entity Refines edge to R1. Matrix R26/R27 updated.
- catalog `index_rows_outside_canonical_locations_are_never_read`: outside path is a FIFO; subprocess
  `check` must exit 2 `invalid-catalog` within a timeout; in-process snapshot assertions dropped.
- Suite: `python3 -m unittest discover -s tests -p 'test_systura_*.py'` → 219 OK, 81s.

## 2026-11-14 — Test review 10

- Added 3 T10 steps; suite 219 OK (79s) at `2ad4b83`.

## 2026-11-14 — T10 test review follow-ups

- addressed 3 T10 review steps.
- history `squash_retains_only_reachable_states`: after branch deletion, `resolve D1@1 --commit
  <intermediate>` → `history-unavailable`/`not-retained`; R2@2 committed only on a deleted branch →
  `revision-unavailable`.
- maintain: `reindex_prior_ownership_rejected` adds an entity/type reassignment leg (CLI, `invalid-catalog`);
  `plan`-driven `reindex_refuses_type_reassignment` deleted; `propose`'s unreachable `entity/type` and
  "indexed definitions disappeared" guards removed (admission/strict parse cover them).
- pin: new `pending_non_material_source_edit_is_pinned_as_reviewed` (edited D1 prose kept, `Revision: 1`,
  `[D2@1 — Store]`); matrix R22 cites it.
- Suite: `python3 -m unittest discover -s tests -p 'test_systura_*.py'` → 219 OK, 81s.

## 2026-11-14 — Implementation review 13

- No new steps; suite 219 OK (81s) at `a6d2509`. Actual repo: `validate` 108 nodes/285 edges,
  46 `incomplete-pin`; `status --all` 125 fresh/46 unassessed.

## 2026-11-14 — Test review 11

- Added 5 T11 steps.

## 2026-11-14 — T11 test review follow-ups

- addressed 5 T11 review steps.
- status: new `historical_event_files_do_not_affect_freshness` (committed malformed
  `systura/assessments/old.json`; `status --all` head/working equal pre-event results, bytes unchanged);
  vacuous assessments-absence assertion dropped. Matrix R21/R24 cite it.
- catalog: deleted `bounded_preparation_yields_complete_valid_proposal`,
  `preparation_rejects_extra_draft_and_existing_marker` (init subprocess suite covers them).
- maintain: `plan`-driven `invalid_destinations_titles_and_collisions_are_rejected` deleted; its unique
  legs moved into `cli_change_rejects_collisions_and_invalid_destinations` (other-entity/archived
  destinations, empty/tab/`[unsafe]` titles → `invalid-maintenance`; unindexed destination file owned by
  another ID → `invalid-catalog`, catalog validation precedes destination checks).
- maintain `recovery_rejects_absolute_and_git_metadata_paths` now subprocess `recover --apply`: exit 2
  `unsafe-recovery`, `location`, journal retained, `notes.md`/`.git/config` unchanged. Matrix R23 cites it.
- Help: manual `--help` check recorded as matrix R24 row (gaps: maintain selected state implicit; review
  reads not labelled "no writes").
- Suite: `python3 -m unittest discover -s tests -p 'test_systura_*.py'` → 217 OK, 91s.

## 2026-11-14 — Test review 12

- Added 4 T12 steps; suite 217 OK (91s) at `74e45f0`.

## 2026-11-14 — T12 test review follow-ups

- addressed 4 T12 review steps.
- authoring: new `allocating_writers_refuse_contention_and_remaining_journal` (apply-revision, init-marker,
  maintain retire/change apply under held `writer_lock` → `writer-busy`; with remaining journal →
  `recovery-required`; independent `tree_state` bytes/index unchanged). Matrix R22 row 1 cites it.
- maintain: new `rename_and_move_repair_pinned_labels_and_keep_edges_fresh` (token-CLI change title+path;
  active B and archived C `[A@1 — New](…A-renamed.md)`, A `Revision: 1`, both edges `fresh` after commit).
  Matrix R23 row 1 cites it.
- authoring round-trip: token computed independently (`hashlib`/`json` per plan/publication.md); literal
  request key set, `version == 1`.
- Help: review `--help` lists read-only commands, `--state` defaults, preview/apply effects; maintain
  `--help` states working-tree-only state and write effects. Manual `--help` (3 scripts, exit 0)
  re-recorded in matrix R24; no "Not stated" remains.
- Suite: `python3 -m unittest discover -s tests -p 'test_systura_*.py'` → 219 OK, 92s.

## 2026-11-14 — Test review 13

- Added 4 T13 steps; suite 219 OK (92s) at `6bdc88d`.

## 2026-11-14 — T13 test review follow-ups

- addressed 4 T13 review steps.
- pin: new `duplicate_selected_edge_is_rejected` (two `Depends on` D2 lines → `invalid-catalog`, D1
  unchanged); matrix R22 row 2 cites it.
- init `existing_or_malformed_marker_is_not_repaired`: `Revision: 2`, `Revision: 01`, duplicated marker legs
  (each `invalid-catalog`, draft unchanged).
- maintain: deleted `plan`-helper `corrupt_index_cannot_redirect_another_logical_target` and
  `reindex_repairs_authoritative_title_and_new_definitions`; unnumbered-new-definition now token-CLI
  (`assert_reindex_rejected('working', 'missing revision marker')`); `reindex_numbered_unindexed_addition`
  applies the valid addition (N row, `Revision: 1` kept) after its rejection leg (post-apply N is indexed, so
  the rejection must precede apply).
- authoring: deleted `CanonicalTests`; `malformed_saved_response_is_usage` gains a `NaN` leg.
- Suite: `python3 -m unittest discover -s tests -p 'test_systura_*.py'` → 217 OK, 96s.

## 2026-11-14 — Test review 14

- Added 1 T14 step; suite 217 OK (93s) at `dbdca35`.

## 2026-11-14 — T14 test review follow-ups

- addressed 1 T14 review step.
- pin: new `target_edit_after_preview_is_refused` (preview CLEAN, edit D2 prose, `apply-pin` → exit 2
  `invalid-pin` `target-pending`, D1 unchanged); matrix R22 row 1 cites it.
- Suite: `python3 -m unittest discover -s tests -p 'test_systura_*.py'` → 218 OK, 95s.

## 2026-11-14 — Test review 15

- Added 2 T15 steps; suite 218 OK (97s) at `69e8b4b`.

## 2026-11-14 — T15 test review follow-ups

- addressed 2 T15 review steps.
- maintain `retirement_rebases_incoming_outgoing_and_external_navigation`: token-CLI `retire A` → commit →
  `restore A`; asserts literal archived/restored A bytes (`Revision: 2`/`3`, outgoing `../U-record.md` ↔
  `U-record.md`), B's incoming path, and `notes.md` fragment link rebased with `A@abcdef` kept. `plan` leg deleted.
- maintain `ignored_canonical_definitions_are_not_silently_omitted`: token-CLI `reindex --non-material`
  (preview diff adds the N row; apply writes it). `plan` leg deleted. Neither test is cited in the matrix.
- Suite: `python3 -m unittest discover -s tests -p 'test_systura_*.py'` → 218 OK, 98s.

## 2026-11-14 — Test review 16

- Added 2 T16 steps; suite 218 OK (97s) at `e148244`.

## 2026-11-14 — T16 test review follow-ups

- addressed 2 T16 review steps.
- maintain `move_rebases_self_links_and_preserves_ordinary_label`: token-CLI `change A --path …A-renamed.md
  --non-material` apply; asserts `[Self](A-renamed.md#subject)`, `Revision: 1` kept, and `notes.md`
  `[Custom label](…A-renamed.md)` rebased.
- maintain `reference_style_affected_links_fail` / `angle_bracket_destination_rejected`: commit, then token-CLI
  `retire A` → `assert_rejected` `invalid-maintenance` (`outside supported` / `unsupported`), no writes.
- maintain `recovery_cannot_interrupt_live_transaction_owner`: hand-written journal (literal original/partial A
  bytes); subprocess `recover --apply` refused `writer-busy` under lock, then restores original.
- Deleted `plan`/`snapshot` helpers and unused `catalog`/`parse`/`preparation`/`propose`/`recover`/`capture`
  imports. Matrix R22/R23 cites annotated.
- Suite: `python3 -m unittest discover -s tests -p 'test_systura_*.py'` → 218 OK, 98s.

## 2026-11-14 — Test review 17

- Added 2 T17 steps; suite 218 OK (97s) at `9a1d3d3`.

## 2026-11-14 — T17 test review follow-ups

- addressed 2 T17 review steps.
- revision `allocation_on_other_ref_after_preview_is_stale`: preview material R1, then `commit-tree` + `update-ref`
  R1 `Revision: 2` on `refs/heads/other` (scratch index; worktree/index untouched); `apply-revision` → exit 2
  `stale-preview` `inputs`, R1 `Revision: 1`, no journal; fresh preview allocates 3. Matrix R22 row 3 cites it.
  Optional maintenance `retire` leg not added. `systura_fixtures.git_in` gained `input=`.
- maintain renamed to `destination_created_after_preview_is_rejected_as_unindexed_definition`; asserts
  `invalid-catalog`, message `unindexed definitions`, `detail.location` = new path.
- Suite: `python3 -m unittest discover -s tests -p 'test_systura_*.py'` → 219 OK, 99s.

## 2026-11-14 — Test review 18

- No new steps; suite 219 OK (99s) at `b3f0ad9`.

## 2026-11-14 — Test review 19

- Added 5 T19 steps; suite 219 OK (100s) at `855831e`.

## 2026-11-14 — Implementation review 14

- Added 2 R14 steps to be addressed; suite 219 OK (90s).

## 2026-11-14 — T19 nonmutation checks

- Addressed T19 shared nonmutation oracle, including the existing partial edits.
- Full Systura unittest discovery: 219 tests passed (see command below).
  `python3 -m unittest discover -s tests -p "test_systura_*.py"`.

- T19: removed the duplicate staged write. Graph module tests passed.

- T19: moved draft-read rejection into GrammarTests; assert code and reason. Catalog: 26 tests passed.

- T19: named and reset reindex stale-input cases. Focused test passed after correcting the staged case to stage a valid prose edit, not an inconsistent title.

- T19: split maintenance by concern; eight pure rewrite tests use no Git fixture. Shared review subprocess helper. Maintenance/navigation: 47 tests passed.

- R14: lifecycle preview/apply scopes are retire/restore; literal CLI assertions pass. Maintenance: 39 tests passed.

## 2026-11-14 — R14 saved request validation

- Addressed the remaining R14 step: complete nested request validation before dispatch, including operation arguments, types, affirmations and classifications. Malformed input returns usage/exit 2.
- Subprocess pin/revision/init cases use independently recomputed valid tokens; verify exact tree/index nonmutation and no journal. Two older malformed-request expectations were updated to match schema-first refusal.
- Full suite: `python3 -m unittest discover -s tests -p "test_systura_*.py"` — 220 passed, 94.099 seconds, exit 0. Earlier focused run: 2 expected-code failures, corrected before this full run.
- Addressed all 7 T19/R14 review steps. Design unchanged; acceptance-dependent S7 item remains unchecked.

## 2026-11-14 — Implementation review 15

- Added 1 step to be addressed.

- 2026-11-14 — addressed 1 review step (R15). Writers retain and compare the
  first manifest, recheck loaded conflict digests and navigation discovery, and
  load history from captured ref object IDs. New output paths are explicit absent
  extensions. Real-Git boundary tests reject staged-only, ref, conflict-file and
  same-byte replacement changes without writes or journals. Full suite: 221 tests
  passed (`python3 -m unittest discover -s tests -p 'test_systura_*.py'`).

## 2026-11-14 — Implementation review 16

- Added 1 step to be addressed.

- R16 (2026-11-14): addressed 1 review step. Captured roots peel tags before
  checking object type; missing/corrupt objects fail with `history-unavailable`,
  while valid blob/tree refs remain supported. Real-Git subprocess regressions
  cover preview/apply refusal, unchanged files/index, and no journal. The new
  regression failed in all four damage cases before the fix. After the fix,
  `python3 -m unittest tests.test_systura_revision`: 15 passed, 9.071s, exit 0;
  `python3 -m unittest discover -s tests -p 'test_systura_*.py'`: 223 passed,
  97.896s, exit 0. Human acceptance remains pending.

## 2026-11-14 — Implementation review 17

- Added 2 steps to be addressed.

- R17: addressed 1 review step. Unavailable retained trees now fail closed;
  parent-tree inspection distinguishes absent models. Missing/corrupt independent
  adoption-root tests failed before the fix and pass for history/preview/apply
  with no file/index changes or journal. Revision/history suites: 40 passed.

- R17: addressed 1 review step. Reads and writers share raw ref observation;
  read-side history uses captured object IDs. Real-Git tag/blob/tree boundary
  regressions failed before the fix and now reject changes with capture-race
  without writes. A removed-branch test confirms captured history roots remain
  in use. Full Systura suite: 226 passed, 101.192s; git diff --check clean.

## 2026-11-14 — Implementation review 18

- Added 2 steps to be addressed.

- 2026-11-14: Addressed R18 current-blob review step. Shared batch reads validate
  headers, blob types and payload bounds; HEAD/index failures carry state/path.
  Real-Git missing HEAD/staged-only blob tests cover reads, preview and apply,
  unchanged files/index and no journal. Revision suite: 17 tests passed.

- 2026-11-14: Addressed R18 working-path type review step. Reject non-regular
  definition/index paths and non-directory scan ancestors with attributed
  working `invalid-catalog` errors before reads. Bounded real-Git subprocess
  tests cover FIFO/directory definitions and indexes, invalid ancestors, both
  HEAD/working validate and graph, no partial graph and unchanged bytes/types/index.
  Catalog suite: 27 passed. Full Systura suite: 228 passed (105.451 s).
  Both R18 review steps are complete; design.md unchanged.

## 2026-11-14 — Implementation review 19

- Added 1 step to be addressed.

- 2026-11-14: Addressed 1 review step (R19). Validate existing ancestors and
  leaves before recovery reads/writes; reject unsafe types with attributed errors
  and retain the journal. Bounded real-Git tests cover FIFO/directory leaves,
  symlink leaves/ancestors, dangling links, file ancestors, unchanged bytes/types/
  index, and valid absent-path rollback. Recovery: 4 passed; full Systura suite:
  230 passed (105.388 s). design.md unchanged.

## 2026-11-14 — Implementation review 20

- Added 1 step to be addressed.

- 2026-11-14 — addressed 1 review step (R20). Shared model-symlink validation
  now runs before current absence and retained adoption classification. Real-Git
  regressions cover all six type indexes and relationship TSV in staged, HEAD,
  retained, and independent symlink-only catalogs; errors identify state/path
  and retained commit, with no partial result, mutation, or journal. Absent
  optional indexes remain supported. Full Systura suite: 232 passed (127.557 s).

## 2026-11-14 — Implementation review 21

- Added 1 step to be addressed.

- 2026-11-14 — addressed 1 review step (R21). Validate Git scan-ancestor modes
  before leaf filtering and retained adoption classification; retain tree entries
  during enumeration and attribute invalid retained modes to their commit.
  Real-Git symlink, regular-file and gitlink regressions cover current and retained
  states, preview/apply refusal and nonmutation. Full Systura suite: 233 passed
  in 157.374 s. Human acceptance remains pending.

## 2026-11-14 — Implementation review 22

- Added 1 step to be addressed.

- 2026-11-14 — addressed 1 review step (R22). Replaced recursive Refines DFS
  with an explicit stack and constant-time active membership; preserved cycle
  attribution. Real-Git deep-chain/cycle regressions verify complete export,
  structured refusal and nonmutation. Full Systura suite: 234 passed (159.540 s).

## 2026-11-14 — Implementation review 23

- Added 1 step to be addressed.

- 2026-11-14 — addressed 1 review step (R23). Cycle errors identify the
  detected closing edge. Real-Git validate/graph regression verifies multiple-parent
  attribution, matching diagnostics, no partial graph and unchanged files/index.
  Deep-chain coverage retained. Full Systura suite: 235 passed (159.938 s).

## 2026-11-14 — Implementation review 24

- Added 1 step to be addressed.

- R24: addressed 1 review step. Pin/marker edits preserve parser-accepted line
  terminators; init uses the heading terminator. Real-Git byte checks cover
  preview/apply, no-ops, init and retire/restore. Full suite: 237 passed;
  `git diff --check` clean.

## 2026-11-14 — Implementation review 25

- Added 1 step to be addressed.

- R25: addressed 1 review step. Detect HTML and nested-label containers before
  consuming inline links; remove supported matches by source span, not text.
  Real-Git preview/apply revalidation rejects incoming and moved-definition
  cases without file/index changes or journals. Code examples remain literal.
  Full Systura suite: 240 passed (206.774 s); `git diff --check` clean.

## 2026-11-14 — Implementation review 26

- Added 1 step to be addressed.

- R26: addressed 1 review step. Reindex checks IDs absent from HEAD regardless
  of working index rows. Real-Git preview/apply regressions reject invalid new
  revisions and retained-ID reuse without mutation or journals; valid new IDs
  and existing prepared revisions remain supported. Full suite: 243 passed
  (205.882 s); `git diff --check` clean.

## 2026-11-14 — Implementation review 27

- Added 1 step to be addressed.

- 2026-11-14 — addressed 1 review step (R27). Shared 100-digit revision
  admission covers text and integer inputs; documented the implementation limit.
  Maximum-value serialization and allocation-overflow checks pass. Full Systura
  suite: 245 passed in 208.050 s; `git diff --check` clean.

## 2026-11-14 — Implementation review 28

- Added 1 step to be addressed.

- R28: addressed 1 review step. Resolve unsupported destination tokens before
  affected-path comparison. Real-Git tests cover image/reference/HTML dot segments
  across change, retire, restore and reindex; preview/apply refusals preserve
  files/index and create no journal. External URLs/code and supported links remain
  covered. Initial regression run reproduced acceptance (plus one fixture reset
  defect, corrected). `python3 -m unittest discover -s tests -p 'test_systura_*.py'`:
  247 passed in 214.933 s, exit 0. Design unchanged; human acceptance pending.

## 2026-11-14 — Implementation review 29

- Added 1 step to be addressed.

- R29: addressed 1 review step. Removed the literal-path fallback for unsupported
  local encoded/query destinations. All 24 real-Git operation/syntax cases first
  reproduced acceptance, then passed preview/apply rejection with source attribution,
  unchanged files/index and no journal. External URLs/code remain preserved.
  Full Systura suite: 249 passed in 229.845 s; `git diff --check` clean.

## 2026-11-14 — Implementation review 30

- Added 1 step to be addressed.

- 2026-11-14 R30: addressed 1 review step. Destination validation now checks
  navigation contexts, not prose tokens. Exact-byte real-Git success cases cover
  title/path change, lifecycle and prepared reindex; R28/R29 refusals remain.
  Full Systura suite: 251 passed (233.619 s).

## 2026-11-14 — Implementation review 31

- Added 1 step to be addressed.

- 2026-11-14 R31: addressed 1 review step. Container-prefixed reference
  definitions now fail with source attribution. All 16 real-Git cases reproduced
  the gap before the fix; preview/apply refusals now preserve files/index and
  leave no journal across change, lifecycle and reindex. Code examples remain
  unchanged. Full Systura suite: 253 passed (257.654 s). Design unchanged.

## 2026-11-14 — Implementation review 32

- Added 1 step to be addressed.

- 2026-11-14 R32: addressed 1 review step. Mask escaped delimiters before
  navigation matching; preserve original bytes and repair links after even
  backslash runs. Added pure and real-Git preview/apply regressions across
  change, lifecycle and prepared reindex. Final verification:
  `python3 -m unittest discover -s tests -p 'test_systura_*.py'` — 255 passed
  in 257.896 s, exit 0. Human acceptance remains pending.

## 2026-11-14 — Implementation review 33

- Added 1 step to be addressed.

- 2026-11-14 R33: addressed 1 review step. Code openers respect backslash
  parity; closing runs inside code retain literal backslash behavior. Pure and
  real-Git change/lifecycle/reindex regressions pass. Full Systura suite:
  257 passed in 261.077 s. Human acceptance remains pending.


## 2026-11-14 — Bounded acceptance review

- User directed an end to unrestricted review cycles and requested the remaining
  docs, test-shaper and code-shaper reviews. Added acceptance-review.md with the
  existing R19–R27 baseline, blocker criteria and an explicit human stopping rule.
  Corrected task/orchestration status and condensed the working-state bootloader.
  No requirement, proposition or protocol boundary was weakened.
- Completed one read-only delegated pass for each requested concern. Docs found
  one R25 blocker: stale model-index implementation status. Test-shaper and
  code-shaper found no blockers; quality findings are non-blocking. Evidence and
  exact locations are in acceptance-review-results.md. No fixes were started.
- Parent full suite: `python3 -m unittest discover -s tests -p 'test_systura_*.py'`
  completed, 257 tests in 259.509 s, OK. Targeted reviewer checks and the deliberate
  Git-signing fixture failure are recorded separately in the results.
- Human decision remains pending on the bounded documentation remedy and acceptance.
  No production code or test changes; no automatic further review or closure.


## 2026-11-14 — B1 documentation correction

- User authorized fixing the documentation blocker. Corrected current implementation
  status in systura/INDEX.md and systura/systura-cli/INDEX.md; linked the bounded
  review evidence and labelled adoption counts/tooling observations as historical.
- Marked B1 resolved in acceptance records, checklist, orchestration and working state.
  Human acceptance is still pending. Optional review findings remain unchanged.
  No proposition, pin, protocol, production code or test was changed.
- Targeted checks: all 54 local links in the two indexes resolve; identified stale
  statements are absent; acceptance-pending wording remains. Working validate and
  relationship check both exited 0. `git diff --check` passed. No full-suite rerun
  or general re-review was needed for this documentation-only correction.


## 2026-11-14 — Authorized code-shaper cleanup

- User authorized the two recorded code-shaper concerns. Plan and steps were written
  before edits. No change to requirements, JSON/token contracts or Markdown support.
- Added keyword-only named `publish.Proposal` results with explicit publication_inputs
  conversion to the unchanged publisher tuple. Authoring, maintenance and relationship
  build use the same fields; no positional preview metadata or compatibility shim.
  Build shared the same tuple issue, so its producer and callers were included.
- Extracted single-link transformation, inline transformation with explicit consumed
  spans, and residual validation. Removed closure mutation while preserving original
  byte slices, masking offsets, container exclusions, refusal messages and order.
- Before edits: 16 pure navigation tests passed. First focused invocation named a
  nonexistent tests.test_systura_build module: 55 tests passed plus one loader error.
  Build cases actually live in test_systura_authoring. Corrected command:
  `python3 -m unittest tests.test_systura_navigation tests.test_systura_authoring tests.test_systura_pin`
  — 55 passed in 23.393 s, exit 0. Existing behavior tests needed no changes.
- All Systura scripts parse with Python 3.10 grammar; diff whitespace check passes.
  Full suite: `python3 -m unittest discover -s tests -p 'test_systura_*.py'`
  — 257 passed in 275.586 s, exit 0. Output: /tmp/task012-code-shaper-suite.log.
  Test-shaper and optional documentation findings remain unchanged; human acceptance
  remains pending. No further general review was started.
