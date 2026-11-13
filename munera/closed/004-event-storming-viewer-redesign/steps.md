# Implementation checklist

Planning artifacts are prepared; all execution steps below remain open. Scope,
gates, and acceptance IDs are defined in [design.md](design.md); execution approach
is in [plan.md](plan.md). Append dated decisions/discoveries to implementation.md
and annotate completed items with test results, evidence paths, or commits.

## Preparation and policy gates

- [ ] Read the current implementation, UX1–UX5, R1–R13, KAOS responsibilities,
      vocabulary, and system-design model; confirm actual starting behavior.
- [x] Run existing model/browser checks and record baseline environment/results.
      Node v26.12.0: model tests 7/7 pass. Browser checks now run with
      playwright 1.65.0 installed outside the repo; see implementation.md.
- [ ] Capture concrete failed user tasks and create representative fixtures for
      empty, long-text, branching, repeated, dense, malformed, and unsafe inputs.
  - [x] Fixtures: `viewer/tests/fixtures/*.json` from `generate.cjs`;
        `tests/fixtures.test.cjs` (7 tests; suite 31/31 pass).
  - [ ] Capture concrete failed user tasks (needs users/observation).
- [ ] Review inspection prototype and settle operating-envelope/test targets G5.
      Do not treat proposed U1–U6 numbers as accepted by task creation.
- [ ] Obtain G1: approval scope/granularity and the meaning of authoritative sign-off.
- [ ] Obtain G2: trusted-process withdrawal/replacement and conflict-resolution rules.
- [ ] Obtain G3: retention, save acknowledgment, and review package expectations.
- [ ] Specify/review G4: snapshot identity, numeric/canonicalization rules, schema
      versions, command identity, binding, and malformed/conflicting-record handling.
      G1–G4 block approval implementation, not independent inspection work.

## State boundaries and admission — AC1, AC6

- [x] Separate immutable board values/indexes, view state, projection rendering,
      and file-admission responsibilities; add pure selector/transition tests.
      `model.js`: admit/admitValue/indexBoard/deepFreeze, initialView/transition,
      visibleNotes/selectionOutsideFilters; 4 new tests (11/11 pass).
  - [x] Route remaining DOM-read filter/zoom/all-links state in `viewer.js`
        through `view`. Controls now dispatch transitions; `syncControls`
        reflects view → DOM. Model tests 12/12; viewer.js syntax-checked only.
- [x] Stage imports, preserve prior accepted state on rejection, ignore obsolete
      read results, and define honest renderer-fault recovery/fallback behavior.
      Staging/rejection/obsolete-read via `M.admit`; renderer faults in
      `commit` re-render the last accepted board or clear to an honest
      "no board" state. Syntax-checked only; needs browser fault test.
  - [x] Add a browser regression that forces a render fault (e.g. stubbed
        renderer throw) and asserts prior-board recovery/messages.
        `tests/browser-inspection.cjs` (recoverable + unrecoverable). Passes.
- [ ] Preserve version-1/custom-field round trips, data-only rendering, local-file
      startup, and offline operation; test all affected paths.
  - [x] Version-1/custom-field round trip: `M.serialize` (used by export) +
        tests for custom fields at all levels, stable re-admission, and
        filter-independent export. Model tests 14/14.
  - [x] Browser-verify data-only rendering, file:// startup, and offline
        operation. browser-smoke passes (no network requests, injected markup inert).

## Inspection workspace — AC2, AC3

- [x] Implement deliberate Open board / Explore example start states, loading,
      empty/error recovery, board information, and separate source-review labels.
      `#start` panel (no auto-load), `#loaded` workspace, `M.boardSummary`, "Reading…"
      + aria-busy, unrecoverable fault returns to start. Model tests 24/24.
  - [x] Browser-verify start/loading/fault-to-start flow. smoke + inspection pass.
- [x] Add ordered result/list views, search/type/evidence filters, counts, filter
      chips, clear action, and selected-outside-filter/zero-result handling.
      `M.orderedNotes/results/filterChips`, `clear-filter` action, status filter;
      viewer Results list + chips + Clear filters. Model tests 17/17; viewer
      `node --check` only.
  - [x] Browser-verify results list/chips/zero-result behaviour. inspection passes.
- [x] Synchronize board, list, and inspector without duplicating authoritative
      state or mutating snapshot data; assert consistency in tests.
      `M.projection` shared by board/count/chips/results/inspector/links;
      consistency + non-mutation tests. Model tests 33/33; `node --check` only.
  - [x] Browser-verify the three surfaces agree after select/filter/back. inspection passes.
