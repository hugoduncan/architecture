# Implementation notes

## 2026-11-12 — Read-only scope established

The user requested a completely read-only design with no approval capabilities.
Created this replacement task and closed task 004 as superseded, not completed,
following the Munera scope-change rule. Existing implementation remains in place;
no task contents were merged. Consult the
[historical implementation record](../../closed/004-event-storming-viewer-redesign/implementation.md)
for prior decisions and tests (34 model tests and two Chrome browser suites were
reported passing there; not rerun in this design revision).

Import/export of unchanged boards and ephemeral navigation are read-only operations.
All approval features and G1–G4 are removed, not deferred. Source review metadata
remains qualified source text; unknown fields remain uninterpreted. Cross-reload
view persistence is excluded, preserving the current no-persistence boundary.
G5 and intended-use/accessibility evidence still gate acceptance.

Updated the Ramora redesign, state boundaries, inspection/validation documents,
current requirements, vocabulary, and scope references. Retired the approval
proposal and marked the mixed historical KAOS analysis superseded rather than
presenting it as a current contract. No runtime code changed or acceptance claimed.

Documentation checks: 27 scoped documents, 124 relative links resolved; all current
Ramora viewer documents are below 1,000 words. Historical task 004 implementation
notes/checklist were preserved rather than reorganized. Staged and unstaged
`git diff --check` passed. No runtime tests were run for this documentation change.

## 2026-11-12 — design-review: architecture turn

- No architectural review feedback; frozen scope unchanged.
- `ramora/META.md` and `doc/architecture.md` are absent. Used `AGENTS.md`,
  `ramora/system-design/INDEX.md` and its architecture overviews, plus
  `ramora/event-storming-viewer.md` and the linked read-only design, ownership,
  inspection, requirements, and validation documents. The viewer overview describes
  the task 001 baseline, not current implementation evidence.

## 2026-11-12 — design-review: ambiguity turn

- Ambiguity review added 1 new design step; frozen scope unchanged.

## 2026-11-12 — design-review: inconsistency turn

- No new inconsistency review feedback; frozen scope unchanged.

## 2026-11-12 — Design follow-up handoff

- For the recovery clarification, preserve snapshot coherence: CO1/CO2 in
  `ramora/event-storming-viewer/requirements/frames-and-concerns.md` tie displayed
  details/counts to one accepted snapshot and export to the accepted snapshot at
  command handling. Update `ramora/event-storming-viewer/design/state-boundaries.md`
  and keep its fallback behavior aligned with “Recovery without loss of context”
  in `ramora/event-storming-viewer/design/inspection.md`. The review selected no
  fallback policy and inspected no runtime code; existing behavior is not a
  decided design contract.

## 2026-11-12 — Recovery follow-up handoff

- Code inspection: `viewer.js` sets `accepted` only after `show` returns;
  `commit` restores through `show(accepted)` (resetting view state), or clears
  `model`/`index`/`accepted` and disables export. Export serializes `model`, not
  `accepted`; verify these remain aligned after recovery.
- `tests/browser-inspection.cjs` injects `boardSummary` failure for replacement
  restoration and for initial loading without a prior board. It does not check
  export after restoration or failure of both replacement and prior-board
  restoration. These remain verification cases, not newly passing evidence.
- Documentation-only clarification; no runtime tests run. No `SCOPE_QUESTION:`
  items were present.

## 2026-11-12 — design-review: architecture re-review

- No new architectural review feedback after recovery clarification `3543ee9`;
  frozen scope unchanged. Prior architecture context remains applicable.

## 2026-11-12 — design-review: ambiguity re-review

- No new ambiguity review feedback after recovery clarification `3543ee9`;
  the prior recovery finding is resolved. Frozen scope unchanged.

## 2026-11-12 — design-review: inconsistency re-review

- No new inconsistency review feedback after recovery clarification `3543ee9`;
  task and linked recovery contracts agree with CO1/CO2. Frozen scope unchanged.

## 2026-11-12 — Re-review handoff

