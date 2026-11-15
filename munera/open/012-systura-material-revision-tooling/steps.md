# Steps

Current phase: bounded acceptance review; see [review scope and stopping rule](acceptance-review.md).
Implementation and R1–R33 follow-ups are complete. Human acceptance is pending.

## P1 — Reconcile attributed plan-review follow-ups

The checked items below complete planning only. [Design follow-ups](design-steps.md)
retain review attribution; [contracts](plan.md) and named future tests define execution.

- [x] Executable cross-process preview/apply and complete captured-input manifest:
      [publication](plan/publication.md); caller-carried request, canonical token,
      same lock/journal, source/ref/index/conflict rechecks.
- [x] Explicit authoring invocation, bounded init preparation and repeated pending
      revision handling: [CLI](plan/cli.md), [authoring](plan/authoring.md).
- [x] Known-conflict ID/revision identity, schema, applicability and apply rechecking:
      [authoring](plan/authoring.md).
- [x] Catalog-level DAG adoption, sibling/merge/multiple-root and historical paths:
      [history](plan/history.md).
- [x] HEAD/working path-set, exact-byte and pending capture boundaries:
      [snapshots](plan/snapshots.md).
- [x] Complete command/JSON inventory and real entry-point mapping:
      [CLI](plan/cli.md), [results](plan/results.md).
- [x] Align all errors to exit 2; successful outstanding reports exit 0:
      [CLI](plan/cli.md).
- [x] Restore four freshness statuses, separate lifecycle and edge-identifying errors:
      [results](plan/results.md).
- [x] Restore all-occurrence numbered resolution and distinct full-commit selection:
      [history](plan/history.md).
- [x] Ignore replacement objects while retaining original provenance; reject shallow/
      grafted history and synthetic-only selectors: [history](plan/history.md).
- [x] Add actual-repository current/resolve/history and recorded revision-1 smoke:
      [verification](plan/verification.md).

## P2 — Reconciled-plan ambiguity follow-ups

- [x] Freeze retained-read current validation, repository-wide pending scope, error
      attribution and recapture in [snapshots](plan/snapshots.md); add named real-Git
      subprocess cases in [follow-up verification](plan/follow-up-verification.md).
- [x] Freeze reindex-only working preparation, strict staged validation, prior-index
      ownership and pre-/post-repair pending in [reindex](plan/reindex.md); add named
      manual-title/move/new-ID/staged-drift/malformed-marker subprocess cases.

## S1 — Shared catalog/link model + parsing (R19, D25)

- [x] Create `scripts/systura_catalog.py` over explicit committed/staged/working bytes:
      exactly one positive canonical marker; shared definition/typed-edge model.
- [x] Rewrite `scripts/systura_relationships.py`: final-@ pins, six kinds, explicit
      missing bases; reject malformed pins/markers, duplicate logical triples,
      wrong endpoints/titles/paths/types, symlinks, unindexed definitions, live fenced
      pseudo-assertions; requirement-only acyclic Refines across archives/entities.
- [x] Preserve sorted logical three-column TSV; validate before build; check detects
      drift without writes. Build publication lands on shared boundary in S4.
- [x] Test Catalog/grammar family in `tests/test_systura_catalog.py`, including
      multiple Refines parents vs dependency cycles; bounded init parsing exception.
      Reindex preparation view moved to S5 (maintenance-owned; see implementation.md).
- [x] Run S1 tests completely, append evidence, commit.
- [x] Follow-up (S2/S5): migrate `systura_versions.py`/`systura_maintain.py` off the
      legacy `systura_relationships.assertions` tuple shim, then delete the shim.
- [x] Follow-up (S6): working-capture lstat/byte rechecks and `capture-race`; S1
      adapters capture exact bytes once without race detection.

## S2 — Retained-occurrence history (R20, D26)

- [x] Retained history engine in new `scripts/systura_history.py` (not a rewrite of
      `systura_versions.py`, which stays only for legacy event consumers until S4/S5):
      captured refs plus HEAD, all parents, historical indexes, grouped exact states
      retaining every commit, `allocations()`.
- [x] Implement DAG adoption and named branch/merge/corruption/move fixtures in
      [verification](plan/verification.md); ignore replace objects/roots, preserve
      original history; reject shallow/grafts/unavailable provenance.
- [x] Implement current/resolve/history contracts, optional exact full commit/content,
      pending/null committed references, structured exits (`systura_review.py`).
- [x] Follow-up (S4): known-conflict resolution for resolve/history/current
      (`scripts/systura_conflicts.py`; `tests/test_systura_conflicts.py`).
- [x] Add `tests/test_systura_history.py`: same-number multiple states, cherry-pick/
      merge, squash retained/lost refs, unknown/absent/mismatched exact selections.
- [x] Exercise retained-read pending/context/error subprocess cases in
      [follow-up verification](plan/follow-up-verification.md), without substituting
      current bytes into retained occurrences.
- [x] Follow-up (S6): `retained_capture_races` needs the deterministic capture hook;
      S2 rechecks HEAD/raw HEAD/roots/raw index/shallow/grafts/working bytes but has
      no coordinated race test yet.
- [x] Run S2 tests completely, append evidence, commit.

## S3 — Freshness status (R21, D29)

- [x] Implement status ID/all with explicit selected state; dependencies/addresses
      arrays, all endpoint revisions/lifecycle/pending fields. Errors precede pending,
      then unassessed/stale/fresh; no retired status, approval or transitive inference.
- [x] Add `tests/test_systura_status.py`: A→B→C propagation/stopping, higher valid pin,
      current rollback, both kinds, all missing pins, source/target pending, retired
      endpoint states, unavailable/conflicted basis precedence and adverse prose.
- [x] Run S3 tests completely, append evidence, commit.
- [x] Follow-up (S4): status must honour `--known-conflict` identities (blocked target
      revisions → `known-conflict` error) once the S4 schema exists.

## S4 — Guarded authoring/publication + interface break (R22/R24)

- [x] Extend/extract the existing maintenance publisher, one lock/journal; implement
      complete request/manifest/token round trip and revalidation before every write.
      `scripts/systura_publish.py`; maintain's legacy apply/recover delegate to it.
- [x] Implement known-conflict schema + global option; read blocking (current/resolve/
      history/status); build validates/binds conflict paths+digests into its capture.
- [x] Explicit pin affirmation/source classification: `preview-pin`/`apply-pin`
      (`scripts/systura_authoring.py`, `tests/test_systura_pin.py`).
- [x] Material/non-material/prepared revision flow (`preview-revision`/`apply-revision`),
      blocking ANY known conflict for the allocated ID (`tests/test_systura_revision.py`).
- [x] Bounded init flow (`preview-init-marker`/`init-marker`) over `catalog.prepare_init`
      (`tests/test_systura_init.py`).
- [x] Follow-up (S5): `systura_maintain.py` accept/validate `--known-conflict` and block
      rewritten-definition/lifecycle-allocation conflicts (still legacy argparse).
- [x] Route relationship build through same publisher; preserve guarded recovery.
- [x] Follow-up (S5): maintenance change/retire/restore/reindex adopt `publish.apply`
      tokens + JSON envelope (still legacy argparse/stderr and snapshot-equality recheck).
      Done S5 pass 5 (CLI only; library `apply(root,before,after)` kept for unit tests).
- [x] Remove live event operations/imports and unused assessment runtime without
      reading/writing historical JSON; reject obsolete CLI paths, no SHA fallback.
- [x] Follow-up (S7): `systura/systura/revision-tooling.md` still documents removed
      `check`/`report`/`assess` commands; rewrite with the help/usage update.
- [x] Add `tests/test_systura_authoring.py`: named publication/authoring/CLI cases,
      contention, failed complete validation, interrupted writes, later-edit recovery
      refusal and byte-identical old events; subprocess examples/errors exit 2.
- [x] Run S4 tests completely, append evidence, commit.

## S5 — Navigation/lifecycle preservation (R23)

- [x] Navigation rewrite: pinned/unpinned canonical labels (title repaired, N kept),
      archived sources, custom labels/examples/exact citations; unsupported syntax fails.
- [x] Follow-up (S5): maintenance fixtures still unnumbered/legacy `systura_versions`
      parse; migrate `plan`/`validate_output` to `systura_catalog` with numbered markers.
- [x] Follow-up (S5/S7): delete `systura_versions.py` + `relationships.assertions` shim;
      only remaining users are `test_systura_review.VersionTests`/`GitFixture.ref`.
- [x] Distinct retire/restore lifecycle allocations (HEAD/index/working agreement,
      above every retained allocation; repaired sources keep numbers).
- [x] Preview-bound (token) change/retire/restore/reindex via `publish.apply`; no
      redirects, source cascades or pin advancement.
- [x] Remaining maintenance tests: old-index repair, collisions, malformed catalogs,
      missing old paths, symlinks and idempotence through the token CLI.
- [x] Follow-up (S5): reindex preview `pending` currently uses the proposed (post-repair)
      catalog; switch to pre-repair inputs with the reindex preparation view.
- [x] Implement the reindex preparation-only catalog view in `systura_catalog.py`
      (moved from S1), per [reindex](plan/reindex.md).
- [x] Remaining reindex cases: `reindex_manual_move_preparation` (archived incoming),
      `reindex_complete_proposal_required`, `reindex_capture_and_idempotence` via CLI.
- [x] Exercise [reindex preparation cases](plan/follow-up-verification.md) through
      subprocess preview/apply, including pre-repair versus post-write pending and
      rejection/nonmutation before publication.
- [x] Update/run `tests/test_systura_maintain.py` completely, preserve existing
      lock/journal safety coverage, append evidence, commit. (S5 pass 9: 53 OK)

## S6 — Discovery + graph export (R26/R27, D32)

- [x] Create `scripts/systura_graph.py`: pure projections over the shared validated
      catalogs (no parser); wired as `find`/`node`/`graph`/`validate` in `systura_review.py`.
- [x] Full capture boundary for both states: lstat/path-set/directory/raw-index/backing
      rechecks + deterministic capture hook (`capture-race`); also closes S1/S2 follow-ups.
- [x] Implement find/node/graph/validate JSON contracts, exact content/adjacency,
      deterministic complete export, isolated/retired nodes and all kinds.
- [x] Add `tests/test_systura_graph.py`: pending separation, independent JSON consumer,
      search misses vs unknown/invalid/missing model, valid empty graph, nonmutation.
- [x] `snapshot_races_both_states` in `tests/test_systura_graph.py` (needs hook above).
- [x] Run S6 tests completely, append evidence, commit.
- [x] Follow-up (S7): authoring/maintenance previews still use `publish.capture`'s own
      manifest (lstat+sha per file); consider reusing `catalog.working_snapshot.inventory`
      for directory listings so preview file-set additions are bound identically.
      Resolved without reuse: `apply` recomputes the whole manifest, whose
      `path_sets.model` comes from rediscovery; regression
      `test_definition_file_added_after_preview_is_stale` (S7 pass 6).