- [x] Expose full titles, descriptions, evidence/ownership, relationship directions,
      conditions, branch alternatives, and endpoints outside filters/viewport.
      `M.relationships` + inspector: direction, condition, branch alternatives,
      "(outside current filters)" endpoint marker. Model tests 18/18.
  - [x] Browser-verify inspector relationships (branching fixture: direction,
        condition, alternatives, outside-filter endpoints, endpoint navigation). Passes.
  - [x] Mark relationship endpoints outside the viewport. `M.inViewport` +
        inspector "(outside current view)" marker refreshed on scroll/resize/zoom;
        model tests 34/34; browser-inspection checks markers against DOM geometry.
- [x] Add selection/reveal, back/forward, fit/zoom/recenter, persistent coordinates,
      and independent filter/viewport resets; verify restoration invariants.
      `M.fitZoom/rescroll`, bounded zoom; Back/Forward/Reveal, Fit, Reset zoom &
      position, Reset filters, Reset all. Model tests 21/21; `node --check` only.
  - [x] Browser-verify history/reveal/fit/reset-viewport. inspection passes.
  - [x] Browser-verify centre-preserving zoom (scroll centre stable across zoom change). Passes.
  - [ ] Decide whether view state should persist across reload (e.g. URL hash).
- [ ] Implement keyboard/list equivalents, skip links, explicit focus behavior,
      narrow-screen Board/List/Details, dialog cancellation, and reduced motion.
  - [x] Results-list keyboard stepping (`M.stepResult`, Arrow/Home/End), Escape
        clears search query, skip links (Board/Results/Details; sticky nav on
        narrow screens), focusable panel targets, reduced-motion extended to
        animation/scroll. Model tests 22/22; `node --check` only.
  - [x] Board-note keyboard navigation (arrow keys between notes spatially).
        `M.stepNote` + board keydown handler; model tests 23/23; `node --check` only.
  - [ ] Dialog cancellation (no dialogs yet; revisit with approval confirmation).
  - [x] Browser-verify keyboard/skip-link/focus behaviour. inspection passes.
- [ ] Review U1–U3 with representative users and agreed accessibility environments;
      record actual outcomes and gaps before claiming improved usability.

## Approval and handoff — AC4, AC5; requires G1–G4

- [ ] Add separate review model and tests for applicability, authoritative status,
      immutable board values, invalid bindings, and unverified declared attribution.
- [ ] Implement explicit review summary/confirmation with visible scope/meaning,
      snapshot recheck, cancellation, duplicate-command protection, and no login.
- [ ] Implement agreed withdrawal/replacement/history and conflict presentation;
      preserve original decisions rather than silently overwriting or merging.
- [ ] Add versioned review artifact import/export/readback per agreed contract;
      keep board-only export complete and backward compatible.
- [ ] Track unsaved review changes independently of download requests; implement
      export/discard/cancel replacement guard and best-effort close warning.
- [ ] Exercise wrong-snapshot, filter/confirmation, overlapping-import, invalid
      package, forged metadata, conflicting history, cancelled-save, and reload cases.
      Do not claim forged identity detection or non-repudiation.
- [ ] Review U4/U5 with users; verify scope comprehension and honest save-state labels.

## Integration, evidence, and handoff — AC1–AC7

- [ ] Run model and browser regressions on actual file:// assets; record versions,
      fixtures, script/network errors, and supported/untested environments.
  - [x] Inspection-only run 2026-11-12 (Slice 16): Node v26.12.0, playwright 1.65.0,
        Chrome 157.0.8103.51, macOS; model 34/34, smoke + inspection pass, no
        script/network errors. Untested: Firefox, Safari, assistive tech. Rerun after approval work.
- [ ] After G5 agreement, reassess provisional U1–U6 evidence against the agreed
      criteria and coverage: reuse only demonstrably applicable results, rerun
      affected checks, and collect missing evidence before claiming acceptance.
- [ ] Measure U6 on agreed workload/hardware; record failures and timings, not only
      successful interactions. Explain unmet targets and remaining risks.
- [ ] Update viewer usage, JSON/review contracts, architecture overview, requirements,
      tests, and working state; distinguish implemented behavior from proposals.
  - [x] Viewer README: results list/chips/evidence filter, outside-filter/view markers,
        list keyboard, skip links; inspection marked implemented, approval marked proposal.
  - [ ] Review contract, architecture overview, requirements (after G1–G4).
- [ ] Review purpose→decision→responsibility→test traceability and all AC1–AC7;
      record unresolved obligations rather than checking them off as passed.
- [ ] Obtain human review of delivered behavior/evidence; close only when acceptance
      is met or explicitly renegotiated. Inspection-only delivery is partial completion.
