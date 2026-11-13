# Execution checklist

This is a new-scope assessment, not a copy of task 004's completed steps.
Existing implementation and historical tests may satisfy items after
verification. G5 was resolved by scoped user acceptance; see Slice 7.

## Plan-review follow-up

- [x] Resolve the custom-field display ambiguity from the plan-review item in
      design-steps.md: plan and Slice 1 now require unchanged preservation and
      noninterpretation, not arbitrary custom-field display. Qualified display
      of known `session.review` remains required. Documentation clarification
      only; runtime verification below remains unchecked.

## Slice 1: Assessment and boundary audit

- [x] Read the current viewer code, contracts, read-only design docs
      (design.md, R1–R8, inspection, state-boundaries, validation), and task
      004 evidence; map each of AC1–AC7 to existing behavior/tests and record
      concrete gaps and reusable evidence in implementation.md.
- [x] Inspect for residual approval UI, actions, records, status computation,
      withdrawal/replacement, or review-package paths; remove any found and
      record the audit result (AC4).
- [x] Verify accepted board values and source metadata are immutable; use
      approval-like unknown-field fixtures to check unchanged parsed values
      through admission/export (AC4; complete round trips in Slice 5). Arbitrary
      custom-field display is not required; no generic inspector is to be added.
- [x] In browser checks, confirm approval-like unknown fields create no approval
      controls or computed authoritative status. Separately verify known
      `session.review` is displayed unchanged with the author-text/not-viewer-
      approval qualification (AC4). Do not treat generic round-trip tests as
      evidence for these UI checks.
      - Slice 1 evidence: tests/model.test.cjs (approval-like round trip,
        immutability), tests/browser-boundary.cjs (Chrome, file://). See
        implementation.md 2026-11-12 Slice 1.

## Slice 2: Load lifecycle and recovery

- [x] Verify distinct start/example/loading/empty/error states with empty and
      malformed fixtures (AC1).
- [x] Verify structural/schema and explicit-reference admission checks reject
      invalid boards without replacing the accepted board, including types,
      enumerations, limits, collection-local unique IDs, references, and
      self-link rejection (AC1, AC6).
- [x] Verify overlapping/stale read ordering: a stale read never replaces a
      later accepted board (AC1).
- [x] Implement and test the renderer-failure outcome table: previous board
      restored → it remains accepted with board/list/inspector/counts
      referring to it and export available; restoration fails or no previous
      board → no accepted board, unavailable/start state with Open board and
      Explore example retry paths, export disabled (AC1, AC5).
- [x] Verify local `file://` startup, offline operation, and data-only
      rendering with injection/unsafe fixtures; confirm no network access and
      no new runtime dependencies (AC6).
      - Slice 2 evidence: tests/browser-lifecycle.cjs (Chrome, file://);
        schema/limits/enums in model.test.cjs. See implementation.md Slice 2.

## Slice 3: Synchronized inspection

- [x] Verify board/list/inspector views and counts agree on selection and
      filter state across shared projections (AC2).
- [x] Verify full text, conditions, alternatives, evidence, and hidden link
      endpoints remain reachable without content mutation or causal inference,
      using long-text, branching, repeated, and dense fixtures (AC2).
- [x] Verify search and type/evidence filters change presentation only and
      never board content (AC2, AC4).
      - Slice 3 evidence: tests/browser-synchronized.cjs (Chrome, file://).
        No behavior gaps; added results-list `data-result-id` hook only.

## Slice 4: Orientation and access

- [x] Verify orientation, navigation history, and fit/zoom/reveal controls;
      confirm independent resets preserve unrelated context (AC3).
- [x] Verify keyboard paths reach equivalent detail: focus order, selection,
      inspector access, and history navigation (AC3).
- [x] Verify narrow-screen reflow reaches equivalent detail without content
      loss (AC3).
- [x] Fix demonstrated gaps from slices 3–4 incrementally with focused tests;
      record each fix in implementation.md.
      - Slice 4 evidence: tests/browser-orientation.cjs (Chrome, file://).
        No gaps found in slices 3–4; no viewer code changes.

## Slice 5: Export and state lifecycle

- [x] Verify export produces the complete unchanged parsed version-1 board,
      including custom fields and filtered-out notes, independent of active
      filters/selection (AC5).
- [x] Verify export uses the accepted board at command handling, including
      while a file read is pending, and never a failed replacement candidate
      (AC5).
- [x] Verify download and reload notices state that export does not imply
      verified saving and that board/view state does not persist across
      reloads (AC5).
      - Slice 5 evidence: tests/browser-export.cjs (Chrome, file://). Fix:
        export notice + footnote wording. See implementation.md Slice 5.

## Slice 6: Regression and environment evidence

- [x] Run model-level test suites; record results in implementation.md.
- [x] Run actual `file://` browser regressions across available browsers;
      record versions, fixtures, script/network errors, and unsupported
      environments (AC6, AC7 input).
      - Slice 6 evidence: Chrome 157.0.8103.51, all 7 suites pass (file://,
        no network/script errors). Added `BROWSER` engine selection
        (tests/browser-launch.cjs).
- [x] Rerun the browser suites under `BROWSER=firefox`, `webkit`, `chromium`
      once matching Playwright engines are installed (`npx playwright install`,
      needs network; Safari itself is not drivable by Playwright). Fix any
      engine-specific failures. Fold the results into Slice 7 environment
      criteria.
      - Done: Firefox 159.0, WebKit 27.2, Chromium 158.0.8127.18 — all 7
        suites pass (file://). No engine-specific fixes needed.

## Slice 7: Acceptance evidence and handoff

- [x] Record user acceptance for current use: “It is good enough for me.” G5
      resolved by explicit renegotiation, not by claiming agreed numerical targets
      or completed user studies (2026-11-12).
- [x] Use task 005's recorded model and cross-engine browser results for AC1–AC6;
      task 004 results remain historical, not additional acceptance evidence.
- [x] Record U1–U6 limitations: representative-user trials, screen-reader trials,
      actual Safari checks, and quantitative dense-workload measurements remain
      unperformed. Further studies are waived as prerequisites for this task,
      not marked as passed.
- [x] Synchronize viewer README, architecture/design/validation documentation,
      and mementum state. Reviewed data-format and state-boundaries contracts;
      no format or recovery-contract changes required.
- [x] Record AC1–AC7 evidence and scoped human acceptance in implementation.md;
      close the task under the explicitly renegotiated acceptance obligations.

## Implementation-review follow-up

- [x] Consolidate duplicated browser-suite harness code (context/page setup,
      `pageerror`/`request` capture, `upload`/`set`/`exported` helpers, the
      `slow-*` `File.prototype.text` hook in lifecycle/export) into the
      existing shared `tests/browser-launch.cjs` (or a sibling helper), and
      use one network rule everywhere: smoke/inspection/boundary only flag
      `^https?:`, while the newer suites flag any non-`file:`/`blob:` request.
      - Done: `openViewer`/`fixture` in tests/browser-launch.cjs; all suites
        flag non-`file:`/`blob:` requests, page errors, and dialogs.
- [x] Replace fixed `page.waitForTimeout(100)` stale-read checks
      (browser-lifecycle.cjs ×2, browser-inspection.cjs) with a deterministic
      settle, e.g. have `releaseRead[name]()` return the read promise and
      await it plus the handler continuation, so "stale read ignored" cannot
      pass vacuously on a slow engine.
      - Done: `releaseRead` resolves after the read and one macrotask; the
        inspection scroll check awaits the scroll event and two frames.
        Mutation check: removing the generation guard fails "stale read ignored".
- [x] Make export read the accepted snapshot directly (`accepted.board`)
      instead of the parallel `model` variable in viewer.js, so the AC5
      "export uses the accepted board" contract is structural rather than
      relying on `show`/`commit` keeping `model` and `accepted` aligned.
      - Done: export checks and serializes `accepted.board`.

## Implementation-review follow-up (2)

- [x] Clear a superseded read's file input. In `viewer.js` `openFile`, the
      `finally` clears `event.target.value` only when the read is still the
      newest one. If an example load or a read from the other input supersedes
      it, that input keeps the stale selection (probe: `#file` stays
      `C:\fakepath\slow-a.json` after `#start-sample`). Choosing the same file
      again then fires no `change` event, so the board can't be reopened. Always
      clear the input that triggered the read. Keep the `aria-busy` reset
      generation-guarded. Add an assertion to `browser-lifecycle.cjs` after the
      "superseded by choosing the example" case.
      - Done: `openFile` always clears its triggering input; `aria-busy`
        reset stays generation-guarded. Assertion fails without the fix.

## Implementation-review follow-up (3)

- [x] Clear board identity when no board stays accepted. In `viewer.js`
      `commit`, the unrecoverable branch clears the model, board, details,
      results, and chips, and disables export. It leaves `document.title`
      unchanged. Probe: load the sample, then make `boardSummary` throw and open
      another file. The start state shows, but the tab title is still
      "From order to confirmation · EventStorming". A board that is no longer
      accepted stays in the title, against the design's "no active board
      details" outcome (AC1). The hidden summary fields (`#title`, `#review`,
      `#question`, `#board-info`, …) also keep their old text. Reset
      `document.title` to the start title and clear those fields. Add an
      assertion to the `browser-lifecycle.cjs` case where restoration also fails.
      - Done: unrecoverable `commit` calls `clearSummary`, restoring the
        startup `document.title` and summary-field text. Assertion fails
        without the fix.

## Implementation-review follow-up (4)

- [x] Clear the remaining board-derived workspace state when no board stays
      accepted, through one reset path. The unrecoverable `commit` branch in
      `viewer.js` clears a hand-picked set of elements and then calls
      `clearSummary`. It skips `#count`, the filter/zoom controls, and the
      history buttons. Probe (Chrome 157): load the sample, search "payment",
      select E2, make `boardSummary` throw, then open another file. `#count`
      still says "9 / 16 notes match", and `#search` still holds "payment",
      though `view` was reset in `show`. Back and Reveal stay enabled. The
      design calls for "no active board details or counts" (AC1). Move the
      branch into one `clearBoard()` that resets `view` and reuses
      `syncControls`/`syncHistory`. It should also clear `#count`, chips,
      details, results, and the board, then call `clearSummary`. That way, new
      board-derived UI can't be missed. Extend the `browser-lifecycle.cjs`
      restoration-fails case to assert these.
      - Done: unrecoverable `commit` calls one `clearBoard()` (resets `view`,
        zoom, `syncControls`/`syncHistory`, `#count`, chips, details, results,
        board, summary, workspace). New assertions fail without the fix.

## Test review follow-up

- [x] Cover the example-replacement renderer-failure restore. The design's
      outcome table applies to "file and example replacement", but tests only
      exercise an example render fault with no prior board
      (`browser-inspection.cjs`, `#start-sample` after reload). The
      previous-board-restored row goes through `loadSample` → `commit` →
      `renderFault`, and no test covers it. In `browser-lifecycle.cjs`, accept a
      non-sample board, make the sample fail to render, and click `#sample`.
      Assert the previous board stays shown (title, notes, counts), the message
      says the previous board is shown unchanged, and export returns that board.
      Then drop the weaker duplicate render-fault block from
      `browser-inspection.cjs`, since the lifecycle suite covers both rows of the
      outcome table.
      - Done: lifecycle covers example restore over a non-sample board (title,
        tab title, notes, list, counts, message, export) and example fault with
        no board; inspection render-fault block removed.

## Implementation-review follow-up (6)

- [x] Remove test-only model API that duplicates the shared projection and
      board index. `viewer.js` never calls `M.connections` (it scans
      `model.links`, though `index.incoming`/`index.outgoing` back
      `relationships`), `M.selectionOutsideFilters` (it duplicates
      `projection().selectedOutsideFilters`), or `projection().dimmed`
      (`applyFilters` uses `visible`). Only `model.test.cjs` uses them, partly to
      cross-check the projection against itself. Drop them from `model.js` and
      `api`. Rewrite the affected tests against `projection`/`relationships`,
      so there is one derivation path for each fact.
      - Done: `connections`, `selectionOutsideFilters`, `projection().dimmed`
        removed; tests use `relationships`/`projection` (visible cross-checked
        against `matches`).

## Implementation-review follow-up (7)

- [x] Render each load once. `show` calls `renderBoard`, which ends with
      `applyZoom()` and `applyFilters()`, then calls `reset()`, which applies
      zoom and filters again. Every file/example load and restore therefore
      computes the projection and rebuilds the results list, inspector, and
      links twice. The first `applyZoom` also rescrolls using the previous
      board's `appliedZoom`. `view = M.initialView()` is set in both `show` and
      `reset`. `renderBoard` is only called from `show`. Make it build the board
      DOM only, and let `reset()` be the single path that applies view state.
      Drop the duplicate `view` reset from `show`. Existing lifecycle and
      orientation suites cover the result.
      - Done: `renderBoard` builds DOM only; `reset()` alone applies zoom and
        filters; `show` no longer resets `view`.
- [x] Use the board index for lane/column lookup, or stop building those maps.
      `indexBoard` builds `lanes` and `columns` maps that nothing reads.
      Meanwhile `renderDetails` does a linear `model.lanes.find` /
      `model.columns.find` on every selection. Use `index.lanes.get` /
      `index.columns.get` there, like `noteById` does for notes. Also remove the
      unused `index` parameter of `orderedNotes`, which `results` threads
      through.
      - Done: `renderDetails` uses `index.lanes`/`index.columns`; `index`
        dropped from `orderedNotes` and `results` (callers/tests updated).

## Implementation-review follow-up (8)

- [x] Remove the unused `board` parameter of `M.relationships`. In `model.js`,
      `relationships(board, index, view, id)` reads only `index` and `view`;
      `board` is never used. This is the same kind of unused parameter as the
      `index` that review (7) removed from `orderedNotes`/`results`. Drop it, and
      update the caller in `viewer.js` `renderDetails` and the callers in
      `model.test.cjs`/`fixtures.test.cjs`. Also drop the `index` bindings that
      review (7) left unused in tests: `model.test.cjs` "results are in column,
      lane, then file order…" and `fixtures.test.cjs` "empty fixture yields no
      results…".
      - Done: `relationships(index, view, id)`; viewer and test callers
        updated; unused test `index` bindings dropped.

## Implementation-review follow-up (9)

- [x] Trim the remaining model API that nothing in the viewer needs. `model.js`
      exports `deepFreeze` and `indexBoard`, but nothing outside `model.js`
      calls them (`admit` uses both internally). `visibleNotes` and
      `filterChips` are only called by `model.test.cjs`, and they duplicate
      `projection().visible`/`.chips`. That's the same test-only duplication
      review (6) removed for `selectionOutsideFilters`/`dimmed`. Keep these
      functions internal and drop them from `api`. Rewrite the
      `visibleNotes`/`filterChips` tests against `projection`. Drop the
      tautological cross-check `assert.deepEqual(p.chips, M.filterChips(view))`
      in the "projection keeps board, results list and inspector consistent…"
      test, since `p.chips` is `filterChips(view)`.
      - Done: `deepFreeze`, `indexBoard`, `visibleNotes`, `filterChips`
        dropped from `api` (kept internal); tests use `projection`
        `.visible`/`.chips`; tautological chips cross-check removed.

## Implementation-review follow-up (10)

- [x] Use the shared projection for keyboard stepping, and derive its result
      order once. The results-list and board `keydown` handlers in `viewer.js`
      call `M.results(model, view)`. That is a second derivation of the list
      that `projection().results` renders, which the projection comment says
      must be shared "so the three surfaces cannot disagree". Inside
      `projection`, `visibleNotes` and `results` each run `matches` over every
      note, and `results` re-sorts the board (`orderedNotes`) on every keystroke
      and selection. The reading order depends only on the board. Compute it once
      at admission (for example `index.order`). Derive `results` by filtering it
      with `visible`. Have both handlers use `M.projection(model, index,
      view).results`. Then `results`/`orderedNotes` can leave `api`; rewrite
      `model.test.cjs`/`fixtures.test.cjs` callers against `projection`.
      - Done: reading order computed once at admission (`index.order`);
        `projection().results` filters it by `visible`; both keydown handlers
        use `M.projection(...).results`; `results`/`orderedNotes` dropped from
        `api`; tests rewritten against `projection`.

## Implementation-review follow-up (11)

- [x] Stop re-deriving board layout order in `stepNote`. Review (10) computed
      reading order once at admission (`index.order`). But `model.js`
      `stepNote(board, ids, …)` still calls `orderedNotes(board)` for its
      no-selection fallback. On every arrow keystroke it also rebuilds the
      column/lane position maps and the per-cell stack `slot` map from the
      board. Its only caller passes `projection().results`, which is already
      in reading order, so the fallback is just `ids[0]` / `ids.at(-1)`. The
      column, lane, and slot positions depend only on the board. Compute them
      once in `indexBoard` (for example `index.position`), and have
      `stepNote(index, ids, current, key)` read them. Then `orderedNotes`
      has a single caller (`indexBoard`). `viewer.js` `renderBoard` derives the
      same stack slot separately: it runs `model.notes.filter` for each lane ×
      column cell. Let it use the indexed cell grouping too, so the board
      layout and keyboard stepping can't disagree. Update the `stepNote`
      callers in `model.test.cjs` and `fixtures.test.cjs`.
      - Done: `indexBoard` computes `index.cells` (lane → per-column note
        stacks) and `index.position` (id → column/lane/slot);
        `stepNote(index, ids, …)` reads them and falls back to
        `ids[0]`/`ids.at(-1)`; `renderBoard` uses `index.cells`;
        `orderedNotes` now only called by `indexBoard`; tests updated.

## Implementation-review follow-up (12)

- [x] Derive reading order from the indexed cells and drop `orderedNotes`.
      Review (11) left `orderedNotes` with one caller, `indexBoard`. It
      rebuilds the column and lane position maps that `indexBoard` has just
      built with `at` (its `pos` helper is the same as `at`). It then sorts the
      notes by column, lane, then file order. `index.cells` already holds that
      order: lane → per-column note stacks in file order. So `order` is
      columns × lanes × cell stack, e.g.
      `board.columns.flatMap((_, c) => board.lanes.flatMap(l => cells.get(l.id)[c])).map(n => n.id)`.
      Build `order` that way, so reading order, board stacking, and keyboard
      stepping come from one layout derivation, then remove `orderedNotes`.
      The model reading-order test already checks the column/lane/file order.
      - Done: `indexBoard` builds `order` as columns × lanes × `cells` stack;
        `orderedNotes` removed.

## Implementation-review follow-up (13)

- [x] Name the stack pitch shared by board layout and link routing. `viewer.js`
      hard-codes the per-slot pitch `158` three times: in `renderBoard`
      (`laneHeight = … * 158 + 24`, `top = y + 20 + slot * 158`) and in
      `renderLinks`, where `Math.abs(to.y - from.y) <= 158` decides whether
      a same-column link joins adjacent stack slots (straight line) or bends
      around intervening notes. Routing therefore depends on a duplicated
      layout literal. If someone changes the pitch in one place only, links
      between adjacent notes will route wrongly, and no test will fail. Add
      `slotPitch` next to `colWidth`/`noteHeight` and use it at all three
      sites. Alternatively, decide adjacency from `index.position` (same `c`
      and `l`, `|Δs| === 1`). That keeps routing on the single layout
      derivation from reviews (11)/(12). The existing inspection/orientation
      suites cover link rendering.
      - Done: `slotPitch = 158` declared with `colWidth`/`noteHeight`; used
        for lane height, stack top, and adjacent-slot link routing.

## Implementation-review follow-up (14)

- [x] Derive Up/Down board stepping from reading order. In `model.js`,
      `stepNote` handles ArrowUp/ArrowDown by filtering same-column
      candidates, sorting them by lane distance and then slot distance, and
      picking the top or bottom slot of the nearest lane with a `reduce`. This
      re-derives the lane-then-stack order that `ids` already has: `ids` is
      `projection().results`, which is `index.order` (columns × lanes × stack)
      filtered by `visible`. So ArrowDown is just the next id in `ids` with the
      same `position.c`, and ArrowUp is the previous one; with none, keep
      `current`. A probe compared both versions on every non-malformed fixture,
      for every note and both keys, with four filter subsets: 1,808 cases, no
      differences. Replace the vertical branch with that scan, so vertical
      stepping comes from the same layout derivation as reviews (11)/(12). Keep
      the sort for Left/Right, which needs nearest-lane/slot distance. The
      existing `stepNote` model and fixture tests cover the behaviour.
      - Done: Up/Down return the previous/next id in `ids` with the same
        column (else `current`); Left/Right keep the distance sort.

## Test review follow-up (2)

- [x] Remove the test-only `data-result-id` attribute from production. Slice 3
      added `button.dataset.resultId` in `viewer.js` `renderResults` only as a
      test hook. Nothing in the viewer, CSS, or HTML reads it. The
      synchronized, orientation, and lifecycle suites select results through it.
      Results buttons show only `note.title`. In the `repeated` fixture, E1–E3
      are all "Payment requested", so their list entries look the same except
      for the tooltip. Prefer putting the note id in the button's visible text
      or accessible name, as inspector endpoint buttons do (`${id} · ${title}`).
      Then select results by role/name in the tests and drop `data-result-id`.
      - Done: results buttons read `${id} · ${title}` (tooltip keeps type ·
        status); `data-result-id` removed; tests use shared `result(id)`
        (role/name) and `resultIds()` from browser-launch.cjs. Smoke endpoint
        click scoped to `#details`.

- [x] Stop re-implementing search semantics in `browser-synchronized.cjs`.
      `oracleMatches` copies `M.matches`: the searched fields, type labels, and
      case folding. Its comment says "update if search changes". Changing which
      fields are searched, which the design doesn't fix, therefore breaks a
      suite that is about surface agreement. Search correctness is already
      covered in `model.test.cjs` (`matches` and the projection cross-check). In
      the browser, assert that the board non-dimmed set, the results list, and
      `#count` agree with each other and with selection. Keep one or two anchored
      known results (e.g. "provider terms" → H2) so agreement can't pass
      vacuously. Consider shrinking the query × type × status grid (≈30 s).
      - Done: oracle removed; board non-dimmed set, list, and `#count` must
        agree with each other and selection; anchors '' → all, "provider
        terms" → H2, no-match → []; type filter checks matching board types.
        Grid shrunk to 11 cases.

- [x] Don't pin startup copy in the `browser-lifecycle.cjs` restoration-fails
      case. It asserts the literal strings `'EventStorming · Board viewer'`,
      `'EventStorming board'`, and `''` for the summary fields. The behaviour
      under test is "back to the startup identity" (`clearSummary`), not that
      wording. Capture `page.title()` and the summary-field texts right after
      `openViewer`, before any load, and assert they are restored. That way a
      copy change in `index.html` can't fail the test.
      - Done: startup `page.title()` and summary-field texts captured after
        `openViewer`, asserted restored.

- [x] Drop `browser-inspection.cjs` checks that the task 005 suites now cover
      in full. `browser-orientation.cjs` covers Back/Forward, Reveal (focus and
      scroll only), Fit and reset viewport keeping filters, and Home and arrow
      keyboard stepping. `browser-synchronized.cjs` covers list/board match
      agreement and the selection-outside-filters notice. `browser-inspection.cjs`
      still has weaker copies of each. Keep only the checks that are unique to
      inspection: chips, Escape in search, skip links, centre-preserving zoom,
      branching relationships, and offscreen endpoint markers. Each behaviour
      then has one authoritative browser test.
      - Done: inspection keeps start-panel open, chips/zero results, Escape,
        skip links, zoom centre, branching, offscreen markers. Moved the
        unique fit-whole-board and reveal-in-viewport assertions and results
        ArrowDown/End stepping into browser-orientation.cjs.

## Test review follow-up (3)

- [x] Drop the self-check on the test's own case table in
      `browser-synchronized.cjs`. `assert.ok(cases.some(c => !c.anchor),
      'unanchored cases exercised')` checks the literal `cases` array, not the
      viewer. It can only fail if someone edits the test, so it is a test of
      the test. Remove it. The anchored cases already stop agreement from
      passing vacuously.
      - Done: assertion removed.
- [x] Keep one authoritative browser test for each export-identity case.
      Both `browser-lifecycle.cjs` and `browser-export.cjs` check that export
      returns the accepted board while a read is pending, and again after a
      rejected candidate. The lifecycle checks are single inline asserts
      (`'export during a pending read uses the accepted board'` and
      `'export after rejections is the accepted board'`). `browser-export.cjs`
      covers the same cases more fully (after release → new board, rejected
      candidate → previous board). Remove the two lifecycle asserts. Keep the
      lifecycle export checks that belong to the renderer-failure outcome table,
      and update the lifecycle header/summary text to match.
      - Done: both lifecycle asserts removed; renderer-failure export checks
        kept; header points to browser-export.cjs, summary drops
        "pending-read export".

## Test review follow-up (4)

- [x] Update the viewer README's `browser-lifecycle.cjs` description. It still
      lists "export during a pending read", but test review (3) removed that
      assert from the lifecycle suite. `browser-export.cjs` is now the only
      suite that checks it, and the README's export paragraph already says so.
      Drop the phrase from the lifecycle paragraph so the suite docs match the
      tests.
      - Done: phrase dropped from the lifecycle paragraph.
- [x] Stop pinning full copy strings where the behaviour is identity or
      qualification. Test review (2) made the same change for startup copy.
      Two asserts still compare whole strings:
      - `browser-boundary.cjs` compares `.review strong` to the full string
        `'Source review (from file, not a viewer approval):'`. AC4 needs the
        source review to be qualified as author text, not this punctuation.
        Match the qualifying phrase instead (e.g. `/not a viewer approval/`).
      - `browser-lifecycle.cjs` (example-restore case) compares `page.title()`
        to `'Later board · EventStorming'`, which fixes the tab-title format.
        Assert that the title contains the restored board's title. Better, also
        assert that it differs from the captured `startupTitle`.
      - Done: boundary matches `/not a viewer approval/`; lifecycle asserts the
        tab title includes "Later board" and differs from `startupTitle`.

## Test review follow-up (5)

- [x] Compare lifecycle exports as parsed values, not bytes. The
      `browser-lifecycle.cjs` render-fault cases compare `exported()` with
      `sampleText`/`otherText` (`JSON.stringify(…, null, 2) + '\n'`). That fixes
      `serialize`'s indentation and trailing newline. The design asks for a
      "complete unchanged parsed" board. Use `exportedJson()` and `deepEqual`
      against `sample`/`later`, as `browser-export.cjs` does.
      - Done: render-fault exports use `exportedJson()` + `deepEqual` against
        `sample`/`later`; uploads no longer pin indentation.
- [x] Drop the projection test's copy of the filter rule. In `model.test.cjs`
      "projection keeps board, results list and inspector consistent…", the
      line `[...p.visible] == board.notes.filter(n => M.matches(…))` repeats
      `projection`'s own `notes.filter(noteMatches…)`. It is the same kind of
      tautology as the `p.chips == filterChips(view)` check that review (9)
      removed. Fixed filter cases are already pinned elsewhere (`['H2']` for
      "provider terms", the status-filter reading-order test). Remove the line.
      - Done: line removed.
- [x] Remove the vacuous model test "export includes every note regardless of
      view filters or selection". `M.serialize(board)` takes no view, so the
      view setup can't change its result, and the projection assert only checks
      the setup. "version-1 custom fields … survive admission, export and
      re-admission" already covers complete export at model level.
      `browser-export.cjs` covers filter/selection independence in the UI.
      - Done: test removed.
- [x] Finish trimming the test-only model API (as in reviews (6)/(9)).
      `viewer.js` never calls `M.validate`, `M.matches`, `M.minZoom`, or
      `M.maxZoom`; only the tests do. Keep them internal and drop them from
      `api`. Write the validation cases against `M.admitValue(…).error` (the
      path the viewer uses). Write the search cases against
      `projection(…).visible`. Write the zoom-bound cases against the clamped
      `transition` result itself (e.g. very large/small requests clamp to
      fixed bounds that stay inside the range), not against exported constants.
      - Done: `validate`, `matches`, `minZoom`, `maxZoom` dropped from `api`;
        validation via `admitValue(…).ok/.error`, search via `projection().visible`,
        zoom bounds via clamped `transition` results (fitZoom lower bound too).

## Test review follow-up (6)

- [x] Drop the projection test's remaining copies of `projection`'s own
      formulas. In `model.test.cjs` "projection keeps board, results list and
      inspector consistent…", three asserts restate the implementation line by
      line, as the `visible` and `chips` copies that reviews (5)/(9) removed
      did:
      - `p.selected == (index.notes.has(view.selected) ? view.selected : null)`
      - `p.selectedOutsideFilters == Boolean(p.selected) && !p.results.includes(p.selected)`
      - `p.count.matching == p.visible.size` (`count.matching` *is* `visible.size`)
      Replace them with checks between surfaces and fixed cases. Compare
      `p.count.matching` with `p.results.length`, which is the list the count
      describes. Assert `p.selected === null` for the `{select: 'missing'}` view.
      The fixed `selectedOutsideFilters` cases are already pinned in "zero
      results keep the selection…" and "filter and viewport resets are
      independent…".
      - Done: three formula copies removed; asserts `count.matching ===
        results.length` and `selected === null` for the `missing` view.
- [x] Make the model approval-like test's non-interpretation check use
      distinctive markers. "approval-like custom fields round trip unchanged
      and are not interpreted" only checks that the summary doesn't contain
      `'approved'`. Its `reviewStatus: 'accepted'`, `approvalStatus:
      'rejected'`, and `by: 'someone'` values go unchecked, and those common
      words could also show up in ordinary session text. Use unique marker
      values, as `browser-boundary.cjs` does (`APPROVER-MARK`/`APPROVAL-MARK`),
      and assert that none appear in `boardSummary`. The round-trip assert
      repeats "version-1 custom fields at every level survive…". Keep it only
      if it adds something beyond the approval-like field names.
      - Done: unique `*-MARK` values; summary must not contain `-MARK`.
        Round-trip assert dropped (custom-fields test covers it); test renamed
        "approval-like custom fields are not interpreted".
- [x] Stop pinning formats the design doesn't fix in the browser suites,
      following test reviews (2)/(4):
      - `browser-synchronized.cjs` compares `#count` to the full string
        `` `${n} / ${total} notes match` `` twice, in the filter grid and the
        dense case. The behaviour is that the count agrees with the list and the
        total. Parse the two numbers from `#count` and compare them with
        `listMatching.length` and the note total.
      - `browser-launch.cjs` `exported()` asserts `suggestedFilename() ===
        'event-storming-board.json'` on every export in every suite. The design
        requires a complete, unchanged export, not this filename. Drop the
        assert, or keep just one check in `browser-export.cjs` that the
        download is named as a `.json` file.
      - Done: synchronized parses the two numbers from `#count`; filename
        assert dropped from `exported()`.

## Test review follow-up (7)

- [x] Use distinctive markers for every approval-like field in
      `browser-boundary.cjs`, as test review (6) did for the model test.
      `board.approval.status = 'approved'` and `board.session.approved = true`
      are never checked: the body assert only looks for `APPROVER-MARK` and
      `APPROVAL-MARK`. Give those fields unique marker values too, e.g.
      `APPROVAL-STATUS-MARK` and `SESSION-APPROVED-MARK`, and assert that no
      `-MARK` text appears in the page body. Plain words like "approved" can
      also show up in ordinary board text, so they aren't safe markers.
- [x] Drop the weaker duplicate data-only checks from `browser-lifecycle.cjs`.
      The "Unsafe fixture" block asserts there is no `img`/inline `script` and
      that the markup appears as text. It never selects a note, so its
      `#details img` check can't fail. `browser-smoke.cjs` covers the same
      behaviour more strongly: it renders an `onerror` payload, opens it in the
      inspector, and checks that `window.injected` is still undefined. In the
      same way, the lifecycle `garbage.json` (`'{not json'`) case repeats
      smoke's `invalid.json` (`'{broken'`) case. Remove both from lifecycle.
      Update the lifecycle header and summary line, and the README lifecycle
      paragraph ("inert unsafe text"), so each behaviour has one authoritative
      browser test.
      - Done: unsafe and `garbage.json` blocks removed; header points to
        browser-smoke.cjs; summary and README drop "inert unsafe text".
- [x] Stop pinning count wording in `browser-lifecycle.cjs`, following test
      review (6). The precondition `assert.match(text('count'), /notes match/)`
      only needs to show that a count is displayed before the unrecoverable
      fault. Assert that it is non-empty, or parse its numbers as
      `browser-synchronized.cjs` does. The restored-board checks
      `assert.match(text('board-info'), /^16 notes/)` (both restore cases) fix
      where the note count sits in the text. Check that it contains `16 notes`,
      as `browser-orientation.cjs` does.
      - Done: precondition asserts `#count` non-empty; both restore cases
        check `#board-info` includes `16 notes`.

## Test review follow-up (8)

- [x] Make the `browser-boundary.cjs` "not displayed" check cover attributes
      too. It only checks `body.innerText` for `-MARK`. The viewer also puts
      note fields into the DOM outside rendered text: the board note
      `aria-label` and `title` tooltip (`viewer.js` `renderBoard`), the results
      tooltip, and `document.title`. An approval-like value that leaked into an
      accessible name or tooltip would show to screen-reader and hover users,
      and this test would still pass. Assert that
      `document.documentElement.outerHTML` contains no `-MARK`. That covers
      text, attributes, and the `<title>` in one check. Keep the controls check
      as it is.
      - Done: asserts `document.documentElement.outerHTML` has no `-MARK`.
- [x] Stop pinning results-list title length in `browser-synchronized.cjs`.
      The long-text loop asserts that the results button text includes
      `note.title.slice(0, 200)`. AC2 needs full text to be reachable, and the
      inspector asserts just above it already prove that (full title,
      description, owner, evidence). The design doesn't say how much of a title
      the list entry shows. A list that legitimately shortened long titles
      (with the inspector keeping the full text) would fail. Remove the assert.
      If list identity matters, check that the entry is found by `result(note.id)`.
      - Done: length assert replaced by `result(note.id)` count 1.

## Test review follow-up (9)

- [x] Keep `browser-export.cjs` as the only browser test for "filters don't
      change export", as test review (3) did for export identity.
      `browser-synchronized.cjs` exports twice more: the sample board before
      and after the filter grid ("filtered export equals unfiltered accepted
      board") and the dense board before and after search plus inspector
      navigation ("dense export unchanged by filters/navigation").
      `browser-export.cjs` already covers both more strongly. It compares
      against the input board, not an earlier export: "export ignores search
      and selection" on a custom-field board, and "dense export with nothing
      matching". Remove the synchronized export checks (`before`,
      `denseBefore`, and the `exportedJson` binding). Update the
      synchronized header ("filters that never change board content") and
      the README synchronized paragraph ("filtering never changes exported
      content"), and point both to `browser-export.cjs`.
      - Done: synchronized export checks and `exportedJson` binding removed;
        header, summary line, and README paragraph point to browser-export.cjs.

## Test review follow-up (10)

- [x] Drop the per-fixture rejection loop in `browser-lifecycle.cjs`.
      "Accepted board survives every malformed candidate" uploads all five
      `malformed-*` fixtures in turn. The viewer has one rejection path
      (`admit` error → message, board unchanged), so the five uploads exercise
      it five times. They only differ in which admission rule fails, and
      `fixtures.test.cjs` "malformed fixtures are rejected with a specific
      error" already covers those rules. `browser-smoke.cjs` also uploads a
      dangling-link board (`dangling.json`), which is the same case as
      `malformed-dangling-link`. Keep one malformed replacement that checks
      the title and note count stay unchanged, and drop the loop. This is the
      same one-authoritative-test rule test review (7) applied to the
      lifecycle duplicates of smoke.
      - Done: one `malformed-duplicate-id` replacement checks message, title,
        and note count; header and README point to `fixtures.test.cjs` for
        per-rule errors.
- [x] Make the `browser-orientation.cjs` keyboard comment match what the test
      checks. The comment says "Tab from the board viewport reaches board
      notes, then results, without a pointer", but the test presses Tab once
      and only asserts that focus lands on a note. Either drop "then results"
      or add the assertion. The results list is already reachable by keyboard
      through the "Results list" skip link (`browser-inspection.cjs`) and the
      Home/ArrowDown/End checks.
      - Done: comment now reads "reaches a board note without a pointer".

## Test review follow-up (11)

- [x] Check the evidence (status) filter in `browser-synchronized.cjs`. In
      the filter grid, type cases check that every non-dimmed board note has
      the selected `data-type`, but status cases only check that the surfaces
      agree with each other. If the `#status` select stopped filtering (for
      example, its `change` handler broke), every note would match on the
      board, list, and count alike, and the suite would still pass. No other
      browser suite uses `#status`. Board notes render their status in
      `.note .status`, so assert that every non-dimmed note in a status case
      shows the selected status. Also require a non-empty match set for each
      type and status case (every option comes from the sample's own notes),
      so neither check passes on an empty set.
      - Done: status cases assert every non-dimmed `.note .status` equals the
        selection; filter-only type/status cases require non-empty matches.
        Disabling the `#status` handler fails "status filter".
- [x] Guard the `browser-orientation.cjs` Fit and Reveal checks with
      preconditions. "fit makes the whole board visible" never checks that the
      board overflowed the viewport before Fit. "reveal changes only scroll"
      and "reveal scrolls the selected note into the viewport" never check that
      the selected note was outside the viewport before Reveal. Both
      preconditions hold today: a probe on Chrome 157 measured the board at
      1192×1272 inside an 830×670 viewport at zoom 1, and E1 outside the
      viewport at maximum scroll at 1.2. A layout or fixture change could make
      them false, and the assertions would then pass without testing anything.
      Assert the overflow before `#fit` and the note being outside the viewport
      before `#reveal`.
      - Done: asserts board overflow before `#fit` and selected note outside
        the viewport before `#reveal` (shared `selectedInViewport`).