- `ramora/event-storming-viewer/requirements/frames-and-concerns.md` C4 still
  calls for agreement on recovery scope. This is an older candidate concern, not
  a competing recovery policy: use `ramora/event-storming-viewer/design/state-boundaries.md`
  for the settled contract. C4's verification concern remains relevant; agreement
  on behavior does not discharge its evidence obligation.

## 2026-11-12 — plan-review: ambiguity turn

- Ambiguity review added 1 new design step: clarify custom-field display versus
  preservation/noninterpretation in Slice 1. Source inspection only; no runtime
  tests run. Plan and execution checklist unchanged.

## 2026-11-12 — plan-review: inconsistency turn

- No new inconsistency review feedback; plan/steps unchanged since the ambiguity
  turn (`3244680`). The custom-field ambiguity remains covered by its existing
  design step.

## 2026-11-12 — Plan-review handoff

- Custom-field follow-up entry points: `skills/event-storming/viewer/viewer.js`
  (`show`, `renderDetails`) and `model.js` (`boardSummary`) project known fields;
  `tests/model.test.cjs` already checks custom-field round trips at every board
  level, but does not establish UI display or approval-like-field behavior.
  Preserve that distinction when selecting verification evidence. If display is
  required, retain the data-only rendering boundary (`make` uses `textContent`);
  do not turn arbitrary field names or values into controls or executable markup.

## 2026-11-12 — Plan follow-up handoff

- Resolved the plan-review custom-field ambiguity in plan.md and steps.md;
  design.md and the review-owned design-steps.md are unchanged. Completion is
  tracked in steps.md, not as completion of the pending AC4 runtime checks.
- For the separate known-field browser check, the qualification is static markup
  in `skills/event-storming/viewer/index.html`: “Source review (from file, not a
  viewer approval)”; `viewer.js` supplies the source text to `#review`. Check both
  label and value, not just the `boardSummary` projection.
- Documentation-only change; runtime tests were not run. Approval-like fixture
  verification remains implementation work, not evidence established here.

## 2026-11-12 — plan-review: ambiguity re-review

- No new actionable ambiguity review feedback after custom-field clarification
  `118f2ac`; the prior finding is resolved in plan.md/steps.md. Source inspection
  only; no runtime tests run. Plan, steps, and design-steps unchanged.

## 2026-11-12 — plan-review: inconsistency re-review

- No new actionable inconsistency review feedback; plan/steps unchanged since
  ambiguity re-review `642b74e` and consistent with the task design. Reused the
  shared review context; no runtime tests run. Plan, steps, and design-steps unchanged.

## 2026-11-12 — Plan re-review handoff

- For AC3 assessment, `skills/event-storming/viewer/tests/browser-inspection.cjs`
  checks Back/Forward selection, not restoration of the prior viewport required
  by `ramora/event-storming-viewer/design/inspection.md`. Do not equate that
  historical smoke coverage with full history verification. This is an assessment
  concern under existing Slice 4, not a new design inconsistency or follow-up.

## 2026-11-12 — Slice 1: assessment and boundary audit

- Audit (AC4): no approval UI, actions, records, status computation,
  withdrawal/replacement, or review-package code in viewer.js/model.js/index.html.
  Only approval-adjacent text: static `session.review` qualification label. Nothing removed.
- Immutability already holds: `admit` = parse → structuredClone → validate →
  deepFreeze; view state is separate frozen objects. New tests: approval-like
  custom-field round trip + non-projection by `boardSummary`; mutation of
  accepted values throws (model.test.cjs, 36/36 pass).
- New `tests/browser-boundary.cjs` (README updated): approval-like fields not
  shown, no approval-named controls, `#review` label+value unchanged. Run with
  `PLAYWRIGHT_MODULE=/private/tmp/pw/node_modules/playwright` (Chrome channel);
  smoke/inspection/boundary all pass, no network/script errors.