## S7 — Acceptance, implementation review and handoff (R25, D30)

- [x] Complete per-criterion R19–R27 acceptance matrix with actual evidence.
      [acceptance-matrix.md](acceptance-matrix.md) (S7 pass 5; added rebase/merge history test).
- [x] Run ALL `tests/test_systura_*.py` to completion; record exact commands, counts,
      runtime, exits, failures/re-runs. Killed suites and old parser are not success.
- [x] Run full [actual-repo smoke matrix](plan/verification.md) on one clean H,
      including current/resolve/history of revision 1; record SHAs/paths/outputs,
      environment, dynamic counts and byte/index/status nonmutation. (S7 pass 3, H=da691bf)
- [x] Verify historical assessment JSON and preexisting unresolved/adverse links/prose
      preserved; no new/revised Addresses cleared for acceptance. (S7 pass 4)
- [ ] Update help/usage/README and selected implementation-status docs after verification.
      Done: `revision-tooling.md`, `navigation-maintenance.md`, `working-with-versions.md`,
      `systura/INDEX.md`, `systura/relationships.md`, `protocol-prototype-background.md` status text ("acceptance
      pending"). R10 body untouched (proposition: needs explicit revision judgment).
      After acceptance: drop "acceptance pending" wording.
- [x] Successfully review implementation before knowledge extraction; record limits
      and evidence, commit. Leave task open awaiting human acceptance.
      Implementation review 13 at `a6d2509`: no new steps (see implementation.md).

## R1 — Implementation review follow-ups

- [x] `systure-README.md` "Bundled Python tools — not yet conforming" and "Maturity and
      AI use" still claim SHA/event tooling and unimplemented pins/freshness; rewrite for
      the numbered CLI ("acceptance pending"). Also list D22 (`…D22-use-revision-pinned-
      links-for-local-review.md:101`, "Python tools remain SHA-based") beside R10 as a
      proposition whose stale tool-status prose needs an explicit revision judgment.
- [x] `publish._head` records the caller-supplied `head` instead of re-reading HEAD, so
      apply's in-lock recompute and pre-write `recheck` never recapture HEAD (detached
      HEAD movement after `catalog.repository` is unbound). Re-read HEAD in capture; test.
- [x] Consolidate repeated capture/catalog construction: `review.current_context`,
      `maintain.catalogs_for` and the three `authoring.*_proposal` functions each rebuild
      head/index/working catalogs, and the proposals repeat capture → parse → history →
      recapture → `capture-race` compare. Extract one shared helper.
- [x] Fold maintenance's parallel parsers onto the shared catalog (D25):
      `maintain.definitions`/`old_index_records` duplicate `catalog.prepare_reindex`, and
      the canonical path-ownership predicate is repeated in `load_records`,
      `reindex_definitions`, `reindex_rows`, `old_index_records` and `plan`'s destination check.
- [x] Remove the legacy library `maintain.apply(root, before, after)` (snapshot-equality
      recheck) and its `transaction_lock/journal_path/atomic_write/encode/decode` aliases;
      production uses `publish.apply` tokens only. Port `test_systura_maintain` callers.
- [x] Deduplicate small projections: `history.edge_json` ≡ `graph.edge`;
      `review.node = graph.node` alias; `history.POSITIVE` duplicates `catalog.POSITIVE`.
- [x] `History.allocations()` is unused outside tests, while `authoring.allocation`,
      `maintain.proposal` and `review.freshness_entry` (once per edge) call
      `occurrences(ident)`, which scans every commit and filters every edge: `status --all`
      is O(edges × commits × edges). Add a memoized per-ID retained revision set; use it
      or delete `allocations()`.
- [x] `catalog.load_records` re-decodes/splits the whole index for every row
      (`text(snapshot, index).split("\n")` in the loop) and scans all records for duplicate
      paths; quadratic per index and repeated for every retained tree. Hoist both.

## R2 — Second implementation review follow-ups

- [x] `maintain.proposal` still hand-rolls capture → `publish.capture` → one-directional
      `capture-race` compare instead of the shared `authoring.bound_request` (R1 helper);
      generalise the helper (e.g. `navigation=`) and use it, or move it to `publish`.
- [x] `systure-README.md` says "Implementation review is complete" while S7's review step
      is unchecked; make the wording true at the time it is committed.

## R3 — Third implementation review follow-ups

- [x] `systura_relationships.build`'s `compute` still hand-rolls `publish.capture` →
      `publish.request` (no recapture/`capture-race` compare) and parses the working
      catalog twice (`capture()` → `current_catalogs` working, discarded, then
      `parse_catalog(working)`). Route it through `publish.bound_request` like the
      other writers and build HEAD/index catalogs without the extra working parse.
- [x] `maintain.snapshot` is a fourth working-file discovery (own `git ls-files` helper,
      globs, symlink check, plain reads without lstat rechecks) beside
      `catalog.working_snapshot`/`publish.capture`. Derive maintenance inputs from
      `catalog.working_snapshot` plus the navigation `.md` set; delete `maintain.git`.
- [x] Consolidate the repository-state observers: `review.fingerprint` re-implements
      raw HEAD/index/split-index backing/shallow/grafts reads that `publish._head`/
      `_index`/`_history_configuration` already capture, and `history.history_configuration`
      duplicates `publish._history_configuration`'s shallow/graft lookup. One shared observer.
- [x] Deduplicate small helpers: `maintain.set_marker` ≡ `authoring.marker_index` + rewrite;
      the prepared-revision allocation check is repeated verbatim in
      `authoring.check_source` and `authoring.revision_target`.

## R4 — Fourth implementation review follow-ups

- [x] `systura_relationships.py check` result deviates from plan/results.md: it returns
      `relationships` instead of `node_count/edge_count/reviewable_count/incomplete_count`
      plus `index_matches: true` (reuse `graph.validate`). Update tests asserting
      `result["relationships"]` (`test_systura_catalog.py:309,327`) and the usage guide.
- [x] `check` is a state-sensitive read reporting pending but skips the snapshots.md step-5
      recheck (`review.fingerprint`/`recheck`/capture hook); route it through the same
      capture boundary as review reads and add a `capture-race` case.
- [x] Diagnostic arrays are emitted in edge order, not results.md's location/line/code/edge
      order (actual repo `validate`: D11 lines 104,101,102). Sort once (e.g. in
      `cli.envelope`) and test.
- [x] `recover --apply` result lacks results.md's `journal` (Git-path location) field.
- [x] `review.run` captures the working tree three times (fingerprint, `current_catalogs`,
      recheck); pass the first `working_snapshot` to `current_catalogs` instead of re-reading.
- [x] `catalog.working_snapshot` lstat/reads index-row paths (`fields[3]`) before any
      ownership check, so `../…` rows read outside the worktree; capture only paths passing
      `canonical_path` (others still fail in `load_records`).
- [x] Maintenance preview hand-rolls the journal refusal (no `location`) while authoring/build
      previews do not refuse at all; use `publish.refuse_journal` uniformly or not at all.

## R5 — Fifth implementation review follow-ups

- [x] Build preview/apply add an undocumented `relationships` field outside results.md's
      preview/apply schema (`systura_relationships.py:112`; asserted at
      `test_systura_catalog.py:362`). Remove it, or freeze it in results.md and the usage guide.
- [x] Maintenance preview/apply envelopes always emit `diagnostics: []` (`systura_maintain.py`
      `cli.envelope(..., pending)`), while build/authoring emit working-catalog diagnostics
      (actual repo: reindex preview 0 vs build/preview-revision 46 `incomplete-pin`). Emit the
      selected working catalog's diagnostics consistently; test.
- [x] `systura_relationships.py` now imports the `systura_review` entry point (and transitively
      authoring/publish/graph/history) just for `read_capture`/`recheck`. Move the read capture
      boundary (`fingerprint`, `capture_boundary`, `recheck`, `read_capture`) into a shared
      non-CLI module so entry points do not depend on each other.
- [x] Post-write state is rebuilt by three copies of `current_catalogs(working_snapshot)` →
      `pending` (`relationships.capture`, maintain apply, `review.author` apply), beside
      `read_capture`'s same projection. Use one helper returning snapshots/catalogs/pending.

## R6 — Sixth implementation review follow-ups

- [x] Maintenance `change`/`retire`/`restore` previews report post-write pending
      (`maintain.proposal`: `catalogs_for(root, head, after)` → `catalog.pending`), contrary to
      results.md ("pending describes post-write state, not preview's pre-write state"); on a
      clean committed fixture `change A --title New` and `retire A` previews return `['A','B']`
      instead of `[]`. Use the captured pre-write working catalog (reindex keeps its pre-repair
      view, init its complete proposal); add a CLI test asserting preview vs apply pending.
- [x] `maintain.proposal` builds HEAD/index catalogs twice per call (`catalogs_for(root, head[, files])`
      then `catalogs_for(root, head, after)`), ×2 per apply (fresh + recheck), and keeps a third
      first-capture variant (`maintain.capture` + `catalogs_for`) beside `authoring.capture_inputs`
      and relationship build's `publish.capture` → `capture.current_state`. Share one first-capture
      helper (navigation-aware) returning working snapshot + HEAD/index catalogs; parse only the
      proposed working catalog afterwards; delete `catalogs_for`.

## R7 — Seventh implementation review follow-ups

- [x] `maintain.proposal` still re-parses inputs it already has, contrary to the R6 note
      ("proposed bytes parsed once"): `plan` re-runs `parse(files)` on the working catalog
      `first_capture` already validated; `validate_output` parses the proposed bytes and
      `proposal` parses `after` again for diagnostics; `preparation(files)` is rebuilt in
      the reindex branch, `plan` and `block_conflicts` (×2 per apply: fresh + recheck).
      Pass the captured working catalog/preparation in and return the proposed catalog
      from `plan`/`validate_output` so each byte set is parsed once.

## R8 — Eighth implementation review follow-ups

- [x] `systura/systura/navigation-maintenance.md` still carries SHA/event-era guidance that
      contradicts its own boundary section: "Changed source definitions nevertheless acquire
      new versions when committed; run the review checker afterwards and reassess" (non-material
      edits retain the revision; lifecycle allocates one) and "New review events are separate
      authored evidence". Rewrite for numbered revisions/pins (point to `status` for freshness).
- [x] `authoring.pin_proposal`/`revision_proposal` recompute `catalog.pending(head, index, working)`
      inline instead of the R5 shared `capture.pending(catalogs)`; use the helper.

## R9 — Ninth implementation review follow-ups

