# Implementation notes

## 2026-11-12 — Task preparation

Created task 004 after inspecting open task IDs 001–003; no closed-task directory
was present. The user requested an implementation task, not implementation execution.
No viewer code changed and no runtime tests were run during task creation.

The task applies the system-design relationship Purpose + Context → Architecture
→ Embodiment → Observed qualities. Design acceptance links requirements and UX
choices to responsible state boundaries and scoped verification evidence. The plan
keeps software guarantees separate from human review policy and browser behavior.

Confirmed constraints: inspection without board editing; authoritative approval
without authentication or identity verification. Whole-board-first approval and a
versioned review envelope remain proposals. G1–G4 gate approval implementation;
inspection improvements can proceed independently. G5 covers usability targets and
the operating envelope. Task creation does not settle these decisions.

Existing tasks 001–003 remain unchanged and open for review. This task is a new
implementation scope, not a merger of those tasks. Update steps.md throughout
execution and append dated discoveries, accepted decisions, evidence references,
and trade-offs here without rewriting earlier entries.

## 2026-11-12 — Architectural-fit review

- No architectural review feedback; frozen scope unchanged.
- `ramora/META.md` and `doc/architecture.md` are absent. Architecture context came
  from `AGENTS.md`, `ramora/system-design/INDEX.md` and its decisions/principles/
  qualities sources, `ramora/event-storming-viewer.md`, and the linked redesign
  documents. The linked approval/state proposal supplies ownership and dependency
  boundaries; unresolved G1–G5 remain decision gates, not architectural misfits.

## 2026-11-12 — Ambiguity review

- Ambiguity review added 1 new design step: clarify G5's blocking milestone.

## 2026-11-12 — Inconsistency review

- Inconsistency review added 1 new design step: reconcile the referenced board
  model's “semantic validation” responsibility with the frozen exclusion.

## 2026-11-12 — Design follow-up handoff

- For G5, consult `ramora/event-storming-viewer/design/validation.md`, especially
  “Evidence and next checks”: it calls for concrete failed-task examples and
  baseline/prototype comparison. Distinguish permission to gather exploratory
  evidence from agreement that makes it acceptance evidence; this review selected
  neither a blocking milestone nor stakeholder targets.
- For validation terminology, use `ramora/event-storming-viewer/requirements.md`
  (R4), `ramora/event-storming-viewer/domain-vocabulary.md` (“Accepted board”), and
  `ramora/event-storming-viewer/requirements/kaos/domain-and-agents.md` (DP1).
  The finding concerns a proposed responsibility label, not evidence of an
  implementation defect; do not infer that existing import checks need removal.

## 2026-11-12 — Design follow-ups completed

- Validation currently spans two boundaries: `viewer.js` checks the 2 MiB file
  limit and parses JSON; `model.js` exposes `validate`, which returns the same
  input object rather than freezing or copying it. Preserve admission checks
  without mistaking validation for enforcement of snapshot immutability.
  `tests/model.test.cjs` covers rejection cases and unchanged-value round trips.
- Both follow-ups completed; no scope-question items were present. Documentation
  checks only; no runtime tests or viewer implementation changes.

## 2026-11-12 — Ambiguity re-review

- No new ambiguity review feedback after the completed design follow-ups; frozen
  scope unchanged.

## 2026-11-12 — Inconsistency re-review

- No new inconsistency review feedback after the completed design follow-ups;
  frozen scope unchanged.

## 2026-11-12 — Re-review handoff

- Cross-artifact checks included `ramora/event-storming-viewer/requirements/approval.md`
  (R9–R13, full-value snapshot binding) and
  `ramora/event-storming-viewer/requirements/kaos.md` (KG4–KG12 and environmental
  dependencies). Preserve those traces in any subsequent design follow-up;
  this review established document agreement, not implementation compliance.

## 2026-11-12 — Plan-review: ambiguity turn

- No new plan ambiguity review feedback; reviewed plan/steps at `431688c`.

## 2026-11-12 — Plan-review: inconsistency turn

- No new plan inconsistency review feedback; plan/steps unchanged since the
  ambiguity turn (`993da75`).

## 2026-11-12 — Plan-review handoff

- `skills/event-storming/viewer/tests/browser-smoke.cjs` assumes automatic example
  loading and a combined `#reset` control. When adapting regressions to deliberate
  startup and separate resets, preserve the underlying import, text-safety, export,
  and offline assertions; those legacy UI assumptions are not redesign constraints.
  This was source inspection, not a new test run.