- AC map for later slices (existing evidence, still to verify per slice):
  AC1 start/loading/error + stale-generation guard (`loadGeneration`) + render
  fault recovery exist (`commit`), browser-inspection covers both fault rows but
  not export identity after restore nor pending-read export → Slices 2/5.
  AC2 shared `M.projection` drives board/list/inspector/count → Slice 3.
  AC3 history restores selection only, not viewport (known gap) → Slice 4.
  AC5 export uses `model` at click time; no explicit reload-nonpersistence or
  "not verified saving" notice in export message yet (likely gap) → Slice 5.
  AC6 fixtures (unsafe/malformed) + smoke network check exist → Slice 2.
  AC7 needs G5 human agreement → Slice 7.

## 2026-11-12 — Slice 2: load lifecycle and recovery

- New `tests/browser-lifecycle.cjs` (README updated) covers AC1/AC5(partial)/AC6:
  start/error/empty states, five malformed fixtures + non-JSON keep the accepted
  board, loading (`aria-busy`, "Reading…"), stale read ignored after a later
  load and after choosing the example, both render-fault outcomes incl. export
  bytes == accepted board after restore, and export during a pending read.
  Schema/types/enums/limits/self-link already covered by model.test.cjs
  "rejects missing…" (no new model tests needed).
- Test hook: `addInitScript` patches `File.prototype.text` so `slow-*` files
  resolve only on `window.releaseRead[name]()` — reusable for Slice 5.
- Fix (viewer.js): recoverable render faults from file loads were reported as
  "Could not load board: …"; `commit` now tags faults `render = true` and
  `openFile` routes them through `renderFault` (same wording as example path).
- Pending-read export already evidenced here; Slice 5 still owns the
  not-verified-saving / non-persistence notice (gap).
- Runs: model+fixtures 36/36; browser smoke/inspection/boundary/lifecycle pass
  (Chrome via PLAYWRIGHT_MODULE=/private/tmp/pw/node_modules/playwright).
  No runtime dependencies added.

## 2026-11-12 — Slice 3: synchronized inspection

- New `tests/browser-synchronized.cjs` (README updated): for 3 queries × all
  types × all statuses on the sample board, board non-dimmed set == results
  list set == oracle == `#count`; selection (E2) persists on board/inspector,
  list selection and outside-filter notice track membership; export after
  filtering deep-equals export before (AC2, AC4). Long-text full title/fields/
  link label/condition in inspector; repeated: every link reachable from both
  ends, inspector entries == incident explicit links (no inference); dense:
  filtered-out endpoint navigable via inspector, export unchanged.
- Only code change: results-list buttons get `data-result-id` (not
  `data-note-id` — existing tests select board notes by `[data-note-id]` and
  would hit strict-mode duplicates). No behavior gaps found.
- Test oracle mirrors `M.matches` semantics (id/title/description/owner/
  evidence/status/type label, case-insensitive substring); update if search changes.
- Runs: model 36/36; all five browser suites pass (synchronized ≈30s).

## 2026-11-12 — Slice 4: orientation and access

- New `tests/browser-orientation.cjs` (README updated), AC3: orientation cues
  (title, counts, earlier→later/not-causality caption, legend); back/forward
  keep filters+zoom; reset-filters keeps selection/zoom/scroll/history;
  reset-viewport keeps selection/filters/history; fit keeps selection/filters;
  reveal changes only scroll; reset-all clears all. Keyboard: Tab viewport→note,
  Enter/Space select, arrows move, skip-link→Details→Tab to relationship→Enter
  focuses endpoint note, Back/Forward via Enter. 390px: no page overflow, key
  controls visible, results list lists every note, inspector lists all incident
  links, no clipped inspector content.
- No gaps found; no viewer code changes. Note type values are model keys
  (`event`, not `domain-event`).
- Runs: model + fixtures pass; orientation suite passes (Chrome).

## 2026-11-12 — Slice 5: export and state lifecycle

- New `tests/browser-export.cjs` (README updated), AC5: custom fields at every
  level (incl. approval-like) exported deep-equal to input under search +
  selection; dense board exported complete with zero matches; export during a
  pending read = accepted board, after release = new board; after rejected
  candidate = previous board; reload → start state, export disabled, filters
  cleared, no local/session storage.