- [x] Non-proposition docs still state the tools are SHA/event-based: `systura/systura/glossary.md:40-44`
      ("legacy version / assessment": "existing Python tools identify first-parent … not yet
      implemented by these tools") and `systura/systura/attachments.md:65-67` ("Production tools
      still use the earlier SHA-based versions"). Rewrite for the numbered CLI ("acceptance pending").
- [x] `systure-README.md:66-70` names only R10 and D22 as propositions with stale tool-status prose;
      D10 (`:64`), D15 (`:38`), D23 (`:68`) and D24 (`:74`) carry the same "Python tools still
      implement …" text. List them too (explicit revision judgment still required; bodies untouched).

## R10 — Tenth implementation review follow-ups

- [x] `acceptance-matrix.md` R20 "Current from definition…" cites history
      `allocations_cover_side_branches_not_only_head`, which no longer exists (renamed in R1
      `7fa854c` to `test_retained_revisions_cover_side_branches_not_only_head`). Update the
      name and re-check every matrix test name resolves to a `def test_…` in its cited file.

## R11 — Eleventh implementation review follow-ups

- [x] Read commands validate `--known-conflict` files in one read (`review.run` and
      `relationships check`: `conflicts.load(paths)`) but fingerprint a second read
      (`capture.fingerprint` → `catalog.read_optional`), so an edit between the two is never
      detected and stale validated conflicts are applied (snapshots.md step 5: "Conflict inputs
      use the same exact-byte before/after validation"). Fingerprint the loaded entries'
      bytes/sha (as writers bind `known.entries` into the manifest); add a race test that
      mutates the conflict file before capture.
- [x] `systura/systura/working-with-versions.md:11-12` states adoption-time totals as current
      fact ("All indexed definitions have committed revision-1 baselines; 90 reviewed links …
      22 … unassessed"); the repo now has 95 definitions (3 at revision 2), 125 pinned and 46
      unpinned reviewable edges. Scope the sentence to adoption or point to `validate`/
      `status --all` (design: no permanent magic totals).
- [x] Deduplicate small leftovers: `systura_navigation.FENCE` and its fence-closing regex in
      `rewrite` duplicate `catalog.FENCE`/`catalog.fence_state`; reuse them. `History.roots`
      is stored but never read; drop it.

## T1 — Test review follow-ups

- [x] `test_systura_maintain.test_proposal_parses_each_working_byte_set_once` monkeypatches
      `catalog.parse_catalog`/`prepare_reindex` (spies) and asserts parse counts (2/2/1): it
      mocks production behaviour and pins an internal structure, not observable behaviour.
      Delete it (R7's refactor stands on its own; no contract states parse counts).
- [x] `systura_maintain.plan` is production code called only by tests (~20 calls in
      `test_systura_maintain.py`; R7 note: "thin pure wrapper … for unit tests"). Delete it and
      drive those cases through the production path (`parse` + `preparation` + `propose`, or
      the token CLI as in R1's port); keep the no-revision marker cases explicit.
- [x] `test_systura_catalog.ActualRepositoryTests.test_adopted_repository_parses_without_writes`
      asserts no nonmutation despite its name (cited for "read unchanged" in acceptance-matrix
      R19), and `assertGreaterEqual(len(parsed.diagnostics), 22)` fails once authors legitimately
      pin outstanding edges (design: no permanent magic totals). Assert byte/index nonmutation,
      replace count thresholds with structural checks (e.g. every diagnostic is `incomplete-pin`
      on a reviewable edge), and skip on invalid uncommitted edits like the history actual-repo test.

## T2 — Second test review follow-ups

- [x] `capture.capture_boundary` runs any executable named by env `SYSTURA_CAPTURE_HOOK` on
      every read: a test-only production code path. Delete it; cover race detection in-process
      by mutating repository state (the `RACES` scripts) between `capture.read_capture` and
      `capture.recheck` and asserting `capture-race`. Port/delete the hook tests
      (`catalog.test_check_rechecks_capture_boundary`, `graph.CaptureRaceTests`,
      `history.test_retained_capture_races`); update `plan/verification.md` and the matrix (R27).
- [x] `authoring.test_detached_head_movement_before_publication_writes_nothing` substitutes a
      test-written `compute` for production build and asserts the internal call count (3,
      "preview, in-lock recompute, pre-write recheck"). Delete it (HEAD re-read is covered by
      `test_capture_rereads_detached_head`; ref moves by the stale-input tests) or drive the
      production build without the count assertion.
- [x] `catalog.DiagnosticOrderTests` calls `cli.main` with an injected run lambda and pins
      "cli.main sorts". Replace with a subprocess `validate`/`check` on a fixture with unpinned
      edges across several files/lines, asserting results.md location/line/code/edge order.
- [x] Test modules are not uniformly importable: `test_systura_maintain` uses
      `from test_systura_review import GitFixture` (`python3 -m unittest tests.test_systura_maintain`
      fails), and `graph.CaptureRaceTests` is defined after the `__main__` guard. Tests import
      fixtures from other test modules (catalog, pin, history, status, review); move shared
      builders into one non-test helper module, and give maintenance a numbered fixture instead of
      overriding the unnumbered SHA-era `GitFixture.write_records`.
- [x] `maintain.test_title_change_repairs_typed_labels_including_retired_sources` asserts
      "preview must not write" after the pure `plan` test helper, which is not a preview; drop the
      assertion (CLI preview nonmutation is covered elsewhere).

## T3 — Third test review follow-ups

- [x] Vacuous nonmutation assertions remain after the pure `plan` test helper (T2 fixed one):
      `test_systura_maintain` `test_reindex_rejects_unnumbered_new_definition`,
      `test_reference_style_affected_links_fail_without_writing`,
      `test_corrupt_index_cannot_redirect_another_logical_target` and
      `test_angle_bracket_destination_rejected_without_corruption` assert
      `before == snapshot(self.root)` although `plan` cannot write. Drop those assertions
      (token-CLI rejection nonmutation is covered by `assert_rejected`/`assert_reindex_rejected`).
- [x] `test_systura_history.AllocationTests.test_retained_revisions_cover_side_branches_not_only_head`
      drives in-process `history.load` and asserts the memoized `History.revisions` equals
      `occurrences` (an R1 implementation choice), yet acceptance-matrix R20 cites it for "Current
      from definition despite higher allocation elsewhere", which it never checks. Replace with
      subprocess `current R1` (committed revision 1) plus `history R1` (side-branch revision 3
      listed); update the matrix cite.
- [x] `test_systura_authoring.RoundTripTests.test_preview_writes_nothing_and_apply_publishes_through_journal`
      asserts `set(publish.MANIFEST_KEYS) == set(request["capture"])`: production compared with
      itself. Assert the literal key set frozen in plan/publication.md (`head, refs,
      history_configuration, index, files, directories, path_sets, allocations, conflicts`).

## T4 — Fourth test review follow-ups

- [x] plan/authoring.md: "All commands accept and validate" `--known-conflict`; find/node/graph/
      validate "do not resolve identities". No test covers those four commands (malformed file →
      `invalid-conflict`; matching ID/N still succeeds unblocked), and maintenance `recover --apply`
      never calls `conflicts.load` (a malformed file is accepted). Validate in recover (or record
      an explicit exemption in plan/authoring.md) and add subprocess cases for all five.
- [x] Remove redundant tests/fixture leftovers: maintain `test_changed_preconditions_abort_apply`
      (its untracked-file leg is `test_apply_refuses_changed_inputs_arguments_and_token`);
      conflicts `test_unchanged_conflict_file_rechecks_cleanly` (≡ capture
      `test_unchanged_repository_rechecks_cleanly`, which also loads a conflict file); the unused
      `env` parameter of `systura_fixtures.Repo.cli` (deleted capture-hook leftover).
- [x] history `test_shallow_and_grafted_history_are_unavailable` checks only `detail.reason`: the
      shallow leg ignores the exit code, and neither leg asserts `history-unavailable` (the code the
      R20 matrix row relies on). Assert exit 2 + code for both.

## T5 — Fifth test review follow-ups

- [x] `test_systura_maintain` checks nonmutation with its `snapshot` helper, which is production
      `publish.capture(..., navigation=markdown_paths)`: the code under test is its own oracle, and it
      sees only model/index/navigation `.md` bytes (not the Git index or other files). Used in
      `assert_reindex_rejected`, `test_apply_refuses_changed_inputs_arguments_and_token`,
      `test_cli_usage_errors_exit_2_without_writes`, `test_cli_preview_apply_and_idempotent_reindex`,
      `test_reindex_capture_and_idempotence` and `test_reindex_complete_proposal_required`. Use the
      independent `tree_state` (filesystem bytes + `git ls-files -s`) there, as `assert_rejected` does.
- [x] Recovery/later-edit refusal is tested four times over hand-written journals, even though
      `recover` does not care which writer wrote the journal: authoring
      `test_interrupted_build_is_recovered_by_maintenance_recover` and
      `test_later_edit_refuses_recovery_and_keeps_journal` (subprocess), authoring
      `test_interrupted_pin_recovers_and_later_edit_refuses` (the same with a different path), and maintain
      `test_recovery_restores_partial_transaction_but_refuses_later_edits` (in-process `recover`).
      Keep the subprocess pair. Delete the pin copy and the maintain copy, and update the R22/R23 rows
      in acceptance-matrix.md (lines 45, 54).
- [x] Some maintain tests that go through the pure `plan` helper repeat token-CLI cases:
      `test_reindex_manual_move_uses_old_index_to_repair_links` repeats `test_reindex_manual_move_preparation`
      and `test_cli_old_index_repair_rebases_links_and_is_idempotent`;
      `test_change_rejects_malformed_marker_in_input_catalog` repeats `test_cli_malformed_catalog_rejected`;
      `test_index_cannot_silently_drop_deleted_ids` repeats `test_cli_missing_old_path_rejected`. Delete
      these three (none is cited in the matrix).

## T6 — Sixth test review follow-ups

- [x] graph `test_refines_cycle_and_unknown_endpoint_fail` tests only the Refines cycle; no
      graph/validate case has a link to an unindexed/unknown target, yet acceptance-matrix R27
      cites it for "missing endpoint … fail" (R27: "missing endpoints … fail explicitly"). Add a
      subprocess unknown-endpoint leg (`invalid-catalog`, no `nodes`/`edges`), or rename and cite
      real coverage.
- [x] status `test_retired_endpoints_are_lifecycle_not_status` checks retired endpoints only
      with `fresh`; plan/verification.md `status_lifecycle_and_precedence` requires retired
      source/target with fresh/stale/unassessed/pending. Add the missing legs, in particular an
      incoming pin made stale by a committed retire (lifecycle revision allocation), an unpinned
      edge to a retired target (`unassessed`), and a pending retire.
- [x] maintain `test_revision_rejected_for_non_lifecycle_operation` drives `propose(..., revision=2)`
      for `change`, which production (`proposal`) never does: it pins an unreachable internal guard
      of a pure helper's argument, not CLI behaviour. Delete the test (and the unreachable guard).
- [x] Remaining production-capture oracles in `test_systura_maintain` (T5 pattern):
      `test_title_change_repairs_typed_labels_including_retired_sources` asserts
      `after == snapshot(self.root)` after the CLI apply, and
      `test_recovery_cannot_interrupt_live_transaction_owner` asserts `before == snapshot(self.root)`
      after `recover`; `snapshot` is `publish.capture`. Compare against independent filesystem
      bytes (`tree_state`, or the expected bytes of the touched files) instead.

## T7 — Seventh test review follow-ups

- [x] pin `test_source_target_and_prior_pin_identities_block` has no prior pin: CLEAN's
      D1 → D2 edge is unpinned, so the `edge.pin` block in `authoring.check_target` (plan/authoring.md
      "target current/pin identities") is untested, yet acceptance-matrix R22 cites the name for it.
      Add a repin leg (committed `D2@1` pin, D2 advanced to 2, conflict on D2@1 blocks
      `preview-pin … --revision 2`), or rename and fix the matrix cite.
- [x] Conflict legs missing for identities that differ from the edited/current one:
      conflicts `test_status_reports_edge_identifying_error_before_pending` never has a pin that
      differs from the current target (e.g. conflict `A@1` blocks `status --all --state head`
      where B pins A@1 and A is 2, but not the working state pinning A@2); maintain
      `test_cli_change_and_reindex_block_rewritten_definition_conflicts` never blocks on a
      definition rewritten only by label repair (conflict `B@1` must block `change A --title New`).
- [x] Production computes expected values: catalog `test_check_both_states_is_read_only` derives
      counts from `base().parse()` and authoring `test_preview_writes_nothing_and_apply_publishes_through_journal`
      expects `base().parse().tsv()`. Use literals (3/2/1/0; `b"D1\taddresses\tR1\nD1\taffects\tQ1\n"`),
      as graph `test_validate_counts_and_incomplete_pins` does.
- [x] review `ObsoleteCommandTests` accepts `('usage', 'invalid-reference')`; `invalid-reference`
      exists nowhere in scripts or plan. Assert `usage` exactly.
- [x] conflicts `test_build_binds_conflict_paths_and_digests` comment says rewritten conflict bytes
      "re-bind stat identity"; conflict manifest entries carry only path/digest. Fix the comment.

## T8 — Eighth test review follow-ups

- [x] R23 satisfaction: "Retire then restore …: incoming pins remain old and become stale, rather
      than being advanced automatically." No maintenance test has a pinned incoming link
      (`RecordsFixture` links are unpinned), and status `committed_retire_allocation_makes_incoming_pins_stale`
      hand-writes the archived revision instead of running `retire`. Add a token-CLI case: B (active)
      and an archived source pin `A@1`; `retire A` apply rewrites their paths but keeps `[A@1 — A]`
      while A becomes `Revision: 2`; after commit, `status --all` reports both edges `stale`; restore
      likewise leaves the pins unchanged. Cite it in acceptance-matrix R23 ("pins not advanced").
- [x] maintain `test_title_change_repairs_typed_labels_including_retired_sources` derives the
      expected post-apply tree from the production `plan` helper (`propose`), the same code the CLI
      apply runs (T7 pattern). Assert the literal expected bytes of the touched files (A heading, B
      label, requirements index row) against the CLI apply result and drop the `plan` leg.

## T9 — Ninth test review follow-ups

- [x] R20 satisfaction: "exact commit selection returns the selected state's historical path/content,
      including after moves." No test does this: the only `resolve --commit … --content` case
      (`same_number_states_all_returned_with_exact_selection`) has no move, and
      `historical_move_and_archive_keep_lineage` uses `history` across a retire (two revisions).
      Add a subprocess case: R1@1 committed at one path, moved non-materially (same `Revision: 1`)
      to another path in a later commit; `resolve R1@1 --commit <each> --content` returns that
      commit's `metadata.location` and bytes. Cite it in acceptance-matrix R20 (first row).
- [x] R26 satisfaction distinguishes "invalid catalog" for discovery, but only `graph` is tested
      (`invalid_catalog_fails_with_attributed_state`); matrix R26 cites it for find/node. Add
      `find`/`node` legs (head and working `input_state`, no `results`/`node` in the payload).
- [x] R27 required outcome: every node "including isolated, retired and cross-entity records"; the
      graph `model()` uses one entity (`systura_fixtures.Repo.write` hardcodes `systura/ex/`).
      Let `Repo.write` take an `entity` spec key and add a second-entity node plus a cross-entity
      Refines edge to `complete_graph_reconstructs_nodes_edges_and_locations` (entity, location, edge).
- [x] catalog `test_index_rows_outside_canonical_locations_are_never_read` inspects internal
      `catalog.working_snapshot(...).files`/`.inventory` (a `compare=False` implementation field),
      pinning the capture structure. Assert the observable property instead: make the outside path
      unreadable (mode 000 or a FIFO) and require subprocess `check` to fail promptly with
      `invalid-catalog` (not an OS error/hang); drop the in-process snapshot assertions.

## T10 — Tenth test review follow-ups

- [x] R20 satisfaction: "fail when its only state is lost" after squash. history
      `squash_retains_only_reachable_states` only shows the intermediate commit vanishing from the
      `resolve D1@1` groups; D1@1 still resolves through the squashed commit, so nothing fails. Add a
      leg where the deleted branch held the only state (e.g. `resolve D1@1 --commit <intermediate>`
      → exit 2 `history-unavailable` reason `not-retained`, and/or a revision committed only on the
      deleted branch → `revision-unavailable`). Matrix R20 already cites the test.
- [x] maintain `test_reindex_refuses_type_reassignment` drives the `plan` helper, which skips
      `reindex_admission`; it hits `propose`'s `entity/type` ValueError, unreachable in production
      (admission rejects first as `invalid-catalog`; `change` destinations already preserve
      entity/type). No CLI test covers reassignment, though plan/follow-up-verification.md lists it
      under `reindex_prior_ownership_rejected`. Add a leg there (`assert_reindex_rejected('working',
      'entity/type')`), delete the `plan` test, and delete `propose`'s unreachable `entity/type` and
      "indexed definitions disappeared" guards (admission/strict parse cover them).
- [x] R22: "Non-material source edits and pin updates can retain N"; "a pending source is allowed only
      as the exact proposed state explicitly reviewed" (plan/verification.md `explicit_source_review`:
      "pending exact non-material … source supported"). Every non-material pin test uses a clean
      source. Add a pin case: edit D1 prose (marker unchanged), `preview-pin … non-material` succeeds,
      apply keeps the edited prose, `Revision: 1` and adds `[D2@1 — Store]`.

## T11 — Eleventh test review follow-ups

- [x] R24: "Old event files, absent event directory, or malformed historical event JSON do not
      affect new freshness results" (acceptance-design "Report honesty": no event dependence). No
      test runs `status` with event files present: review `ObsoleteCommandTests` runs only rejected
      commands, and status `adverse_prose_is_not_interpreted_and_no_mutation` merely asserts the
      fixture never created `systura/assessments` (asserts the fixture, not behaviour). Add a status
      leg: commit malformed `systura/assessments/old.json`; `status --all` (head and working) equals
      the result without it and the JSON bytes are unchanged. Drop the vacuous absence assertion;
      cite the test in acceptance-matrix R21 ("No mutation/assessment access") and R24 ("Event files").
- [x] catalog `InitPreparationTests` drives internal `catalog.prepare_init` for cases the init
      subprocess suite already covers (T5 pattern): `bounded_preparation_yields_complete_valid_proposal`
      ≡ init `preview_writes_nothing_and_apply_initializes_revision_one` + `preindexed_draft_row_is_accepted`;
      `preparation_rejects_extra_draft_and_existing_marker` ≡ init `second_unindexed_draft_is_rejected`
      + `existing_or_malformed_marker_is_not_repaired`. Delete those two (neither is cited in the matrix);
      keep `ordinary_reads_reject_unnumbered_draft`.
- [x] maintain `test_invalid_destinations_titles_and_collisions_are_rejected` goes through the `plan`
      helper and repeats CLI legs of `test_cli_change_rejects_collisions_and_invalid_destinations`
      (`../escape.md`, decisions destination); its unique legs (other-entity and archived destinations,
      empty/tab/`[unsafe]` titles, destination file owned by another ID) have no CLI coverage. Move the
      unique legs into the CLI test (`assert_rejected(..., 'invalid-maintenance')`) and delete the plan test.
- [x] maintain `test_recovery_rejects_absolute_and_git_metadata_paths` calls in-process `recover` and
      matches only a `ValueError` message. Drive `recover --apply` by subprocess instead: exit 2
      `unsafe-recovery` with the offending `location`, journal retained, and `notes.md`/`.git/config`
      bytes unchanged (the journal's `before: null` would otherwise delete them).
- [x] R24 "Help … identify repository, selected state, scope, and read/preview/write effects" has no
      evidence row in acceptance-matrix.md (the "Envelope" row cites JSON results only). Record a
      bounded manual check of `--help` for `systura_review.py`, `systura_relationships.py` and
      `systura_maintain.py` (exit 0; `--root`, `--state`, preview/apply effects listed), noting any
      element help does not state.

## T12 — Twelfth test review follow-ups

- [x] R22 "Two writers cannot allocate/publish together": `writer-busy`/`recovery-required` apply
      refusal is tested only for build (`WriterTests.test_contention_and_remaining_journal_refuse_without_writing`)
      and pin (`AuthoringWriterTests`). Allocating writers are untested: `apply-revision`, `init-marker` and
      maintenance `retire`/`change` apply under a held `publish.writer_lock`, and with a remaining journal, must
      exit 2 with that code and leave bytes/index unchanged. Add the legs (one parametrised test is enough) and
      cite them in acceptance-matrix R22 row 1.
- [x] R23 row 1: "Rename/move targets with pinned/unpinned active and archived incoming links: preserve pins
      … derive correct paths/titles". Pinned-label repair is shown only through in-process `rewrite`
      (`pinned_labels_keep_number_while_title_and_path_are_repaired`, `archived_source_pins_survive_target_rename`);
      the CLI title-change test uses unpinned labels and T8's retire/restore case does not change titles. Add a
      token-CLI `change A --title New --path systura/example/requirements/A-renamed.md --non-material` where an
      active and an archived source pin `A@1`: assert `[A@1 — New](…A-renamed.md)` in both, A keeps `Revision: 1`,
      and after commit `status --all` still reports both edges `fresh`. Cite it in the matrix.
- [x] authoring `test_preview_writes_nothing_and_apply_publishes_through_journal` asserts
      `publish.token(request) == result["token"]` (production compared with itself; T3 pattern). plan/publication.md
      freezes TOK = lowercase SHA-256 of `json.dumps(request, sort_keys=True, separators=(",", ":"),
      ensure_ascii=False, allow_nan=False)` UTF-8 and request keys exactly `{version, repository, operation,
      capture, proposal}`. Compute the expected token independently with `hashlib`/`json` and assert the literal
      top-level key set (`version == 1`).
- [x] R24 help criterion is recorded as unmet in acceptance-matrix R24 ("Not stated: maintain's selected state
      … review reads are not labelled 'no writes'"). Make `systura_maintain.py --help` state that operations read
      and write the working tree (no `--state`), and `systura_review.py --help` mark current/resolve/history/
      status/find/node/graph/validate as read-only (no writes) and state the `--state` default; re-run the manual
      `--help` check and update the matrix row (no remaining "Not stated").

## T13 — Thirteenth test review follow-ups

- [x] R22: "reject nonexistent or duplicate selected edges and non-reviewable kinds". Pin tests cover
      nonexistent (`missing_edge_and_unknown_ids`) and non-reviewable (`affects` usage) but not a duplicate
      selected edge, though acceptance-matrix R22 row 2 cites the pin suite for it. Add a pin leg: D1 with two
      `Depends on` D2 lines → `preview-pin` (CLEAN) exit 2 `invalid-catalog`, D1 bytes unchanged.
- [x] init `existing_or_malformed_marker_is_not_repaired` only writes a well-formed `Revision: 2`;
      plan/verification.md `init_marker_bounded_preparation` and plan/authoring.md ("malformed/duplicate
      markers are not repaired") require malformed and duplicate legs. Add `Revision: 01` and a duplicated
      marker (each exit 2 `invalid-catalog`, draft bytes unchanged).
- [x] Remaining `plan`-helper maintain tests repeat or lack token-CLI coverage (T5/T11 pattern):
      `corrupt_index_cannot_redirect_another_logical_target` ≡ `reindex_prior_ownership_rejected`'s
      `U-record.md → B-record.md` case (uncited) — delete; `reindex_rejects_unnumbered_new_definition` matches
      an internal `ValueError` with no CLI equivalent — move to `assert_reindex_rejected('working',
      'missing revision marker')`; `reindex_repairs_authoritative_title_and_new_definitions` repeats
      `reindex_manual_title_preparation` — delete it and extend `reindex_numbered_unindexed_addition` to apply
      the valid addition (N index row, `Revision: 1` kept) before its rejection leg.
- [x] authoring `CanonicalTests` unit-tests internal `publish.canonical`/`strict_load`; the canonical form is
      now checked independently by the round-trip token, and strict parsing by
      `malformed_saved_response_is_usage` (duplicate key, `1.0`). Delete it and add a `NaN` leg to
      `malformed_saved_response_is_usage`.

## T14 — Fourteenth test review follow-ups

- [x] R22 "apply refuses changed … files"; plan/verification.md `preview_manifest_stale_inputs` lists
      "target" bytes, and `explicit_source_review` "dirty target fails". Pin tests change only the source
      after preview (`source_edit_after_preview_is_stale`) and check target dirtiness only before preview
      (`staged_target_change_is_pending`, `bump`). Add a pin leg: `preview-pin` CLEAN, then edit D2 working
      prose (marker unchanged), `apply-pin` → exit 2 with the refusal code (currently `invalid-pin`
      `target-pending`) and D1 bytes unchanged (no `D2@1`). Cite it in acceptance-matrix R22 row 1.

## T15 — Fifteenth test review follow-ups

- [x] maintain `test_retirement_rebases_incoming_outgoing_and_external_navigation` drives `retire`/`restore`
      through the `plan` helper, which calls `propose` without the lifecycle `revision` production always
      passes (`proposal` → `lifecycle_revision`), and asserts restore returns A byte-identical — unreachable
      (production gives `Revision: 2` then `3`; T6 pattern). Its unique legs (archived A's outgoing link
      rebased to `../U-record.md`, external `notes.md` fragment link rebased, literal `A@abcdef` kept) have
      no CLI coverage. Rewrite as token-CLI `retire A` → commit → `restore A`, asserting those bytes and
      A's revision markers; delete the `plan` version.
- [x] maintain `test_ignored_canonical_definitions_are_not_silently_omitted` gets its inputs from the test
      `snapshot` (`publish.capture`), not the production maintenance capture (`capture.first_capture`), so
      it does not show that `reindex` finds gitignored canonical definitions. Drive it through token-CLI
      `reindex --non-material` (preview lists the N index row; apply writes it) and drop the `plan` leg.

## T16 — Sixteenth test review follow-ups

- [x] Last `plan`-helper maintain tests (T5/T11/T13/T15 pattern) take inputs from the test `snapshot`
      (`publish.capture`), not production maintenance capture, and have no token-CLI equivalent:
      `move_rebases_self_links_and_preserves_ordinary_label` (cited in acceptance-matrix R23 row 1) and
      `angle_bracket_destination_rejected`. `reference_style_affected_links_fail` (R23 row 4) tests `retire`,
      but CLI only covers the reindex leg (`reindex_complete_proposal_required`). Rewrite all three as token CLI:
      `change A --path …A-renamed.md --non-material` apply asserts `[Self](A-renamed.md#subject)` and the unchanged
      `[Custom label](…A-renamed.md)` in `notes.md`; `retire A` with `[U](<U-record.md>)` / a reference-style
      `notes.md` definition → `assert_rejected` (exit 2, message `unsupported`/`outside supported`). Update the matrix cites.
- [x] `recovery_cannot_interrupt_live_transaction_owner` builds its journal from `snapshot` + `plan`
      (production capture/propose used to make a fixture) and finishes with in-process `recover`. Hand-write
      the journal (literal before/after bytes, as the authoring recovery tests do) and run the final recovery
      through subprocess `recover --apply`. Then delete the `plan`/`snapshot` helpers and the now-unused
      `parse`/`preparation`/`propose`/`recover`/`capture`/`catalog` imports.

## T17 — Seventeenth test review follow-ups

- [x] R22 "apply refuses changed … refs relevant to allocation" + "Respect allocations on other retained refs":
      ref movement after preview is tested only for build (authoring `source_only_staged_only_and_ref_only_changes_invalidate`,
      a tag). No allocating writer is: revision `allocates_above_other_retained_branch` allocates on another
      branch *before* preview. Add a revision leg: `preview-revision R1 --material …` (would write `Revision: 2`), then
      create a commit with R1 `Revision: 2` on another ref without touching the worktree (`commit-tree` + `update-ref`);
      `apply-revision` → exit 2 (`stale-preview` `inputs`), R1 still `Revision: 1`, no journal; a fresh preview then
      allocates 3. Optionally the same for maintenance `retire` (lifecycle allocation). Cite in acceptance-matrix R22 row 3.
- [x] maintain `test_new_destination_appearing_after_plan_is_not_overwritten` asserts only exit 2. It actually fails
      as `invalid-catalog` "unindexed definitions: …A-new.md" (the new file is an unindexed canonical definition),
      not through a publication overwrite guard. Assert that code and `location`, and rename it to say so (e.g.
      `destination_created_after_preview_is_rejected_as_unindexed_definition`).

## T19 — Nineteenth test review follow-ups

- [x] Nonmutation oracles differ by module, and some are weak. history `test_reads_do_not_mutate_repository`
      dirties R1 and then compares `git status --porcelain` plus raw `.git/index`. A read that rewrote R1 would
      still show ` M`, so the check would not catch it. catalog `GitCliTests.tree_state`, status
      `adverse_prose_is_not_interpreted_and_no_mutation` and review `ObsoleteCommandTests` also use porcelain.
      maintain and authoring each define their own `tree_state` (bytes plus `ls-files -s`), and graph defines
      `fingerprint`. Put one independent `tree_state(root)` (exact bytes outside `.git`, symlinks as link text,
      plus `git ls-files -s`) in `systura_fixtures` and use it everywhere.
- [x] `test_systura_maintain.MaintenanceTests` is one class with 47 tests and helpers mixed in among them
      (`run_cli`/`preview`/`tree_state`/`assert_rejected` sit mid-class; the "Remaining maintenance guards …"
      comment is stale). The 8 pure `systura_navigation.rewrite` tests inherit `RecordsFixture` (git init plus
      commit per test) but never touch the repo. Move them to a plain `TestCase` (e.g.
      `tests/test_systura_navigation.py`). Split the rest by concern (change/lifecycle, reindex, recovery,
      conflicts) over one base that holds the helpers. Three tests hand-roll the same `systura_review.py`
      subprocess (`statuses()` twice, inline once, plus `validate()`); replace them with one helper.
- [x] maintain `test_reindex_capture_and_idempotence` uses `subTest(mutate=<lambda>)`, so a failure reports
      only `<function <lambda>>`. The mutations also pile up across iterations. Name the cases (`index-row`,
      `working-edit`, `staged`, `ref-moves`) and reset the tree between them.
- [x] graph `test_selected_state_never_mixes_pending_content` builds `staged_only`, which equals `changed`
      (`model()` already has Q1 with the same spec), and rewrites the same bytes. The name suggests a
      staged-versus-working difference that does not exist. Drop it; the real difference is the Q1 `put`.
- [x] catalog `InitPreparationTests` now holds only `ordinary_reads_reject_unnumbered_draft`, and it asserts
      only the exception type. Move it into `GrammarTests` (or rename the class) and assert `invalid-catalog`
      plus the specific reason for each leg: unindexed → `unindexed definitions`, indexed →
      `missing revision marker`.

## R14 — Fourteenth implementation review follow-ups

- [x] Validate the complete saved request before authoring dispatch. `systura_publish.load_preview`
      checks only outer key sets; `systura_review.author` passes saved `arguments` directly to the
      proposal function. Reproduction: save a valid pin preview, replace its operation arguments
      with `{}`, recompute the documented token, then run `apply-pin`. It exits 1 with
      `KeyError: 'source'` and no JSON, instead of the R24 / plan/publication.md malformed-input
      refusal. Validate operation-specific keys, value types, required affirmations/classifications,
      and nested request fields; reject missing/unknown/invalid fields with a structured exit-2
      error before dispatch. Add subprocess cases for malformed pin/revision/init requests with
      valid recomputed tokens, asserting no file/index changes or journal creation.
- [x] Align maintenance lifecycle result scopes with plan/results.md. `systura_maintain.OPERATION_SCOPE`
      maps both `retire` and `restore` to `lifecycle`; a real-Git `retire R1` preview returns that
      value, but the frozen schema requires the base operation (`retire` or `restore`) for both
      preview and apply. Correct the mapping and add literal scope assertions for both operations
      through token-CLI preview/apply.

## R15 — Fifteenth implementation review follow-ups

- [x] Bind writer proposals to the complete first capture, not only its working bytes.
      `systura_capture.first_capture` discards the initial manifest;
      `systura_publish.bound_request` compares only `recaptured.files` and puts the
      later index/refs/configuration into the request. Catalog validation, pending
      results and retained-allocation checks can therefore describe earlier inputs.
      Real-Git reproduction: capture a clean R1@1 with `first_capture`; stage an R1
      prose edit, then restore its working bytes; call `bound_request` with the first
      working files. It succeeds with the new staged blob in its manifest, while
      `capture.pending(first_catalogs)` is `[]` and fresh pending is `['R1']`.
      Preserve and compare the original repository observations, file metadata and
      inventories, and bind loaded conflict bytes and history roots to those checks.
      Reject observed changes with `capture-race` before returning a preview rather
      than replacing the captured inputs. Keep intended output-path/absence capture
      explicit. Add real-Git boundary regressions for staged-only changes, retained-ref
      changes, conflict-file edits and same-byte file replacement during proposal
      construction; require refusal without writes. Existing tests cover working-byte
      changes during construction and changes after preview, not this gap. Basis:
      R22/D28 and plan/snapshots.md steps 3–6. Review baseline: `e5a7de7`;
      `python3 -m unittest discover -s tests -p 'test_systura_*.py'`: 220 passed,
      93.225 seconds, exit 0; the new boundary reproduction still succeeds incorrectly.

## R16 — Sixteenth implementation review follow-ups

- [x] Fail closed when a captured retained ref cannot be resolved because its object
      is missing or corrupt. `systura_history.captured_roots` silently ignores every
      failed `rev-parse <oid>^{commit}`; this treats unavailable commit/tag objects
      like valid non-commit refs. Real-Git reproduction at `175a1ac`: commit R1@1
      on main, commit R1@2 on side, return to main, then remove the loose side-tip
      commit object while leaving its ref. `history R1` fails `history-unavailable`,
      but `preview-revision R1 --material --reason continuing-requirement` succeeds
      with retained allocations `[1]`; saving that response and running
      `apply-revision` succeeds and writes `Revision: 2`. Distinguish valid
      blob/tree refs from unavailable objects and report `history-unavailable`
      rather than omit uncertain allocations. Add real-Git subprocess coverage
      for missing retained commit/tag objects through writer preview/apply,
      requiring exit 2, no definition/index writes and no remaining journal;
      retain support for valid non-commit refs. Basis: R20/R22, D26/D28 and
      plan/publication.md (missing objects fail). Existing missing-object coverage
      deletes a historical blob and tests only read-side history.

## R17 — Seventeenth implementation review follow-ups

- [x] Reject unavailable retained Systura trees instead of treating them as absent
      models. `systura_history.systura_trees` maps every batch-check result other
      than `<oid> tree` to `None`. At `0ddc2db`, a real-Git fixture with R1@1 on
      main and R1@2 on an independent retained orphan branch reproduces this:
      return to main and delete the loose object for `<side>:systura`.
      `history R1` succeeds but omits revision 2; `preview-revision R1 --material
      --reason continuing-requirement` reports retained allocations `[1]`, and
      its saved `apply-revision` succeeds with `Revision: 2`. Distinguish a
      genuinely absent `systura` entry from a missing/corrupt tree object; fail
      with `history-unavailable` when the catalog cannot be read. Add real-Git
      read/preview/apply regressions for missing/corrupt retained trees, including
      an independent adoption root, with no file/index changes or journal on
      refusal. Preserve valid pre-model history. Basis: R20/R22, D26 and
      plan/history.md. R16 covers missing commit/tag roots, not this subtree case.
- [x] Bind read capture to raw retained ref object IDs, not only peeled commit
      roots. `systura_capture.fingerprint` uses `history.retained_roots`, which
      drops tag object identity and non-commit refs; read-side `history.load`
      also enumerates refs again rather than using captured IDs. Real-Git
      boundary reproduction at `0ddc2db`: create annotated tag `kept`, call
      `read_capture`, replace `kept` with a new annotated tag message at the same
      commit, then call `recheck`. The tag OID changes but recheck succeeds.
      Capture and compare all non-replace `{name, oid}` refs, and enumerate
      history from those captured objects using the shared writer-side pattern.
      Add boundary regressions for same-commit tag replacement and valid
      non-commit ref changes; require `capture-race` without writes. Basis:
      plan/history.md retention and plan/snapshots.md steps 1/5/6. Existing
      read-race tests cover branch creation, not these ref changes.

## R18 — Eighteenth implementation review follow-ups

- [x] Handle unavailable current Git blobs with structured errors. At `269d057`,
      commit a valid R1@1 fixture, remove the loose object for
      `HEAD:systura/ex/requirements/R1-record.md`, then run `history R1`.
      `catalog.read_blobs` indexes field 3 of Git's `<oid> missing` response and
      raises `IndexError`; the CLI exits 1 with a traceback and no JSON.
      The HEAD/index adapters lack the retained adapter's error conversion.
      Validate batch headers, object types and payload boundaries in the shared
      blob reader; return an attributed exit-2 error for unavailable HEAD or
      staged blobs. Add real-Git subprocess cases for missing current and
      staged-only blobs through reads and writer preview/apply, with no file/index
      changes or journal on refusal. Basis: R24/D25/D27 and plan/snapshots.md.
      Existing missing-object tests cover older retained blobs and ref/tree
      objects, not the current-catalog path that fails before history lookup.
- [x] Reject non-regular working model paths rather than omit them.
      `catalog.working_snapshot.capture` records FIFO/directory modes in its
      inventory but does not put them in `files` or reject them; `listing` also
      treats non-directory scan ancestors as absent. At `269d057`, add a FIFO
      at `systura/ex/requirements/R2-record.md` beside committed R1@1:
      `validate` exits 0 with one node and empty pending. Reject invalid types
      at canonical definition/index paths and required scan directories before
      parsing, without opening FIFOs. Add bounded subprocess tests for FIFO and
      directory definition paths and non-directory scan ancestors, for HEAD and
      working reads, requiring attributed `invalid-catalog`, exit 2, no partial
      graph and no mutation. Basis: R19/R27 and plan/snapshots.md scope/step 3.
      T9's outside-path FIFO test checks path ownership, not invalid in-scope types.

## R19 — Nineteenth implementation review follow-ups

- [x] Reject unsafe filesystem types and symlinked ancestors during recovery before
      reading or restoring any journaled path. `systura_publish.safe_path` checks
      only the final symlink and resolved containment; `recover` then uses
      `exists()`/`read_bytes()` without checking file type. At `224dbfa`, a valid
      before/after journal for `docs/notes.md` with a FIFO at that path makes
      `recover --apply` exceed a 3-second subprocess timeout. With `docs` instead
      symlinked to an in-repository `other` directory, and `other/notes.md` holding
      the journal's after bytes, recovery exits 0, overwrites `other/notes.md`
      with the before bytes and deletes the journal. Validate each existing
      ancestor as a real directory and each existing leaf as a regular file;
      preserve legitimate absent-path rollback. Reject unsafe paths with an
      attributed `unsafe-recovery` error before any rollback writes, retaining
      the journal. Add bounded real-Git subprocess regressions for FIFO/directory
      leaves and symlinked ancestors (including links within the repository),
      checking unchanged files/types/index and journal retention. Basis: R22/R23,
      D28 and plan/publication.md guarded recovery. R18 covers model capture,
      which recovery deliberately bypasses. Baseline verification:
      `python3 -m unittest discover -s tests -p 'test_systura_*.py'` — 228 passed,
      104.943 seconds, exit 0; neither reproduced case is covered by that suite.

## R20 — Twentieth implementation review follow-ups

- [x] Reject symlinked model indexes in HEAD, staged and retained snapshots instead
      of treating them as absent. `catalog.read_blobs` puts mode-120000 paths in
      `Snapshot.symlinks`, but `load_records` checks only definition paths there;
      `history.classify` can also classify a symlink-only model as absent before
      validation. At `4cd8bda`, commit R1@1, add a symlink
      `systura/qualities-index.tsv -> requirements-index.tsv` to the Git index,
      then replace only its working path with an empty regular file. `validate`,
      `history R1` and `preview-revision R1 --material --reason continuing-requirement`
      all exit 0 with empty pending despite the invalid staged index. The same
      commands succeed when the symlink is committed (working path repaired),
      or exists only in an older retained commit after a committed repair.
      Reject relevant symlink indexes before missing-model/adoption classification,
      with `invalid-catalog`, the offending path and input state (plus commit for
      retained failures). Cover active/archive type indexes and relationship TSV
      through real-Git read and writer preview/apply cases; require no partial
      result, file/index changes or journal on refusal. Keep legitimate absent
      optional indexes supported. Basis: R19/D25 and plan/snapshots.md unsafe-mode
      rejection; plan/history.md malformed catalogs must not become prehistory.
      Existing working-path and symlinked-definition tests do not cover this case.
      Baseline: full Systura suite passed 230 tests in 105.803 s, exit 0;
      real-Git reproductions left files/index unchanged.

      R20 verification: all seven index paths, HEAD/index/retained states and
      independent symlink-only roots reject reads and revision preview/apply.
      Full Systura suite: 232 tests passed; no file/index changes or journal.

## R21 — Twenty-first implementation review follow-ups

- [x] Reject unsafe model directory entries in Git snapshots, not only unsafe
      definition and index leaves. `catalog.read_blobs` filters entries through
      `relevant`, which excludes scan-directory paths such as
      `systura/ex/qualities`; `reject_model_symlinks` likewise ignores them.
      At `fdafc10`, commit R1@1, stage a symlink
      `systura/ex/qualities -> requirements`, then replace only its working path
      with an empty real directory. `validate`, `history R1`, and
      `preview-revision R1 --material --reason continuing-requirement` all
      succeed with empty pending. Saving the preview and running `apply-revision`
      succeeds and writes revision 2. The same result occurs with the symlink
      committed in HEAD (working path repaired), or only in retained history
      after a committed repair. Preserve and validate relevant Git directory
      entries before filtering blobs or classifying adoption; reject symlinks
      and other invalid types at model scan ancestors with attributed errors.
      Add real-Git staged/HEAD/retained regressions, including independent
      adoption roots, through reads and writer preview/apply; require exit 2,
      no partial result, unchanged files/index and no journal. Basis: R19/D25
      and plan/snapshots.md unsafe ancestor/type rejection. R18 covers working
      paths; R20 covers Git index-file symlinks, not directory entries.
      Baseline: 232 tests passed in 128.033 s, exit 0. All three reproductions
      left files/index unchanged during reads/preview but allowed apply.

      R21 verification: 233 Systura tests passed. Real-Git directory-mode cases
      cover index, HEAD, repaired retained history and independent adoption roots;
      read/preview/apply refusals preserve files/index and leave no journal.

## R22 — Twenty-second implementation review follow-ups

- [x] Remove the Python call-stack limit from Refines cycle validation.
      `scripts/systura_catalog.py:check_refines_acyclic` uses recursive DFS and
      a list for active-path membership. At `1adb010`, a real Git catalog with
      1,101 numbered requirements (`R0000` through `R1100`) and 1,100 Refines
      links (`R0000 -> R0001 -> ... -> R1100`) makes both `validate` and `graph`
      exit 1 with `RecursionError` and no JSON, although the catalog is acyclic.
      Files and Git index remain unchanged. Use an explicit traversal stack
      and constant-time active membership, preserving attributed cycle errors.
      Do not merely catch the exception or increase the recursion limit: valid
      deep catalogs must remain readable. Add real-Git subprocess regressions
      above the default recursion limit: the acyclic chain must validate and
      export every node/edge; a closing Refines edge must return attributed
      `invalid-catalog`, exit 2, with no partial graph. Check nonmutation in both
      cases. Basis: R19 refinement validation, R24 JSON/exit contract, R27 complete
      export, D25 shared validation and D32. Existing refinement tests cover
      short cycles and multiple parents, not traversal depth.
      Baseline verification: `python3 -m unittest discover -s tests -p
      'test_systura_*.py'` — 233 tests passed in 156.989 s. The deep-chain
      reproduction is not covered by that passing suite.

      R22 verification: explicit DFS stack and constant-time active-path lookup;
      real-Git 1,101-node chain exports all nodes/edges, and its closing edge
      returns an attributed cycle error without partial output. Both preserve
      files/index. Full Systura suite: 234 passed (159.540 s).

## R23 — Twenty-third implementation review follow-ups

- [x] Attribute Refines cycle errors to an edge in the reported cycle.
      `scripts/systura_catalog.py:366` selects `parents[node][0]`, which need
      not be the edge followed into the cycle when a requirement has multiple
      parents. At `d169067`, commit three numbered requirements with authored
      edges in this order: `R1 -> R0`, `R1 -> R2`, `R2 -> R1`. Both `validate`
      and `graph` return exit 2 and message `Refines cycle: R1 -> R2 -> R1`,
      but their error detail and diagnostic identify `R1 -> R0`, line 9 of
      `systura/ex/requirements/R1-record.md`. That edge is acyclic; editing it
      cannot remove the reported cycle. Use the detected closing edge or retain
      traversal-edge provenance so source, target, location and line identify
      an actual cycle edge. Add a real-Git CLI regression with an acyclic first
      parent followed by a cyclic parent; check consistent message/diagnostic
      attribution, no partial graph, and unchanged files/index. Preserve the
      iterative deep-chain validation. Basis: R19/R24, D25 edge source locations
      and plan/results.md attributed diagnostics. Existing R22 tests give each
      node one parent and do not cover this case. Reproduction preserved files
      and index. Baseline: `python3 -m unittest discover -s tests -p
      'test_systura_*.py'` — 234 passed in 158.434 s, exit 0.

## R24 — Twenty-fourth implementation review follow-ups

- [x] Use consistent, byte-preserving line boundaries for catalog parsing and
      authoring. `catalog.load_records`/`load_edges` use `splitlines()`, but
      `authoring.pin_proposal` and `set_marker` split only on `"\n"`. At `de55267`,
      a committed D1 definition with CR-only line endings and an Addresses R1
      edge passes `validate`, but `preview-pin D1 addresses R1 --revision 1
      --affirm-reconciled --source-classification non-material` and
      `preview-revision D1 --non-material` both exit 1 with `IndexError` and no
      JSON. A committed CRLF R1 definition also produces a nonempty
      `preview-revision R1 --non-material`: `set_marker` changes only the marker
      terminator from CRLF to LF. Its saved apply writes that change and reports
      R1 pending despite no requested marker change. Share line-boundary handling
      with the parser and preserve existing terminators and unrelated bytes;
      do not merely catch the indexing error. Check init and lifecycle callers
      of the same marker-editing logic. Add real-Git subprocess coverage for
      accepted CR-only and CRLF definitions: pin/revision preview and apply,
      byte-identical no-ops, exact intended edits, and preview nonmutation.
      Any explicitly unsupported separator must fail with attributed JSON exit 2
      during shared validation, not pass validation and crash during editing.
      Basis: R19/R22/R24, D25 exact-byte grammar, plan/authoring.md no-op rules
      and plan/results.md structured errors. Existing authoring fixtures use LF.
      Baseline suite: `python3 -m unittest discover -s tests -p
      'test_systura_*.py'` — 235 passed in 157.202 s, exit 0. The CR-only
      reproductions left files/index unchanged; the CRLF apply changed bytes.

      R24 verification: 237 Systura tests passed (199.801 s). Real-Git CLI
      tests cover every accepted definition separator, mixed endings, pin and
      revision edits/no-ops, init, lifecycle, and preview nonmutation.

## R25 — Twenty-fifth implementation review follow-ups

- [x] Reject affected unsupported Markdown containers before rewriting their
      embedded inline-link text. `scripts/systura_navigation.py:prose` applies
      `INLINE.sub` inside HTML attributes and nested image/link labels, then
      removes those matches from the remainder used to detect unsupported syntax.
      At `4d0d09a`, commit a numbered A and tracked `notes.md` containing
      `<a title="[A](systura/ex/requirements/A-record.md)">example</a>`.
      Run `change A --path systura/ex/requirements/A-renamed.md --non-material`
      through `systura_maintain.py`, then apply its saved preview/token. Both exit
      0; apply changes the HTML title attribute to contain `A-renamed.md`.
      This is attribute text, not a supported Markdown navigation link. Preview
      leaves files/index unchanged, but accepts a proposal outside the documented
      boundary. The same matcher rewrites the inner text in
      `![alt [A](A.md)](image.png)` and nested link labels. Detect affected
      unsupported containers before consuming inner matches; reject rather than
      partially rewriting or silently skipping affected paths. Keep supported
      plain links and literal fenced/inline-code examples unchanged in behavior.
      Add real-Git CLI regressions for HTML attributes and nested image/link
      labels in incoming documents, plus moved-definition cases. Require
      `invalid-maintenance`, exit 2, unchanged files/index and no journal;
      cover preview and apply revalidation. Basis: R23 and
      `systura-protocol/navigation-maintenance.md` Markdown boundary; existing
      reference-style and angle-destination tests do not cover embedded matches.
      Baseline verification: `python3 -m unittest discover -s tests -p
      'test_systura_*.py'` — 237 passed in 198.859 s. The separate HTML
      reproduction succeeds incorrectly despite this passing suite.

## R26 — Twenty-sixth implementation review follow-ups

- [x] Enforce reindex new-ID and retained-ID admission even when a working
      index row already exists. `scripts/systura_maintain.py:reindex_admission`
      runs these checks only when both `committed` and `row` are absent. At
      `df05ba5`, commit A, then add working N with `Revision: 5` and its correct
      type-index row. `reindex --non-material` preview and saved-token apply
      both exit 0, preserve N at 5, and publish the relationship TSV. In a
      second real-Git fixture, commit A and N, commit removal of N and its row,
      then recreate N with different prose and a matching working row. Preview
      and apply again exit 0 instead of rejecting retained-ID reuse. Both
      previews leave files/index unchanged. The presence of derived metadata
      must not bypass the identity checks for IDs absent from HEAD. Apply the
      admission rules independently of row presence; preserve valid new IDs at
      1 and existing prepared revisions. Add real-Git CLI regressions for both
      indexed cases, including preview and apply revalidation, attributed
      `invalid-catalog` exit 2, unchanged files/index and no journal. Basis:
      plan/reindex.md admission step 3 and plan/follow-up-verification.md.
      Existing `test_reindex_numbered_unindexed_addition` and
      `test_reindex_rejects_retained_id_reuse` cover only missing-row cases.
      Baseline verification: `python3 -m unittest discover -s tests -p
      'test_systura_*.py'` — 240 passed in 204.779 s. The passing suite does
      not cover either indexed reproduction.

## R27 — Twenty-seventh implementation review follow-ups

- [x] Handle decimal conversion limits consistently at the revision input
      boundary. At `69f53de` on Python 3.14.6, a working definition with
      `Revision: ` followed by 4,301 nines makes `systura_review.py validate
      --state working` exit 1 with an uncaught `ValueError` and no JSON.
      A working relationship pin with the same digits makes `graph --state
      working` fail the same way. In an otherwise valid repository, `resolve
      A@<4,301 nines>` also exits 1 without JSON. The unchecked conversions are
      in `catalog.revision_marker`, `catalog.resolve_target`, and
      `history.parse_reference`; inspect the CLI numeric parser and output
      conversion boundary as part of the same fix. Return attributed structured
      errors for unsupported numeric input, or support it consistently through
      serialization; do not silently change revision values. Any numeric bound
      must be explicit and consistent across markers, pins and selectors.
      Add real-Git subprocess regressions for these three cases and check
      structured exit 2, no partial result, unchanged files/index and no journal
      when rejecting them. Basis: R19/R24, D25/D27 and plan/results.md's JSON
      error contract. Existing marker/pin grammar tests do not cover the Python
      decimal conversion limit. All three reproductions preserved files/index.
      Baseline: `python3 -m unittest discover -s tests -p
      'test_systura_*.py'` — 243 passed in 205.043 s, exit 0.

      R27 verification: 245 Systura tests passed (208.050 s). Real-Git
      subprocesses reject 101- and 4,301-digit markers, pins, selectors and CLI
      options with exit 2, no partial result, unchanged files/index and no
      journal. Maximum supported values round-trip through graph/resolve JSON
      at Python's 640-digit conversion limit; allocation overflow is rejected.

## R28 — Twenty-eighth implementation review follow-ups

- [x] Reject affected unsupported navigation with equivalent relative path
      spellings. `scripts/systura_navigation.py:prose` checks the unsupported
      remainder only for the literal `posixpath.relpath` spelling of each old
      path. At `4d9d6a2`, commit numbered A and tracked `notes.md` containing
      `![A](systura/ex/requirements/./A-record.md)`. Run
      `systura_maintain.py change A --path
      systura/ex/requirements/A-renamed.md --non-material`, then apply its saved
      preview/token. Both exit 0. Apply removes the old definition, but leaves
      the image link unchanged and broken. Preview preserves files/index.
      Separate real-Git previews also incorrectly accept
      `[a]: systura/ex/requirements/../requirements/A-record.md` and
      `<a href="systura/ex/requirements/./A-record.md">A</a>`.
      Detect affected unsupported destinations by their resolved local path,
      not only a canonical substring; reject rather than silently skip them.
      Keep the bounded Markdown scope and preserve external links/code examples.
      Add real-Git subprocess tests for image, reference-style and HTML links
      with dot segments, including preview and apply revalidation, with
      `invalid-maintenance` exit 2, unchanged files/index and no journal.
      Check the shared change/lifecycle/reindex path-repair boundary.
      Basis: R23 and `systura-protocol/navigation-maintenance.md` require
      rejection of affected unsupported syntax. R25's container fix prevents
      rewriting embedded links but does not detect these equivalent paths.
      Baseline verification: `python3 -m unittest discover -s tests -p
      'test_systura_*.py'` — 245 passed in 208.992 s. The passing suite does
      not cover the equivalent-path reproductions above.

## R29 — Twenty-ninth implementation review follow-ups

- [x] Reject unsupported encoded/query destinations without falling back to
      literal affected-path matching. In `scripts/systura_navigation.py:prose`,
      `relative_target` rejects `%` and `?`, but the exception handler suppresses
      rejection unless the canonical relative path occurs literally in the token.
      At `94731fd`, two separate real-Git fixtures with committed A and tracked
      `notes.md` reproduce this with
      `![A](systura/ex/requirements/%41-record.md)` and
      `![A](systura/ex/requirements/./A-record.md?view=1)`.
      Run `systura_maintain.py change A --path
      systura/ex/requirements/A-renamed.md --non-material`, then apply its saved
      preview/token. Each preview and apply exits 0; apply removes the old
      definition but leaves the image destination unchanged. Both previews
      preserve files/index. Reject these unsupported local destinations rather
      than silently skipping them or expanding automatic rewriting to them.
      Preserve external URLs and literal code examples. Add real-Git subprocess
      regressions for encoded and query-bearing image/reference/HTML destinations,
      including preview and apply revalidation; require attributed
      `invalid-maintenance`, exit 2, unchanged files/index and no journal.
      Check the shared change/lifecycle/reindex boundary. Basis: R23 and the
      Markdown boundary in `systura-protocol/navigation-maintenance.md`.
      R28 covers resolvable dot segments, but not this exception-handler branch;
      existing encoded/query tests cover supported inline-link matching only.
      Baseline verification: `python3 -m unittest discover -s tests -p
      'test_systura_*.py'` — 247 passed in 211.578 s. The separate real-Git
      reproductions above still succeed incorrectly.
## R30 — Thirtieth implementation review follow-ups

- [x] Restrict unsupported-destination validation to navigation syntax, not every
      prose token. `scripts/systura_navigation.py:prose` passes every token from
      `DESTINATION_TOKEN.findall(remainder)` to `relative_target`, which rejects
      `?`, `%` and backslashes even in ordinary text. At `c6ed00b`, three separate
      real-Git fixtures with committed A and tracked `notes.md` containing
      `Is this ready?`, `Coverage is 100%.`, or `Use \* for a literal asterisk.`
      each make `change A --title New --non-material` exit 2 with
      `invalid-maintenance` (unsupported destination `ready?`, `100%.`, or `\*`).
      None contains a navigation destination; all leave files/index unchanged.
      Identify bounded navigation contexts before validating destination tokens.
      Preserve ordinary prose and Markdown escapes without weakening R28/R29
      rejection of affected dot-segment paths and unsupported local encoded/query
      destinations. Add real-Git preview/apply success cases with these prose forms
      in unrelated documents and definition bodies, asserting exact preservation
      of unrelated bytes and intended title/path repairs. Check change, lifecycle
      and prepared reindex through the shared transformer. Basis: R23 supported
      navigation repair and `systura-protocol/navigation-maintenance.md` Markdown
      boundary; the boundary rejects unsupported destinations, not punctuation in
      prose. Existing R29 tests cover destination refusal and external/code
      preservation, but not ordinary prose. Baseline verification:
      `python3 -m unittest discover -s tests -p 'test_systura_*.py'` — 249 passed
      in 228.463 s, exit 0; all three reproductions fail despite that passing suite.

      R30 verification: 251 Systura tests passed (233.619 s). Real-Git
      preview/apply cases preserve prose and Markdown escapes byte-for-byte
      through title change, move, retire, restore and prepared reindex. R28/R29
      rejection cases still pass. Preview and Git index remain unchanged;
      successful apply leaves no journal.

## R31 — Thirty-first implementation review follow-ups

- [x] Reject affected reference-style destinations inside Markdown block quotes
      and lists. `scripts/systura_navigation.py:REFERENCE_DESTINATION` and
      `REFERENCE` require the opening `[` to follow at most three spaces at the
      start of a line. They miss container prefixes. At `1c90764`, two separate
      real-Git fixtures with committed A and tracked `notes.md` reproduce this:
      `> [a]: systura/example/requirements/A-record.md` followed by `>` and
      `> [A][a]`; and `- [a]: systura/example/requirements/A-record.md` followed
      by a blank line and `  [A][a]`. Run `systura_maintain.py change A --path
      systura/example/requirements/A-renamed.md --non-material`, then apply
      the saved preview/token. Both previews preserve files/index. Both applies
      exit 0, remove the old definition, and leave the reference destination
      unchanged and broken. Detect these unsupported navigation contexts and
      reject affected destinations rather than silently skipping them; do not
      expand automatic rewriting to reference-style links. Add real-Git CLI
      regressions for block-quote and list reference definitions, including
      preview and apply revalidation, with attributed `invalid-maintenance`,
      exit 2, unchanged files/index and no journal. Cover incoming documents
      and outgoing references in moved definitions across the shared
      change/lifecycle/reindex boundary. Preserve code examples and ordinary
      prose. Basis: R23 and `systura-protocol/navigation-maintenance.md` require
      affected unsupported syntax to fail. R28–R30 cover top-level reference
      definitions, but not these container-prefixed forms.
      Baseline verification: `python3 -m unittest discover -s tests -p
      'test_systura_*.py'` — 251 passed in 233.328 s. Both separate
      reproductions still accept the unsupported affected references.

## R32 — Thirty-second implementation review follow-ups

- [x] Preserve escaped Markdown link openers during navigation repair.
      `scripts/systura_navigation.py:INLINE` matches `[A](path)` even when its
      opening bracket is escaped; `prose` then rewrites ordinary literal text.
      At `4b79c5d`, a real-Git fixture with committed A and tracked `notes.md`
      containing `Literal \[A](systura/ex/requirements/A-record.md)` reproduces
      this. Run `systura_maintain.py change A --path
      systura/ex/requirements/A-renamed.md --non-material`, then apply the saved
      preview/token. Preview exits 0 and preserves files/index. Apply exits 0
      and changes the literal text to
      `Literal \[A](systura/ex/requirements/A-renamed.md)`.
      Recognize escaped delimiters before consuming supported links or checking
      unsupported navigation contexts; preserve literal text rather than treating
      it as navigation. Account for odd/even preceding backslash runs so genuine
      links after an escaped backslash still receive repair. Add real-Git
      preview/apply regressions with escaped examples and genuine links together,
      asserting exact literal-byte preservation and intended link repairs across
      change, lifecycle and prepared reindex. Basis: R23 preserves examples;
      the protocol Markdown boundary and R30 preserve Markdown escapes and limit
      destination checks to navigation syntax. R30's punctuation cases do not
      cover an escaped opening link delimiter. Baseline verification:
      `python3 -m unittest discover -s tests -p 'test_systura_*.py'` — 253 passed
      in 256.406 s; the separate reproduction still changes literal text.

      R32 verification: 255 Systura tests passed (257.896 s, exit 0).
      Real-Git preview/apply tests preserve literal bytes and repair genuine
      incoming/outgoing links across change, retire, restore and prepared reindex.
      Odd/even backslash runs, unsupported literal examples, unchanged preview
      files/index and journal cleanup are covered.

## R33 — Thirty-third implementation review follow-ups

- [x] Recognize escaped backticks before classifying inline-code spans in
      `scripts/systura_navigation.py:code_pieces`. It pairs all backtick runs,
      including escaped openers, before `navigation_text` checks escapes. Thus
      genuine links between literal backticks are hidden from repair. A real-Git
      fixture with committed A and tracked `notes.md` containing
      `\`[A](systura/example/requirements/A-record.md)\`` reproduces the gap.
      Preview `change A --path systura/example/requirements/A-renamed.md
      --non-material`, then apply its saved response/token. Preview preserves
      files/index; apply exits 0, deletes the old definition, creates the new
      definition, and leaves notes.md unchanged with a broken link. An escaped
      backtick outside code does not open a code span. Respect odd/even backslash
      runs when finding openers, while retaining Markdown's literal backslash
      behavior inside actual code spans. Add pure and real-Git preview/apply
      regressions for genuine links beside escaped backticks and preserved actual
      code examples. Check incoming/outgoing repair through change, lifecycle and
      prepared reindex. Basis: R23 and the protocol Markdown boundary require
      supported navigation repair and preservation of actual code examples.
      R32 covers escaped link/HTML delimiters, not code-span classification;
      existing unmatched/multibacktick tests do not cover escaped openers.
      Baseline: `python3 -m unittest discover -s tests -p 'test_systura_*.py'`
      — 255 passed in 259.395 s; the separate reproduction still leaves the link
      broken after successful apply.

      R33 verification: 257 Systura tests passed (261.077 s). Pure and real-Git
      cases cover escaped openers, literal backslashes inside code, incoming/
      outgoing repairs, preview nonmutation, unchanged Git index and no journal.

## Bounded acceptance review and handoff

- [x] Record the acceptance baseline, blocker criteria and stopping rule; correct stale status.
      User direction: stop the unrestricted review cycle; run the remaining three reviews.
- [x] Run one documentation review against current commands, contracts and evidence.
- [x] Run one test-shaper review for test clarity, signal, robustness and economy.
- [x] Run one code-shaper review for simplicity, consistency and robustness.
- [x] Consolidate blockers, non-blocking findings and known limits for human acceptance.
      [Results](acceptance-review-results.md): B1 documentation blocker resolved;
      other findings are non-blocking. Recorded full suite: 257 passed.
- [x] Correct B1 model-index status after explicit user authorization.
      Both indexes distinguish implemented tooling from pending human acceptance
      and historical observations from current status. No runtime changes.
- [ ] Obtain human acceptance before closure and removal of acceptance-pending wording.

## Authorized code-shaper cleanup

- [x] Use consistent named proposal results and explicit publisher inputs.
- [x] Separate navigation transformation from residual validation without closure mutation.
- [x] Run focused regressions and the full suite; record results and remaining limits.
      Focused: 55 passed. Full suite: 257 passed in 275.586 s, exit 0.
      Existing tests unchanged; no general re-review or test-shaper fixes.