## 2026-11-12 — Slice 1: baseline + state boundaries

- Baseline: Node v26.12.0, `node --test tests/` 7/7 pass. Browser smoke cannot
  run here (`playwright` not resolvable; set `PLAYWRIGHT_MODULE`). viewer.js
  changes are therefore only syntax-checked (`node --check`), not browser-run.
- `M.admit(text, size)` → `{ok, board, index}` | `{ok:false, error}`; parses,
  validates a `structuredClone`, deep-freezes, indexes. Accepted boards are now
  frozen copies (input untouched; custom fields survive). `admitValue` wraps
  JSON.stringify for the built-in sample.
- `index` = Maps `notes/lanes/columns` by id plus `incoming/outgoing` link lists.
- View state is a frozen value `{selected, filters{query,type}, zoom, allLinks,
  back, forward}`; `M.transition(view, action)` actions: select/back/forward/
  filter/clear-filters/zoom/all-links/reset-viewport. `select` of the current id
  is a no-op (same object). Back history may contain `null` (pre-first selection).
- viewer.js: `load` replaced by `commit(admitted)`; size check moved to admit
  (oversized files are not read). Only selection goes through `transition` yet;
  filters/zoom still read from DOM controls. Sample still auto-loads (deliberate
  start state belongs to the inspection-workspace step).

## 2026-11-12 — Slice 2: view state is authoritative in viewer.js

- viewer.js no longer keeps a `selected` variable or reads filter/zoom/all-links
  from DOM; `view` is the single source. Event handlers call
  `update(action, render)`; `syncControls()` writes view → controls (used by reset).
  Still not browser-run (no playwright); verified by `node --check` + model tests.
- `reset` still resets everything at once (`initialView`); separate filter vs
  viewport reset UI belongs to the inspection-workspace step.

## 2026-11-12 — Slice 3: renderer-fault recovery

- viewer.js: `show(admitted)` does the DOM swap; `commit` wraps it, tracks
  `accepted` (last board that rendered fully). On throw: re-`show(accepted)` and
  rethrow `Error("The board could not be displayed (...)")`; if no prior board or
  re-render also fails, clears board/details, sets `model` undefined and
  `error.unrecoverable = true`. `renderFault` maps to honest messages.
- With `model` undefined: `update` skips rendering, `reset` no-ops, export refuses.
  Recovery resets view (prior selection/filters are not restored) — acceptable
  for now; revisit if view restoration on fault becomes a requirement.
- Not browser-run (no playwright); `node --check` + model tests 12/12.

## 2026-11-12 — Slice 4: board-only export contract

- `M.serialize(board)` = `JSON.stringify(board, null, 2) + '\n'`; viewer export
  now calls it, so export is the full accepted board, never view-filtered.
- Round trip holds for custom fields on root/session/columns/lanes/notes/links;
  `serialize(admit(serialize(b)).board)` is byte-stable (key order preserved).
- Data-only rendering/file:// startup/offline still need a browser run.

## 2026-11-12 — Slice 5: ordered results, evidence filter, chips

- Filters now `{query, type, status}`; `matches(note, q, type, status='')`.
  "Evidence" filter = note `status` (observed/reported/…).
- `M.orderedNotes(board)` = column order → lane order → file order;
  `M.results(board, index, view)` = ordered ∩ filters. `M.filterChips(view)` →
  `[{key,label}]` in query/type/status order; `{type:'clear-filter', key}` clears one.
- viewer: `#results` `<ol>` (third grid column) mirrors board selection via
  `aria-current`; `#filter-chips` with per-chip remove + "Clear all filters";
  selected-outside-filter notice has a Clear filters button. Zero results keep
  selection. Not browser-run (no playwright).

## 2026-11-12 — Slice 6: inspector relationships

- `M.relationships(board, index, view, id)` → `{outgoing, incoming, branches}`;
  entries `{link, direction, other, otherOutsideFilters, alternatives:[{link,target}]}`.
  Alternatives = other outgoing links of the link's source (branch siblings);
  `branches` = selected note has >1 outgoing link.
- Inspector uses it (replaces `M.connections` there); `M.connections` kept in API.
- "Outside viewport" endpoint marking not done — needs scroll/layout state.
  Not browser-run (no playwright).

## 2026-11-12 — Slice 7: navigation, fit, centre-preserving zoom, split resets