- Fix (gap from Slice 2): export message now "Download requested; saving is not
  verified … Board and view state are not kept after reload."; footnote adds
  "Board and view state are lost on reload" and "download not verified".
  Tests match on those phrases.
- Filtered notes use class `dimmed` (not `dim`).
- Runs: model 36/36; all seven browser suites pass (Chrome).

## 2026-11-12 — Slice 6: regression and environment evidence

- Model + fixtures: `node --test tests/*.test.cjs` 36/36 pass (Node v26.12.0).
- New `tests/browser-launch.cjs`: every browser suite now launches through
  `launch()`. `BROWSER` ∈ {chrome (default), chromium, firefox, webkit}. It logs
  `browser: <name> <version>` to stderr. README updated.
- Chrome 157.0.8103.51 (Playwright 1.65.0, file://): smoke, inspection,
  boundary, lifecycle, synchronized, orientation, export all pass with no
  network or script errors.
- Unsupported in this environment: Playwright 1.65 needs chromium_headless_shell-1254,
  firefox-1572, and webkit-2388. The cache has only older builds (firefox-1422,
  webkit-1883), so launch fails with "Executable doesn't exist". No engine
  was downloaded autonomously because that requires network. Safari.app is
  installed but Playwright cannot drive it. Follow-up step added.

## 2026-11-12 — Slice 6 completion: cross-engine runs

- Installed Playwright 1.65 engines (`npx playwright install firefox webkit
  chromium`; network was available). Run with
  `PLAYWRIGHT_MODULE=<npx cache>/node_modules/playwright BROWSER=<engine>`.
  Without `PLAYWRIGHT_MODULE` the require fails (no local node_modules).
- All 7 suites pass on Firefox 159.0, WebKit 27.2 (Playwright build, not
  Safari), and Chromium 158.0.8127.18, plus Chrome 157 earlier. No
  engine-specific failures and no viewer changes.
- Still not covered: real Safari, and assistive technologies (screen readers).
  These are inputs for the G5 environment criteria.
- Slice 7 is gated on the user: G5 criteria, representative-user and
  accessibility trials, and human acceptance.

## 2026-11-12 — User acceptance and closure

The user confirmed: “so it has an implementation, but just want's to know if it
is good enough? It is good enough for me.” This resolves the recorded Slice 7
blocker by accepting the implementation for current use. G5/AC7 are explicitly
renegotiated: no additional studies are prerequisites for this task's closure.
This does not establish broader usability, accessibility, or performance claims.

Acceptance trace (existing recorded runs, not rerun for this documentation change):

| Criterion | Evidence |
| --- | --- |
| AC1 | Slice 2 lifecycle/admission/stale-read/recovery checks |
| AC2 | Slice 3 shared projections, full details, relationship and filter checks |
| AC3 | Slice 4 orientation, selection history, independent resets, keyboard and narrow-screen checks; no representative-user or screen-reader study |
| AC4 | Slice 1 boundary audit, immutable/unknown-field round trips, qualified source review; Slice 3 filter invariance |
| AC5 | Slices 2/5 recovery and pending-read export, complete custom-field export, honest notices and reload checks |
| AC6 | Slice 6: 36 model tests; seven file:// browser suites on Chrome 157.0.8103.51, Chromium 158.0.8127.18, Firefox 159.0, Playwright WebKit 27.2 |
| AC7 | Scoped user acceptance, recorded environments/outcomes, synchronized documentation, explicit evidence limits |

Unperformed: representative-user/comprehension trials, assistive-technology trials,
actual Safari verification, quantitative dense-workload performance measurements,
and agreed general support/target criteria. U1–U6 candidate targets are not claimed
as achieved, including U2's prior-viewport restoration target beyond recorded
selection-history checks. No runtime change or new runtime-test result is claimed.

Updated task acceptance/steps, viewer README, architecture overview, redesign and
validation status, and working state. Reviewed data-format and state-boundaries:
existing format, immutability, export, and recovery contracts remain unchanged.
Closed as accepted for current use, not abandoned. Tasks 001–003 are unchanged.

## 2026-11-12 — implementation-review

- Added 3 follow-up steps (task closed; address here or in a new task).

## 2026-11-12 — implementation-review follow-up

- addressed 3 review steps: shared browser harness (`openViewer`) with one
  network rule, deterministic stale-read/scroll settles instead of fixed waits,
  export from `accepted.board`.
- 36 model tests pass; all 7 browser suites pass on Chrome 157.0.8103.51,
  Chromium 158.0.8127.18, Firefox 159.0, WebKit 27.2 (file://).

## 2026-11-13 — implementation-review (2)

- Added 1 follow-up step. Re-ran 36 model tests and the smoke, inspection,
  boundary, lifecycle, and export browser suites on Chrome 157: all pass.

## 2026-11-13 — implementation-review follow-up (2)

- addressed 1 review step: `openFile` always clears the triggering file input
  (superseded reads included); `aria-busy` reset remains generation-guarded.
  New lifecycle assertion fails without the fix.
- 36 model tests pass; all 7 browser suites pass on Chrome (file://).

## 2026-11-13 — implementation-review (3)

- Added 1 follow-up step. 36 model tests pass, and the lifecycle browser suite passes on Chrome 157.

## 2026-11-13 — implementation-review follow-up (3)

- addressed 1 review step: unrecoverable render fault restores the startup tab
  title and clears summary fields (`clearSummary`). New lifecycle assertions
  fail without the fix.
- 36 model+fixture tests pass; all 7 browser suites pass on Chrome 157 (file://).

## 2026-11-13 — implementation-review (4)

- Added 1 follow-up step. 36 model tests pass; Chrome probe of the unrecoverable render-fault state.

## 2026-11-13 — implementation-review follow-up (4)

- addressed 1 review step: unrecoverable render fault goes through one
  `clearBoard()` reset path; `#count`, filter/zoom controls, and history buttons
  now reset too. New lifecycle assertions fail without the fix.
- 36 model+fixture tests pass; all 7 browser suites pass on Chrome 157 (file://).

## 2026-11-13 — implementation-review (5)

- No new actionable findings. 36 model tests pass; lifecycle, export, boundary, and smoke browser suites pass on Chrome 157.

## 2026-11-13 — test review

- Added 1 follow-up step. Model tests (36) and the lifecycle and synchronized suites pass on Chrome 157.
- Non-compliance left as is: the render-fault and slow-read tests stub behaviour
  (`EventStormingModel.boardSummary`, `File.prototype.text`) instead of
  injecting state. An admitted board has no state that makes rendering fail,
  and adding a production seam would be a test-only code path.

## 2026-11-13 — implementation-review (6)

- Added 1 follow-up step; the test-review step is still open. 36 model tests pass, and the lifecycle and inspection browser suites pass on Chrome 157.

## 2026-11-13 — test review + implementation-review (6) follow-up

- addressed 2 review steps: lifecycle suite covers both render-fault rows for
  example replacement (inspection duplicate removed); test-only model API
  (`connections`, `selectionOutsideFilters`, `projection().dimmed`) removed.
- 36 model+fixture tests pass; all 7 browser suites pass on Chrome 157 (file://).

## 2026-11-13 — implementation-review (7)

- Added 2 follow-up steps. 36 model tests pass; lifecycle, inspection, export, and synchronized browser suites pass on Chrome 157.

## 2026-11-13 — implementation-review (7) follow-up

- addressed 2 review steps: single render/view-apply path per load
  (`renderBoard` DOM-only, `reset()` applies view); lane/column lookup via board
  index, unused `index` param removed from `orderedNotes`/`results`.
- 36 model+fixture tests pass; all 7 browser suites pass on Chrome (file://).

## 2026-11-13 — implementation-review (8)

- Added 1 follow-up step. 36 model tests pass; lifecycle, orientation, and inspection browser suites pass on Chrome 157.

## 2026-11-13 — implementation-review (8) follow-up

- addressed 1 review step: dropped unused `board` param from
  `M.relationships` (viewer + test callers) and unused test `index` bindings.
- 36 model+fixture tests pass; all 7 browser suites pass on Chrome (file://).

## 2026-11-13 — implementation-review (9)

- Added 1 follow-up step. 36 model tests pass; lifecycle and synchronized browser suites pass on Chrome 157.

## 2026-11-13 — implementation-review (9) follow-up

- addressed 1 review step: `deepFreeze`, `indexBoard`, `visibleNotes`,
  `filterChips` removed from model `api`; tests rewritten against `projection`.
- 36 model+fixture tests pass; all 7 browser suites pass on Chrome 157 (file://).

## 2026-11-13 — implementation-review (10)

- Added 1 follow-up step. 36 model tests pass; orientation, synchronized, and inspection browser suites pass on Chrome 157.

## 2026-11-13 — implementation-review (10) follow-up

- addressed 1 review step: reading order computed once at admission
  (`index.order`), and `projection().results` filters it by `visible`. Keyboard
  handlers now use the shared projection. `results`/`orderedNotes` removed from
  the model `api`. Tests rewritten against `projection`. The tautological
  order cross-check is now a set-equality check; the reading-order test checks
  the column/lane/file order directly.
- 36 model+fixture tests pass; all 7 browser suites pass on Chrome (file://).

## 2026-11-13 — implementation-review (11)

- Added 1 follow-up step. 36 model tests pass.

## 2026-11-13 — implementation-review (11) follow-up

- addressed 1 review step: board layout (`index.cells`, `index.position`)
  computed once at admission and shared by `renderBoard` and `stepNote`;
  `stepNote(index, ids, current, key)` no-selection fallback is
  `ids[0]`/`ids.at(-1)` (ids are in reading order). Model test now passes
  reading-order ids from `projection`.
- 36 model+fixture tests pass; all 7 browser suites pass on Chrome (file://).

## 2026-11-13 — implementation-review (12)

- Added 1 follow-up step. 36 model tests pass; orientation browser suite passes on Chrome 157.

## 2026-11-13 — implementation-review (12) follow-up

- addressed 1 review step: `index.order` derived from `index.cells`
  (columns × lanes × stack); `orderedNotes` removed.
- 36 model+fixture tests pass; all 7 browser suites pass on Chrome (file://).

## 2026-11-13 — implementation-review (13)

- Added 1 follow-up step. 36 model tests pass; all 7 browser suites pass on Chrome (file://).

## 2026-11-13 — implementation-review (13) follow-up

- addressed 1 review step: named `slotPitch` shared by board layout and
  link routing in `viewer.js` (no remaining `158` literals).
- 36 model+fixture tests pass; all 7 browser suites pass on Chrome (file://).

## 2026-11-13 — implementation-review (14)

- Added 1 follow-up step. 36 model tests pass.

## 2026-11-13 — implementation-review (14) follow-up

- addressed 1 review step: `stepNote` Up/Down scan `ids` (reading order)
  for the previous/next same-column id; vertical sort/reduce removed.
  Old-vs-new probe over valid fixtures: 4,984 cases, no differences.
- 36 model+fixture tests pass; all 7 browser suites pass on Chrome (file://).

## 2026-11-13 — implementation-review (15)

- No new follow-up steps.

## 2026-11-13 — test review (2)

- Added 4 follow-up steps. Model tests (36) and the lifecycle, boundary, and export suites pass on Chrome 157.

## 2026-11-13 — test review (2) follow-up

- addressed 4 review steps: results buttons show `id · title` (no
  `data-result-id`); synchronized suite asserts surface agreement with anchors
  instead of a search oracle; lifecycle compares against captured startup
  identity; inspection duplicates dropped (unique fit/reveal/End assertions
  moved to orientation).
- 36 model+fixture tests pass; all 7 browser suites pass on Chrome 157 (file://).

## 2026-11-13 — test review (3)

- Added 2 follow-up steps. Model tests (36) and the lifecycle, export, and synchronized suites pass on Chrome 157.

## 2026-11-13 — test review (3) follow-up

- addressed 2 review steps: removed the synchronized suite's case-table
  self-check; dropped lifecycle's duplicate pending-read/rejected-candidate
  export asserts (browser-export.cjs is authoritative).
- 36 model+fixture tests pass; lifecycle, synchronized, export suites pass on Chrome 157 (file://).

## 2026-11-13 — test review (4)

- Added 2 follow-up steps. Model tests (36) and the boundary and lifecycle suites pass on Chrome 157.

## 2026-11-13 — test review (4) follow-up

- addressed 2 review steps: README lifecycle paragraph no longer lists
  pending-read export; boundary and lifecycle asserts match qualifying phrase /
  restored board title instead of full copy strings.
- 36 model+fixture tests pass; boundary and lifecycle suites pass on Chrome 157 (file://).

## 2026-11-13 — test review (5)

- Added 4 follow-up steps. 36 model tests pass, and the lifecycle suite passes on Chrome 157.

## 2026-11-13 — test review (5) follow-up

- addressed 4 review steps: lifecycle exports compared as parsed values;
  projection filter-rule copy and vacuous export model test removed;
  `validate`/`matches`/`minZoom`/`maxZoom` dropped from model `api`, tests
  rewritten against `admitValue`/`projection`/`transition`.
- 35 model+fixture tests pass; all 7 browser suites pass on Chrome 157 (file://).

## 2026-11-13 — test review (6)

- Added 3 follow-up steps. 35 model tests pass, and the synchronized suite passes on Chrome 157.

## 2026-11-13 — test review (6) follow-up

- addressed 3 review steps: projection test formula copies replaced by
  count/results agreement and fixed `missing`-selection case; approval-like
  model test uses `*-MARK` values, redundant round trip dropped; synchronized
  count compared numerically, export filename assert dropped.
- 35 model+fixture tests pass; all 7 browser suites pass on Chrome 157 (file://).

## 2026-11-13 — test review (7)

- Added 3 follow-up steps. 35 model tests pass, and the boundary and lifecycle suites pass on Chrome 157.

## 2026-11-13 — test review (7) follow-up

- addressed 3 review steps: boundary approval-like fields all use `*-MARK`
  markers; lifecycle unsafe/non-JSON duplicates of smoke removed (header,
  summary, README updated); lifecycle count/board-info wording unpinned.
- 35 model+fixture tests pass; all 7 browser suites pass on Chrome 157 (file://).

## 2026-11-13 — test review (8)

- Added 2 follow-up steps. 35 model tests pass, and the boundary and synchronized suites pass on Chrome 157.

## 2026-11-13 — test review (8) follow-up

- addressed 2 review steps: boundary `-MARK` check covers full
  `outerHTML` (text, attributes, title); synchronized long-text list
  check asserts entry presence by id, not title length.
- 35 model+fixture tests pass; boundary and synchronized suites pass on Chrome 157 (file://).

## 2026-11-13 — test review (9)

- Added 1 follow-up step. Tests not run: the sandbox blocked `node --test`.

## 2026-11-13 — test review (9) follow-up

- addressed 1 review step: synchronized-suite export checks removed;
  header, summary, and README point to `browser-export.cjs`.
- 35 model+fixture tests pass; synchronized suite passes on Chrome 157 (file://).

## 2026-11-13 — test review (10)

- Added 2 follow-up steps. 35 model tests pass; browser suites not run.

## 2026-11-13 — test review (10) follow-up

- addressed 2 review steps: lifecycle malformed loop reduced to one
  rejected replacement (README/header updated); orientation Tab comment
  matches its assertion.
- lifecycle and orientation suites pass on Chrome 157 (file://).

## 2026-11-13 — test review (11)

- Added 2 follow-up steps. Browser suites not run; one Chrome 157 layout probe.

## 2026-11-13 — test review (11) follow-up

- addressed 2 review steps: synchronized status filter checked against
  rendered note status with non-empty matches; orientation Fit/Reveal
  preconditions asserted.
- synchronized and orientation suites pass on Chrome 157 (file://).