- Model: zoom transition clamps to `[M.minZoom 0.25, M.maxZoom 2]`, ignores
  non-finite. `M.fitZoom(size, viewport)` ≤ 1, floored to 0.01.
  `M.rescroll(scroll, viewport, size, fromZoom, toZoom)` → scroll keeping centre
  board coordinate fixed, clamped. "Persistent coordinates" = this centre invariant.
- viewer: `appliedZoom` tracks last rendered scale for `rescroll`; non-preset zoom
  (fit) adds a `data-custom` option to `#zoom`. `select` → `renderSelection`
  (also syncs Back/Forward/Reveal disabled state). Reset filters keeps zoom/
  selection/history; Reset zoom & position keeps filters/selection; Reset all = initialView.
- Not browser-run (no playwright).

## 2026-11-12 — Slice 8: keyboard list equivalents, skip links

- `M.stepResult(ids, current, key)` pure: clamps at ends; unknown/filtered-out
  selection → first (Down) / last (Up); unknown key → current; empty → undefined.
- viewer: `#results` keydown uses `M.results` order, calls `select`, refocuses the
  `aria-current` button (list rebuilds on render, so focus must be restored).
- Skip-link targets: `#viewport`, `#results-title` and `#details` (latter two got
  `tabindex="-1"`). Narrow screens show skip links as a sticky Board/List/Details nav
  (anchor jumps, not tabs — no hidden panels, so no extra view state).
- Not browser-run (no playwright).

## 2026-11-12 — Slice 9: spatial board-note keyboard navigation

- `M.stepNote(board, ids, current, key)` pure; `ids` = visible (filtered) notes.
  Up/Down: same column, (lane, stack-slot) order; crossing lanes lands on the
  bottom/top slot of the nearest lane. Left/Right: nearest column with a
  candidate, then nearest lane, then nearest slot. Edges clamp (returns current);
  missing current → first/last in reading order; empty → undefined.
- Stack slot = file order within a (lane, column) cell — matches viewer layout.
- viewer: delegated `keydown` on `#board` for `button.note`; selects, focuses and
  `scrollIntoView({block/inline:'nearest'})` the target. Filtered-out notes skipped.
- Not browser-run (no playwright).

## 2026-11-12 — Slice 10: deliberate start state, board info, source-review label

- No auto-load: page opens on `#start` (Open board `#start-file` / Explore example
  `#start-sample`); board UI wrapped in `#loaded[hidden]`. `setWorkspace(loaded)` toggles
  both and disables Export when empty. Unrecoverable render fault → back to start.
- `#message` moved to top of `<main>` so errors show in the start state.
- `M.boardSummary(board)` → `{title,tags,question,scope,participants,sourceReview,counts}`;
  header shows counts in `#board-info`; review labelled "Source review (from file, not a
  viewer approval)".
- Loading: "Reading <name>…" + `body[aria-busy]`, cleared by the current generation or
  by the example (which bumps `loadGeneration`).
- Header `#sample`/`#file` remain for replacing a loaded board; same handlers.
- browser-smoke.cjs updated to assert start state then click `#start-sample`. Not run.

## 2026-11-12 — Slice 11: representative fixtures

- `viewer/tests/fixtures/generate.cjs` deterministically writes boards: empty,
  long-text (4,000-char fields/labels), branching (3 conditional outcomes), repeated
  (same title ×3, cyclic links), dense (validator limits 30 cols/12 lanes/300 notes/
  600 links), unsafe (markup, `constructor`/`proto__`/`hasOwnProperty` ids, RTL char),
  and five `malformed-*` variants. Regenerate with `node tests/fixtures/generate.cjs`;
  a test fails if committed JSON drifts from the generator.
- JSON files double as manual browser inputs (Open board) and future playwright/U6 workloads.
- Run all model tests: `node --test tests/` (from `viewer/`).

## 2026-11-12 — Slice 12: single shared projection

- `M.projection(board, index, view)` → frozen `{visible:Set, dimmed, results(ids, reading
  order), count{matching,total}, chips, selected (null if unknown id), selectedOutsideFilters,
  links(ids)}`. All render paths (`applyFilters`, `renderSelection`, all-links toggle) compute
  it once and pass `p` to renderChips/Results/Details/Links; viewer.js no longer has its own
  `match` helper. Links rule unchanged: allLinks or touching selection, both endpoints visible.
- `indexBoard` now also returns `links: Map(id → link)`.
- Not browser-run (no playwright).

## 2026-11-12 — Slice 13: browser verification unblocked

- Playwright is not vendored; install it outside the repo and point at it:
  `mkdir -p /tmp/pw && cd /tmp/pw && npm i playwright@1.65.0`, then
  `PLAYWRIGHT_MODULE=/tmp/pw/node_modules/playwright node tests/browser-{smoke,inspection}.cjs`
  (from `viewer/`). Uses `channel: 'chrome'` (system Google Chrome).
- Earlier "needs playwright" slices now browser-verified: both suites pass with no
  console errors or network requests. Earlier slices introduced no regressions.
- New `tests/browser-inspection.cjs`. Render faults are forced by replacing
  `window.EventStormingModel.boardSummary` in the page. The api object isn't frozen,
  and viewer.js calls `M.boardSummary` through the shared reference, so this works
  without a test hook in production code.
- Fault message wording differs by entry point: a file load says "…previous board is
  unchanged." (openFile catch), while the sample/renderFault path says "…shown unchanged".
  Both are accurate, so the test accepts either.
- Model tests: run `node --test tests/*.test.cjs`. A plain `node --test tests/` also
  passes (33/33).

## 2026-11-12 — Slice 14: browser-verify inspector relationships and centre-preserving zoom

- `browser-inspection.cjs` now loads `tests/fixtures/branching.json` through `#file` and checks
  direction, conditions, alternatives, the "(outside current filters)" marker, and navigation to endpoints.
  It then reloads the sample before the render-fault section.
- Zoom-centre check: `rescroll` clamps scroll to the board extent, so the centre only stays fixed
  when it can be reached at every zoom level. At 1440×1000 the sample viewport is 830×670 and the board
  is 1192×1272, so the test centres on (600,600) and tries 120%/85%/100%. A centre near an edge moves
  because of clamping. That is correct behaviour, not a bug. Do not "fix" it.

## 2026-11-12 — Slice 15: endpoints outside the viewport

- `M.inViewport(rect, scroll, viewport, zoom)`: rect is in unscaled board coords (as in the viewer's
  `positions` + noteWidth/noteHeight); any overlap counts as visible, and touching an edge counts as outside.
- The inspector puts an empty `small.offscreen[data-endpoint]` on each relationship. `markOffscreen()` fills in
  " (outside current view)". It runs after renderDetails and is rAF-scheduled on viewport scroll,
  window resize, and applyZoom. `scheduleOffscreen` is a function declaration so it is hoisted
  (applyZoom can run before the listener block).
- The browser test sets the viewport to 700×600 at 120% zoom, then checks at both scroll extremes that each marker matches
  the getBoundingClientRect intersection. Zoom options max out at 120%, so 2 is not available.

## 2026-11-12 — Slice 16: inspection integration run + README sync

- Environment recorded in steps.md (Chrome 157.0.8103.51, playwright 1.65.0, Node 26.12.0); all suites pass.
- README no longer calls the whole redesign "not implemented": inspection is implemented, approval is a proposal.
- Remaining open items are all gated: G1–G4 (approval policy), G5 (operating envelope/U1–U6),
  user studies (failed tasks, U1–U5), U6 measurement, view-state persistence decision, human review.
  No further autonomous inspection work identified.

<!-- IMPLEMENTATION_BLOCKER: START -->
- blocker: All remaining steps need human decisions or user evidence: policy gates G1–G4 for approval semantics, withdrawal and conflicts, retention, and snapshot/schema identity; G5 for the operating envelope and U1–U6 targets; studies with representative users; and a decision on whether view state persists across reload.
- required-human-action: Decide G1–G5 (approval scope/meaning, withdrawal/conflict rules, retention/save expectations, snapshot/schema contract, accepted U1–U6 targets), say whether view state should persist, and arrange the user reviews.
<!-- IMPLEMENTATION_BLOCKER: END -->


## 2026-11-12 — Superseded by read-only scope

The user requested a completely read-only design with no approval capabilities.
Closed task 004 as superseded, not completed; its implementation history and
checklist remain evidence of the original scope. The blocker above is historical,
not a request to resolve approval policy. Task 005 defines the new inspection-only
scope independently and references the existing implementation evidence. G1–G4
and approval-specific user studies no longer apply. Usability acceptance still
needs agreed environments/targets and evidence. No runtime changes in this revision.
