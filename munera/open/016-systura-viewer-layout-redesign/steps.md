# Implementation checklist

Record results and limits in `implementation.md`, with evidence or commit references.

## Plan-review follow-up

- [x] Define pending attention classification, counts, filtering, grouping, and bundling in `plan.md`; add pure-check work below. Product implementation remains unchecked.

- [x] Define graph-owned endpoint types, unavailable-data retention, hidden counts, and recomputation in `plan.md`; add pure-check and wiring work below.

## 1. Baseline and pure presentation inputs

- [x] Run Node and Python viewer tests; record baseline results and environment.
- [x] Identify layout-dependent renderer, facets, neighborhood, keyboard, evidence, and layout assertions; retain behavior checks. See [assertion inventory](plan/assertion-inventory.md).
- [x] Add pure status-all attention inputs with exact edge matching, outgoing source counts, and explicit pending, missing, ambiguous, stale-read, and failure states.
- [x] Test pending null-pin, mismatch, match, and no-committed-target cases against the plan table: attention/unknown counts, outgoing filtering, groups, ordering, bundle eligibility, and unchanged CLI status/category counts; assert no approval claim.
- [x] Test pin disagreement and unknown/failed attention inputs, including retained stale classifications versus unavailable current counts.
- [x] Extend list inputs to multi-select types and outgoing-attention filtering; preserve search, entity, lifecycle, whole-graph counts, absent facets, and clear-filter behavior.
- [x] Test combined filters, empty results, all types hidden, unknown attention, and independent hidden counts.
- [x] Add and test graph-title and endpoint-type annotations with ID-only/unavailable fallbacks; preserve the existing assertion that node-owned neighborhood endpoints do not borrow graph metadata.
- [x] Test known enabled/disabled endpoint types, missing endpoints, no graph, waiting/loading, stale and failed retained graphs, and recovery with the same successful result. Verify unknown retention with all toggles off, per-side row counts including parallel edges, selected-center retention, complete links, and pure computation without reads.
- [x] Verify unknown-type counts inside bundles when slice 3 adds bundling; retain the pure membership counts.
- [x] Define pure graph-mode and bundle state transitions; test selection retention, top-level-to-neighborhood navigation, map selection, and expansion reset rules.

## 2. B2 shell and existing content

- [x] Move global controls, graph provenance, search, facets, and model summary into full-width bars; remove the page width cap and verify narrow reachability.

- [x] Rebuild `index.html` into global/filter bars, list, graph/definition center, links/history pane, and closed findings drawer; retain observation and action targets.
- [x] Place list, graph/definition, and links/history in three desktop panes with independent scrolling and narrow stacking; verify hidden handling and long-value reachability.
- [x] Replace the interim content-pane height with remaining-viewport sizing when the findings drawer is wired; verify no desktop page scroll with the drawer open and closed. Long-value browser fixture passes at 1440×900; final model-scale measurements remain in slice 5.
- [x] Render compact per-region provenance summaries with full disclosures, retained-result labels, requested/reported state, and service-versus-CLI failure distinctions.
- [x] Render compact one-line desktop proposition rows with exact metadata disclosures and freshness-derived text attention marks.
- [x] Wire list type/attention toggles and summary controls without reads. Graph membership wiring remains in slices 3 and 4.
- [x] Separate definition, links, and graph rendering; retain literal content, metadata, source-status facts, and history.
- [x] Add compact relationship rows with exact node-owned facts in disclosures and separately attributed graph titles; verify unavailable states, recovery, keyboard evidence controls, and narrow reachability.
- [x] Complete compact link rows with direction, kind, exact pin information, attributed endpoint titles, attention-first groups, status text, and Inspect evidence controls. Exact pins remain in disclosures.
- [x] Place existing evidence in the center definition slot; preserve occurrence choice and agreement, and implement focus entry and Close restoration to a visible opener or region.
- [x] Add pure Needs attention drawer groups with separate unknown rows, exact freshness facts, unavailable-versus-empty state, and explicitly retained groups; test without mocks. UI consumption remains in the drawer slice.
- [x] Render attention and unknown groups with exact freshness facts, separate provenance, navigation, and unavailable/retained states; verify with the real DOM. Drawer placement remains open.
- [x] Place findings in a native closed drawer with a visible attention summary; verify keyboard opening and evidence Close reopening the drawer.
- [x] Add keyboard-operable Needs attention, Structural, and Freshness tabs with separate observations, category counts, and category-filter persistence.
- [x] Add freshness-only findings summary inputs and visible summary; verify unavailable and retained counts, ambiguity, and recovery without new reads. Place this summary in the closed drawer in the drawer slice.
- [x] Wire status-all annotations and the closed-drawer attention summary to regional changes, including stale/failure changes that retain the same successful result object.
- [x] Repair compact-disclosure assertions in browser app, empty, history, and observation flows; retain separate failure/result metadata checks. Update hostile-content control checks to permit only the four read-only filter checkboxes. Seven focused browser flows pass.
- [x] Repair the failure/recovery scenario assertions for compact disclosures, unchanged retained metadata, and collapsed failure visibility. All 19 failure/recovery tests pass, including timeout cases.
- [x] Recheck freshness and read ordering without weakening behavior checks: 3 freshness/evidence flows and 21 ordering tests pass.
- [x] Repeat the full viewer run to identify any remaining regressions from the earlier 73 failures; repair keyboard relationship selectors. All 144 viewer Python tests and 96 Node tests pass. Final post-layout verification remains in slice 5.
- [x] Update renderer, facets, findings, evidence, and layout assertions; retain behavior checks and run tests. Five focused real-browser checks pass after drawer/tab integration; full regression remains in slice 5.

## 3. Interactive neighborhood

- [x] Add pure per-side neighborhood ordering, type exclusions, attention-safe bundling above 6, expansion, and two-column wrapping above 8 displayed nodes.
- [x] Test boundary counts 6/7 and 8/9, separate side/kind expansion, unknown status, parallel edges, cycles, and a hidden selected type.
- [x] Add and verify the neighborhood layout renderer with endpoint and bundle controls, fixed slots, directed text arrows, unknown counts, and separate annotation disclosures. Application consumption remains unchecked below.
- [x] Align the standalone renderer with native endpoint links and stable endpoint/bundle identities; verify local navigation and focus in Chromium. Application focus restoration remains in the wiring slice.
- [x] Preserve endpoint and bundle focus by stable graph-control identity across render replacement; verify changed labels, order, counts, and removed-control fallback in Chromium. Integrated graph wiring remains below.
- [x] Verify packaged neighborhood CSS in real Chromium: fixed node widths, non-overlapping compact columns, focus-visible full titles, and local scrolling at narrow pane widths. Application integration remains below.
- [x] Render selectable neighborhood endpoints with accessible names, fixed readable node sizes, focus-visible titles, and source-to-target arrows. Standalone style checks and integrated pointer/keyboard flows pass.
- [x] Wire graph selection and bundle activation for pointer and keyboard; preserve complete links-pane navigation and show hidden counts and status legend. The legend uses the same dashed, dotted, and solid styles as graph rows; renderer and layout checks pass.
- [x] Recompute neighborhood type annotations, membership, counts, and bundle inputs on graph-region state changes (not only successful-result replacement), node replacement, and type toggles; show unavailable-type causes and separate graph/node provenance without new reads.
- [x] Replace obsolete non-interactive/hidden-diagram test assertions with an integrated neighborhood smoke scenario; retain directed-edge, parallel-edge, and read-order checks. Existing keyboard flows retain Back coverage.
- [x] Extend existing real-browser flows for keyboard endpoint activation and type-toggle counts, including hidden selected type and restored parallel edges.
- [x] Add integrated bundle keyboard activation coverage: Space/Enter expansion, complete links, unchanged selection/observations, no API reads, and reset after navigation. Fix the neighborhood focus fallback with `tabindex="-1"`.
- [x] Repair the legacy SVG center assertions in `test_systura_viewer_browser_evidence_pending_app.py`; preserve identity, revision, lifecycle, and pending behavior coverage. The standalone `renderDetail` SVG checks in observations still exercise a supported default renderer, not the app.

## 4. Overview modes and width

- [x] Compute active refinement roots and cycle-safe scopes from the full graph; count unique refining requirements, unique incoming-link sources, and separately attributed attention links.
- [x] Test root detection before filtering, transitive deduplication, multiple parents, cycles, and unavailable attention without invented counts.
- [x] Add pure entity-grouped card inputs using list membership, full-model scope counts, stable ordering, hidden counts, and distinct empty states; verify combined filters and input-order independence without mocks.
- [x] Render standalone entity-grouped top-level cards with full-scope counts, hidden roots, literal labels, native links, distinct empty states, and separate freshness annotations; verify in real Chromium.
- [x] Wire top-level cards to the existing selection action and neighborhood mode, with separate regional graph provenance and a no-result message. Working/HEAD navigation and filter smoke checks pass.
- [x] Extend the existing empty-model smoke for both overview modes during initial loading, successful empty reads, search, and refresh; preserve observation and selection checks.
- [x] Extend overview smoke coverage for retained-stale failed graph states and explicit recovery in both modes; preserve exact graph metadata and selection.
- [x] Implement fixed map coordinates with stable entity ordering, numeric refinement levels, ID order, deterministic multiple-parent handling, and a bounded cycle fallback.
- [x] Test stable coordinates across input order and filter membership; include retired and cyclic nodes. Selection and width are not coordinate inputs. Integrated rendering and width checks remain below.
- [x] Add pure map display inputs for filtered nodes, visible-endpoint edges, selection highlights, full-model outgoing attention, hidden counts, and empty states; verify stable coordinates and failed freshness without mocks.
- [x] Render standalone fixed-position map nodes with native links, selection marks, focus-visible titles, outgoing-attention accessible names, hidden counts, and empty states; verify literal values and unchanged filtered coordinates in real Chromium.
- [x] Render standalone map edges with direction, selection emphasis, status styles/text, and separate freshness disclosures; verify hidden endpoints, parallel kinds, and self-loops in Chromium.
- [x] Wire the model-map renderer and third mode option; verify Working/HEAD pointer selection, native focus, selection highlighting, filter-stable coordinates, definition updates, and unchanged graph observations in the existing smoke flow.
- [x] Render map nodes and visible-endpoint edges with selection highlighting, status styles/text, outgoing-attention accessible names, hidden counts, and keyboard selection that stays in map mode. Existing renderer/pointer checks and native keyboard smoke pass.
- [x] Wire the mode switch without selection or read changes; render explicit empty, loading, stale, and failed graph states. Existing empty/loading and retained-failure/recovery smoke checks pass.
- [x] Implement Widen graph and labeled restore rails with selection and focus retention; keep the definition below the graph and all narrow-width actions reachable. Real-browser layout and map checks pass, including evidence Close.
- [x] Verify native keyboard activation of Widen graph and both restore rails in the existing keyboard smoke flow. Enter/Space, accessible rail names, focus restoration, selection, map positions, and observations pass.
- [x] Extend one overview smoke flow to cover modes, filters, card/map selection, and widening; retain existing read-order checks. Map coordinates and selection survive width changes.

## 5. Final verification and handoff

- [x] Run `node --test viewer/tests/*.test.mjs`; resolve regressions without deleting behavior coverage. All 113 tests pass.
- [x] Run `python3 -m unittest discover -s tests -p 'test_systura*.py'` in the foreground; retain direct repository-preservation, revision-identity, hostile-content, and HTTP/write-safety evidence. All 408 tests pass after two test repairs; see slice 5a notes.
- [x] Check the product at 1440×900: no page scroll, full-width bars, single-line rows, independent pane scrolling, graph plus definition, open/closed drawer, large neighborhood, and widened map; record measurements.
- [x] Extend the existing long-value layout smoke to all three modes, native links, restore rails, and desktop/narrow resize selection retention. Fix top-level link wrapping; real Chromium and 113 Node tests pass. This is fixture evidence, not final model-scale measurement.
- [x] Check the product at 320 px with long values, disclosures, history, evidence, each graph mode, and restore rails; verify every action and complete value stays reachable and record limits.
- [x] Run a keyboard pass over new controls, graph nodes, bundles, tabs, and evidence Close; check visible focus, meaningful names, non-spatial access, and selection retention on resize. Four real-Chromium keyboard flows pass; the exploration flow now checks map selection, positions, observations, rails, and keyboard reachability across 320/1440 px resize. This is automated smoke evidence, not manual inspection.
- [x] Record pure, smoke, manual, skipped, and failed acceptance checks in `implementation.md` under VIEW-D21.
- [x] Update `viewer/README.md` for B2 navigation, modes, filters, attention provenance, widening, narrow use, and evidence placement; remove the obsolete whole-model-layout exclusion and update only verified evidence claims.
- [x] Reconcile all seven project decisions with the implementation; update task-local choices separately and identify any new component entities for Systura. See the implementation reconciliation in `project-decisions.md`: all choices retained, task-local choices unchanged, no new component entity introduced. Systura recording remains open.
- [x] Discover current Systura indexes and recording/revision rules; record the seven choices or existing equivalents, explicitly revise/replace VIEW-D18's interaction and fixed-layout clauses for decision 2 and record decision 5's whole-model choice, while retaining its model-summary choice.
- [x] Validate Systura definitions, indexes, and candidate relationships; leave reviewable links unassessed without invented pins, and record resulting IDs/paths and pending-state limits in `project-decisions.md`.
- [x] Update `mementum/state.md` only for a feature shift; otherwise record why task notes suffice.
- [x] Review the diff against acceptance; commit changes and report limits without conformance or approval claims.

## Implementation-review follow-up — 2026-11-18

- [x] Prevent long model-map IDs from overlapping adjacent nodes. In
  `viewer/viewer.css`, `.model-map-node` has a minimum height but no height bound,
  while `modelMapLayout` in `viewer/presentation.mjs` spaces rows by 100 px.
  A real-Chromium check with five requirement roots in one entity, IDs
  `A` repeated 121 times followed by `B`, `C`, `D`, and `E`, measured the first
  node at 176.78 px high: it overlaps `E` in the next row before hover or focus.
  Keep fixed coordinates and full accessible identities, but bound the normal
  node label and make the complete value reachable without obscuring navigation.
  Extend the existing renderer check with adjacent long-ID nodes; verify pointer
  and keyboard access at desktop and narrow widths. The existing layout test
  checks page bounds, not map-node overlap. Review verification otherwise passed:
  113 Node tests and six Chromium renderer, layout, and keyboard tests; the full
  Python regression was not repeated.

- [x] Reconcile the viewer documentation with the completed handoff.
  `viewer/README.md` still says final model-scale measurements and the final
  keyboard review remain open, although implementation slices 5d and 5f record
  them. `ramora/systura-viewer.md` still says whole-model spatial graph layout is
  not implemented. Update these statements and the task entry in
  `munera/plan.md`, which still recommends plan review or implementation. Preserve
  the recorded verification limits and distinguish these new review follow-ups
  from the completed implementation work.

## Implementation-review follow-up 2 — 2026-11-18

- [ ] Prune the accreted progress log from the `design.md` Intent status. The
  paragraph after "Status: **design stable.**" is about 1,000 words of
  per-slice progress ("now implemented", "now pass", test counts). It repeats
  `implementation.md` and `steps.md`, and it makes the design hard to scan.
  Under Munera, `design.md` states what and why and stabilises early; progress
  belongs in `steps.md` and `implementation.md`. Replace the paragraph with a
  short status: B2 selected, scope includes the three graph modes, and
  implementation evidence and limits are in `implementation.md`. Keep the
  design body (problem, context, scope, constraints, modes, rule, acceptance)
  unchanged. Review verification otherwise passed: 113 Node tests and all 408
  Python tests (the 4 launcher tests pass only in the foreground, as slice 5a
  records).

## Implementation-review follow-up 5 — 2026-11-18

- [x] Prune the accreted progress log from the `plan.md` Approach section. The
  paragraph that starts "Slice 1 pure inputs and the assertion inventory are
  complete" is about 1,200 words of per-slice progress. It repeats
  `implementation.md`, and it contradicts itself with stale claims: "final
  model-scale checks remain open", "Drawer/tab and rail visibility restoration
  must stay integrated with evidence Close when those controls are added",
  "the full viewer run now passes (144 Python tests and 96 Node tests)", and
  "Graph UI wiring and bundle counts remain in slice 3". Under Munera,
  `plan.md` states how and changes only when the approach changes. Replace the
  paragraph with one sentence that points to `steps.md` and `implementation.md`
  for progress and evidence. Keep the approach, presentation choices, attention
  classification, and endpoint-type rules unchanged. This is a separate step
  from the `design.md` status step; a pass that is allowed to edit task design
  files can do both. Review verification otherwise passed: 113 Node tests.

## Test review follow-up — 2026-11-18

- [x] Remove the legacy SVG neighborhood path that only tests use. The only
  production caller, `viewer/app.mjs`, calls `renderDetail` with
  `graphContainer: null`. Thus `renderNeighborhood` in `viewer/render.mjs`, the
  `graphContainer` default and `overviewSemantics` option of `renderDetail`, and
  `neighborhood` in `viewer/presentation.mjs` run only in
  `tests/test_systura_viewer_browser_observations.py` (`.neighborhood svg`,
  about lines 204–290 and 445–454) and `viewer/tests/render.html` (about line 90).
  This is a test-only production path, and those tests cover code the product
  does not run. Remove the legacy path and its tests. Before removal, keep any
  center-intent diagnostic (stale or unsupported intent) that the app still needs
  by asserting it against `renderNeighborhoodLayout` or the app. Keep the
  separate links and definition destinations that the app uses. Run the Node
  tests, the renderer check, and the observation tests.

- [x] Replace the inline-style assertion in `viewer/tests/render.html` (about
  line 231) that requires `style.gridTemplateColumns` to equal
  `repeat(1, 12rem)` and `repeat(2, 12rem)`. It fixes the CSS mechanism and the
  exact width, not the behavior. Assert the observable result instead: one slot
  column at 8 or fewer nodes and two columns above 8, from the slot positions, without
  label shrinkage. The geometry checks at about lines 252–255 already measure
  width and overlap.

## Test review follow-up 2 — 2026-11-18

- [x] Remove the test-only shared destination of `renderDetail` in
  `viewer/render.mjs`. This task added `linksContainer = container`. The only
  production caller, `viewer/app.mjs`, always passes a separate `#relationships`
  container. Only tests use the default: `viewer/tests/render.html` (about
  line 64) and `tests/test_systura_viewer_browser_observations.py` (about lines
  204–416). Thus the same-container path and the `linksContainer !== container`
  guard run only in tests. Make the links destination explicit, and remove the
  default and the guard. Change those tests to pass a separate links container
  and to read relationship rows from it. Keep their detail, emphasis, fallback,
  membership, and navigation assertions. Run the Node tests, the renderer check,
  and the observation tests.

- [x] Make `test_inspect_fixed_states_and_close` in
  `tests/test_systura_viewer_browser_evidence_app.py` reliable in the full
  viewer run. This task extended its flow (drawer/tab reveal, attention-ordered
  Close). The flow now takes about 20.5 s alone, and `completed.wait(20)` is the
  limit. Thus it timed out in the full run (review follow-up 7), and a passing
  run alone does not show that it is reliable. Split the flow into smaller
  browser tests, or set a completion limit with clear margin above the measured
  duration. Do not remove assertions. Then run the full viewer suite and record
  a clean result.

## Test review follow-up 3 — 2026-11-18

- [x] Remove the test-only input paths that this task added to
  `viewer/presentation.mjs`. The only production caller, `viewer/app.mjs`,
  always passes an array for `filters.type`, a graph with `edges`, a type array
  to `neighborhoodLayout`, and its own `graphState`. Only tests use the other
  paths: the scalar `filters.type` branch of `listItems` (with its comment
  "Scalar values remain supported…") and `graph.edges ?? []` (commit 2c9452e),
  and the `types = null` and `state = graphViewState()` defaults of
  `neighborhoodLayout` and `neighborhoodMembership`. Remove these paths, and
  change the tests to pass the shapes that the app passes
  (`viewer/tests/presentation.test.mjs` about lines 15 and 58–75,
  `viewer/tests/neighborhood-layout.test.mjs`, `viewer/tests/endpoint-annotations.test.mjs`
  about line 38, `viewer/tests/model-map.test.mjs`, and the
  `neighborhoodLayout(...)` calls in `viewer/tests/render.html`). Keep every
  behavior assertion. Run the Node tests and the renderer check.

- [x] Replace the CSS-mechanism assertions in
  `tests/test_systura_viewer_browser_layout.py` with checks of the observable
  result. Line 79 requires `whiteSpace === 'nowrap'`; assert instead that a
  list row and a relationship row each use one line (for example, row height
  is about one line height with long values). Lines 98 and 120 require
  `overflowY === 'auto'`; assert instead that each pane and the open drawer
  accept their own scroll offset while the document does not scroll (slice 5f
  measured this, but the check is not in the suite). Lines 126–129 set
  `hidden` on the filter bar, which the product never hides; this checks a CSS
  rule, not a behavior. Remove it; the Widen graph checks already cover hidden
  panes. Keep the other layout assertions.

- [x] Make the model-map assertions independent of exact style values and the
  inline-style mechanism. `viewer/tests/render.html` requires opacity `'1'` and
  `'0.25'` (lines 340–341) and `strokeDasharray === '8px, 4px'` (line 373);
  assert instead that the selected links are more prominent than the other
  links, and that attention, unknown, and other links have different line
  styles. Lines 357, 361, and 414 and
  `tests/test_systura_viewer_browser_neighborhood.py` lines 126–142 compare
  `style.left`, `style.top`, `style.width`, or `style.cssText`. Compare
  rendered positions relative to the map canvas, and the canvas size
  (`getBoundingClientRect`), before and after the change. Keep the stability,
  filter, and selection checks.

## Test review follow-up 4 — 2026-11-18

- [x] Make the neighborhood legend checks in `viewer/tests/render.html` (about
  lines 218–223) independent of exact CSS values. They require
  `borderTopStyle` to equal `dashed`, `dotted`, and `solid`, and the
  unavailable-freshness row to be `dotted`. The design requires only line style
  and text, not specific styles (VIEW-R10, VIEW-R11). Assert the observable
  result instead: each legend entry has the same line style as a graph row of
  its group, and the three groups have different line styles. This is the
  neighborhood counterpart of the model-map step in test review 3. Keep the
  legend text assertions. Run the renderer check.

- [x] Make `viewer/tests/graph-state.test.mjs` independent of the internal
  representation of bundle expansion. It compares `state.expanded` to `[]`,
  checks `expanded.length === 2`, and compares `expanded` arrays across
  transitions (about lines 36–41, 51, and 56). A change from an array of keys to
  a different structure would fail with no change in behavior. Assert through
  `graphBundleExpanded` instead: which side/kind bundles are expanded after each
  transition (repeat expansion, both sides, same selection, new selection, mode
  change, waiting observation, and replacement observations). Keep every
  behavior assertion. Run the Node tests.

## Test review follow-up 5 — 2026-11-18

- [x] Make the map-position checks in `viewer/tests/keyboard.mjs` (about lines
  89, 106, and 116) independent of the inline-style mechanism. They compare
  `node.style.cssText` of each `#model-map a` before and after Widen graph,
  rail restore, and 320/1440 px resizing. A change from inline styles to CSS
  classes or SVG coordinates would fail with no change in behavior. Test review
  3 fixed the same pattern in `render.html` and the neighborhood test, but not
  here. Compare node positions relative to the map canvas
  (`getBoundingClientRect`) with the node text, as in those tests. Keep the
  selection, mode, focus, and observation assertions. Run the keyboard
  exploration flow.

## Test review follow-up 6 — 2026-11-18

- [x] Make `tests/test_systura_viewer_browser_neighborhood.py` (about lines
  49–52 and 122) independent of the encoding of the focus-restoration key.
  `identity`, `endpoint`, `label`, `forward`, and `mapNode` parse
  `dataset.graphControl` as JSON and read array positions (direction, source,
  kind, target; map ID at index 1). This key is an internal identity for
  `preserveRenderInteraction`, not observable output. A change to its format
  (for example, a different order or an opaque key) would fail the test with no
  change in behavior. Also, `forward` compares the visible arrow text with
  values from the same key, so it does not check direction independently. Read
  the side from the rendered side region, and the endpoint, kind, and direction
  from the accessible name or visible row text (for example, `R1 → D0`); find
  map nodes by accessible name or text. Keep the cycle, parallel-kind, type
  filter, card, map, and coordinate assertions. `render.html` compares the key
  only for equality across replacement; that use is correct. Run the
  neighborhood check.

- [x] Remove the residual exact-style assertion in `viewer/tests/render.html`
  (about line 377): "selected unknown edge is dotted" requires
  `strokeDasharray !== 'none'`. This forbids a solid line for unknown links,
  which the design does not require (VIEW-R10, VIEW-R11 require only line style
  and text). The later check that attention, unknown, and other links have
  three different line styles already covers the behavior. Keep the
  `data-attention === 'unknown'` check of the selected edge, and remove the
  dash requirement. Run the renderer check.

## Test review follow-up 7 — 2026-11-18

- [x] Make the visibility and focus checks independent of the CSS mechanism.
  `viewer/tests/render.html` (about lines 277, 279, 291, 388, and 451) and
  `tests/test_systura_viewer_browser_neighborhood.py` (about lines 85 and 108)
  use `getComputedStyle(...).display` to decide if a title, a full value, or the
  graph is visible. A change from `display: none` to `visibility`, clipping, or
  `hidden` would fail these tests with no change in behavior. Line 281 requires
  `outlineStyle !== 'none'` for visible focus; a focus ring made with
  `box-shadow` or a border would fail. Assert the observable result instead:
  visibility from `checkVisibility()` or a non-empty rendered box, and visible
  focus as a difference in the rendered focus indicator between the focused and
  the unfocused control. Keep the accessible-name, title-text, and reachability
  assertions. Run the renderer check and the neighborhood check.

- [x] Remove the exact layout constants from the tests. `viewer/tests/model-map.test.mjs`
  (about line 56) requires `items[4].y === items[0].y + 100`, and
  `viewer/tests/render.html` (about lines 261 and 285) requires node widths
  `>= 192` (12rem). The 100-unit row spacing, the four-slot row, and the 12rem
  width are plan choices, not design requirements; a change to them would fail
  the tests with no change in behavior. Assert the behavior instead: slots wrap
  to a new row below the first row, positions are unique and stable, and
  neighborhood node widths are the same in the wide and the 288 px container
  (no label shrinkage). Keep the level, order, wrap-boundary, and overlap
  assertions. Run the Node tests and the renderer check.

## Test review follow-up 8 — 2026-11-18

- [x] Remove the test-only output fields of the top-level and map inputs, and
  test through the functions that the app uses. `viewer/app.mjs` calls only
  `topLevelCards` and `modelMap`. `modelMap` replaces `layout.edges`, and the
  renderer reads only `x`/`y` of map items and the counts of cards. Thus these
  fields have only test readers: `edges: graph.edges` of `modelMapLayout`
  (`viewer/tests/model-map.test.mjs` line 23 also requires the same array
  object), `level` and `row` of map items (lines 20 and 54), and `scope` of
  `topLevelScopes` (`viewer/tests/top-level.test.mjs` line 21). Remove these
  fields, and do not export `topLevelScopes` or `modelMapLayout` only for tests.
  Assert the behavior through `topLevelCards` and `modelMap`: root identity,
  `descendantCount`, `sourceCount`, attention counts, and refinement order as
  relative `y` positions (a child below each of its parents; cycle members and
  roots on the first row). Also remove two checks that test nothing: the filter
  loop in `model-map.test.mjs` (lines 40–44) compares `modelMapLayout(graph)`
  with itself, because filters are not an input; and `top-level.test.mjs`
  line 24 filters scopes by a test-computed set. `modelMap` test 4 already
  checks filter-stable coordinates. Keep the cycle, diamond, multiple-parent,
  retired, missing-endpoint, input-order, wrap, and unavailable-attention
  assertions. Run the Node tests and the renderer check.

- [x] Make the visible-focus check in `viewer/tests/keyboard-bundles.mjs`
  (line 37) independent of the CSS mechanism. This task added the file; its
  `focus` helper requires `outlineStyle !== 'none'`, so a focus ring made with
  `box-shadow` or a border fails with no change in behavior. Test review 7
  fixed the same pattern in `render.html`. Keep `:focus-visible`, and compare
  the rendered focus indicator (outline, box shadow, border) of the control
  before and after focus, as `render.html` does. Run the bundle keyboard flow.

## Test review follow-up 9 — 2026-11-18

- [x] Do not export presentation helpers only for tests. Test review 8 applied
  this rule to `topLevelScopes` and `modelMapLayout`, but these exports of
  `viewer/presentation.mjs` that this task added still have only test readers
  (no other module imports them): `neighborhoodMembership`
  (`viewer/tests/endpoint-annotations.test.mjs`), `attentionSummary` and
  `outgoingAttention` (`viewer/tests/attention.test.mjs`), `graphBundleExpanded`
  (`viewer/tests/graph-state.test.mjs`), and `nodeTypes`
  (`neighborhood-layout.test.mjs`, `endpoint-annotations.test.mjs`,
  `render.html`; the app uses `initialFilters()`). A refactor of these internal
  helpers would fail tests with no change in behavior. Remove the exports and
  test through the functions that the app uses: membership counts and endpoint
  annotations through `neighborhoodLayout`; attention summaries and source
  retention through `topLevelCards`, `modelMap`, `findingsAttention`, and the
  `listItems` attention filter; bundle expansion through the bundle or endpoint
  nodes that `neighborhoodLayout` returns after each `graphViewTransition`
  (this replaces the test review 4 suggestion to use `graphBundleExpanded`);
  and the type list through `initialFilters().type`. Keep every behavior
  assertion (graph/node title separation, unavailable-graph causes, parallel
  rows, hidden center, pending categories, exact matching, unavailable counts,
  expansion reset on selection, mode, and observation changes). Run the Node
  tests and the renderer check.

- [x] Remove the test-only output fields of `neighborhoodLayout` in
  `viewer/presentation.mjs`. Each side spreads the membership fields `complete`
  and `items` and adds `rows`, and each bundle node carries `rows`.
  `renderNeighborhoodLayout` reads only `total`, `hidden`, `unknown`,
  `columns`, `compact`, and `nodes` (with bundle `count`, `kind`,
  `statusCounts`, and `unknownTypes`). Only tests read the other fields:
  `viewer/tests/neighborhood-layout.test.mjs` (about lines 30, 78, and 84) and
  `viewer/tests/endpoint-annotations.test.mjs` (`complete` and `items`). Remove
  these fields, and assert the same behavior through the rendered fields:
  `total` for complete rows, bundle `count`, `statusCounts`, and
  `unknownTypes` for bundle content, and the endpoint nodes after expansion for
  constituent rows (including the self-loop row). Run the Node tests and the
  renderer check.

## Test review follow-up 11 — 2026-11-18

- [x] Replace the tautological graph reachability check in the `fits` helper of
  `tests/test_systura_viewer_browser_layout.py` (about lines 66–72). For each
  control inside `.interactive-neighborhood` or `.model-map`, it asserts
  `graph.scrollWidth >= graph.clientWidth`, which is always true, and then
  skips the clipping check. Thus "graph controls reachable by local scrolling"
  passes if the graph region clips its controls (for example, `overflow:
  hidden`), and no 320 px check shows that a map or neighborhood control
  outside the pane can be reached. Assert the observable result instead: scroll
  each graph control into view within its graph region (for example,
  `scrollIntoView({block: 'nearest', inline: 'nearest'})`), then require that
  its box is inside the graph region box and the 320 px viewport. Keep the
  pane-bounds assertion and the other `fits` checks. Run the layout check.

## Test review follow-up 12 — 2026-11-18

- [x] Make the visible-focus check of the other three keyboard flows the same
  as `viewer/tests/keyboard-bundles.mjs`. The `focus` helpers of
  `viewer/tests/keyboard.mjs`, `keyboard-occurrences.mjs`, and
  `keyboard-structural.mjs` (about line 40, 37, and 40) still require
  `outlineStyle !== 'none'`. This task uses these helpers to assert visible
  focus on its new controls: graph mode, Widen graph, both restore rails, map
  and neighborhood links (`keyboard.mjs`), the findings drawer summary and tabs
  (`keyboard-structural.mjs`), and the moved relationship Inspect control
  (`keyboard-occurrences.mjs`). A focus ring made with `box-shadow` or a border
  fails these flows with no change in behavior, and the suite now has two
  focus assertion styles. Test reviews 7 and 8 fixed the same pattern in
  `render.html` and `keyboard-bundles.mjs`. Use the same rendered-indicator
  comparison (outline, box shadow, border, before and after focus, with
  `:focus-visible`); keep the reachability and `:focus-visible` assertions.
  Run the four keyboard flows.

## Test review follow-up 13 — 2026-11-18

- [x] Put the visible-focus check in one shared test module. Test review 12
  made the `focus` helpers the same, but there are now four copies of the
  25-line `indicator`/`record`/`focus` code, in `viewer/tests/keyboard.mjs`,
  `keyboard-bundles.mjs`, `keyboard-occurrences.mjs`, and
  `keyboard-structural.mjs` (about lines 37–62). `viewer/tests/render.html`
  (about line 28) has a fifth copy of the indicator. The fallback uses an
  unnamed Shift modifier (`key('Tab', 'Tab', 9, 8)`). A change to the focus
  rule must be made in five places, and the copies can become different again.
  This task added `keyboard-bundles.mjs` as a copy of the same DevTools harness
  (`evaluate`, `until`, `key`, `tab`, `enter`), so the first ~35 lines are also
  the same in all four flows. Move the indicator and the `focus` helper (and,
  if it is easy, the shared harness) to one module, for example
  `viewer/tests/keyboard-harness.mjs`, that the four flows import. Name the
  Shift modifier. Let `render.html` use the same indicator function. Keep
  every assertion and the failure message. Run the four keyboard flows and the
  renderer check.

## Documentation review follow-up — 2026-11-18

- [x] Update the verification statements after the test-review changes.
  `viewer/README.md` (Verification evidence), `ramora/systura-viewer.md`
  (Product scope), and the task entry in `munera/plan.md` say that only the
  map correction and documentation fixes followed the full regression, and the
  README says 113 Node tests. Test review follow-ups 7–18 later removed product
  code (the legacy SVG `renderNeighborhood` path and `.neighborhood svg` CSS,
  the `renderDetail` default links destination, test-only presentation exports)
  and changed many tests. `node --test viewer/tests/*.test.mjs` now runs 111
  tests. The last full viewer run (review follow-up 8) had 145 tests, with the
  4 launcher tests failing only because the run was in the background. State
  the current counts and that these later changes have focused checks only.
  `munera/plan.md` also still says "Next: review follow-up changes", with no
  reference to the open design-status step. Keep the existing limits.

- [x] Correct the decision references. `viewer/README.md` (last paragraph) and
  `ramora/systura-viewer.md` (Usage and evidence) say that VIEW-D13–VIEW-D20
  record the eight implemented choices. VIEW-D18 is retired and VIEW-D24
  replaces it; neither document names VIEW-D23–VIEW-D29, which
  `systura/systura-viewer/INDEX.md` lists for task 016. The first paragraph
  of `ramora/systura-viewer.md` still describes the retired VIEW-D18 overview
  ("a model summary and neighborhood diagram") and not the three graph modes.
  Name VIEW-D23–VIEW-D29, state that VIEW-D24 replaces retired VIEW-D18, and
  describe the current overview.

- [x] Document the bounded model-map labels in the Model map item of
  `viewer/README.md`. Review follow-up "map labels" changed map links to
  shortened labels with the full text available on focus or hover. The README
  describes full titles on focus or hover only for the neighborhood.

## Documentation review 2 follow-up — 2026-11-18

- [x] Correct the timing of the last full viewer run in `viewer/README.md`
  (Verification evidence, first paragraph). It says "The last full viewer run
  after these changes had 145 tests" and "The launcher tests pass in the
  foreground". That run was in review follow-up 8. Follow-ups 9–18 came later
  and changed product code (`presentation.mjs` exports, defaults, and the
  scalar `filters.type` branch; `app.mjs` use of `initialFilters`) and many
  tests. The foreground launcher pass is from slice 5a, before the test-review
  changes. State that the 145-test run followed review follow-up 8, that later
  follow-ups have focused checks only, and that the foreground launcher
  evidence is from slice 5a. `ramora/systura-viewer.md` (Product scope) does
  not say "after these changes"; keep its wording consistent with the README.

## Code-shaper review follow-up — 2026-11-18

- [x] Use one region-availability rule in `viewer/presentation.mjs`.
  `edgeAttention`, `endpointAnnotation`, and `findingsAttention` each have a
  copy of the same failure → waiting → loading → stale → not-loaded cascade.
  `showEvidence` in `viewer/app.mjs` has a fourth form (`current`). The copies
  can become different, and the cause text differs only by the read name
  ("Freshness read …", "Graph read …"). Add one pure function that returns the
  state and cause of a region (for example `regionAvailability(region, name)`),
  and use it in the three functions. Keep the current messages and states.
  Run the Node tests.

- [x] Keep model-map and neighborhood geometry in one place. The map node size
  is in three files with no link between them: `modelMapLayout` uses a 200 px
  slot, 100 px row, 840 px cluster step, and 820 px cluster width;
  `renderModelMap` uses `from.x + 180` and `y + 20` as edge anchors; and
  `viewer/viewer.css` sets `.model-map-node` to 180 × 80 px and
  `.model-map-canvas h3` to 820 px. The neighborhood slot width `12rem` is in
  `renderNeighborhoodLayout` (`gridTemplateColumns`) and in the CSS. A change
  to one value moves edge anchors off the nodes or makes nodes overlap. Name
  the map constants once in `presentation.mjs`, return node and cluster size
  and edge anchor points in the `modelMap` output, and let the renderer set the
  node size from it (or let the CSS own the value and remove the copy from the
  renderer). Use one source for the slot width. Keep fixed coordinates. Run
  the Node tests and the renderer and layout checks.

- [x] Stop treating the type filter as a select facet. `facetNames` includes
  `type`, so `listItems` computes `facets.type` with an `Array.isArray` branch
  for `absent`, and `renderFilters` then skips it with
  `name === 'type' && Array.isArray(facet.selected)`. The computed values are
  never used, and `absent` is true when the model has no node of a selected
  type (for example, no qualities). `filters.type` is always an array. Keep
  `facets` for `entity` and `lifecycle` only, remove both `Array.isArray`
  checks, and report the type hidden count directly. Keep the hidden counts,
  the summary type control, and Clear filters. Run the Node tests and the
  renderer check.

- [x] Simplify the per-side work of `neighborhoodLayout`. The inner `side`
  function orders rows, groups eligible kinds, builds bundles with status
  counts, and places slots in one 40-line block. The thresholds `6` and `8`
  are unnamed literals. `renderRelationshipAttention` in `viewer/render.mjs`
  has a copy of the same attention order (rank, kind, endpoint) and calls
  `edgeAttention`, so presentation logic is in the renderer. Name the two
  thresholds, extract the bundle step into a pure function, and export one
  attention-order comparator (or a pure ordered-groups function) that both the
  layout and the links pane use. Keep the bundle, wrap, and order behavior.
  Run the Node tests and the renderer check.

- [x] Split the graph-area code of `viewer/app.mjs`. `showNeighborhood` sets the
  mode visibility and renders the top-level cards, the model map, and the
  neighborhood. `listItems` is computed again in `showList`, `showMembership`,
  and both overview branches, and the same dependency list
  (`byId('search').value, ...Object.values(filters), region('freshness')`) is
  written three times. The selection has two owners: the module `selected` and
  `graphState.selected`, which `showNeighborhood` copies with a `select`
  transition on each render. The top-level handler dispatches `select` and
  then `select(id)` dispatches it again. The `update` key also reads the
  internal `graphState.expanded`. Use one function for the current list input,
  one render function for each mode, and one selection owner (dispatch the
  graph `select` transition only from `select` and Back). Keep the read order,
  focus, and mode behavior. Run the Node tests and the keyboard and
  neighborhood checks.

- [x] Use one builder for graph links in `viewer/render.mjs`. The neighborhood
  endpoint, the top-level card, and the map node each create an `a` with
  `href = '#neighborhood'`, `dataset.graphControl`, a click handler that calls
  `preventDefault` and `select`, and an `aria-label`. Extract one helper (for
  example `graphLink(document, text, identity, id, label, select)`), so the
  local-fragment rule and focus identity are in one place. Keep the
  accessible names and focus restoration. Run the renderer and keyboard checks.

## Code-shaper review 2 follow-up — 2026-11-18

- [x] Use one retained-classification rule and one attention order in
  `findingsAttention` (`viewer/presentation.mjs`). `edgeAttention` already
  returns `retained` (the matched classification, marked stale) when the
  freshness region is unavailable. `findingsAttention` does not use it: it
  makes a second summary from a forged region
  (`{...region, phase: 'idle', stale: false, failure: null}`) to bypass
  `regionAvailability`. Its group sort (rank, kind, source, target) is also a
  second copy of the attention order in `orderByAttention` (rank, kind,
  endpoint). Build the retained counts and groups from `item.retained` of one
  `attentionSummary`, and share one comparator with `orderByAttention` (for
  example, rank and kind, then a caller-supplied tie key). Keep the messages,
  the unavailable-versus-empty distinction, and the ambiguous-entry rows. Run
  the Node tests.

- [x] Remove the unused and test-only output fields of the graph inputs.
  `modelMap` edges carry `from` and `to`, but `renderModelMap` reads only
  `start`, `end`, `selected`, and `attention`, and no test reads them.
  `attentionSummary` returns `complete` and `other`; only
  `viewer/tests/attention.test.mjs` (lines 61 and 81) and
  `viewer/tests/model-map.test.mjs` (line 92) read them. Test reviews 8 and 9
  removed the same pattern. Remove these fields, and assert the same behavior
  through `unknown` and the rendered counts. Run the Node tests and the
  renderer check.

- [x] Rename `parents` in `topLevelScopes` (`viewer/presentation.mjs`). It is
  the set of `refines` sources, that is, nodes that have a parent. In
  `refinementLevels`, `parents` is a map from each node to its parents. The same
  name has two opposite meanings in adjacent functions. Use a name such as
  `refining` (or `hasParent`). Run the Node tests.

- [x] Remove the repeated work in `show()` (`viewer/app.mjs`). It computes
  `findingsAttention(freshness)` twice (summary text and drawer content), and
  it calls `showGraph()` directly after `showList()`, which already calls
  `showGraph()`; `showMembership()` also runs twice when the graph and the node
  change together. Compute the findings input once, and call each graph-area
  render once for each change. Keep the read order and the render keys. Run the
  Node tests and the keyboard and neighborhood checks.

- [x] Update the verification counts after code-shaper follow-up 21.
  `viewer/README.md` (Verification evidence), `ramora/systura-viewer.md`
  (Product scope), and the task entry in `munera/plan.md` still say 111 Node
  tests and that the last full viewer run followed review follow-up 8.
  Follow-up 21 changed product code, added tests (114 Node tests now pass), and
  ran the full viewer suite in the foreground (145 Python tests, including the
  4 launcher tests). State these results; keep the existing limits.

## Code-shaper review 3 follow-up — 2026-11-18

- [x] Do not change graph state in a render function. `showGraph` in
  `viewer/app.mjs` starts with a `graphViewTransition` `observations` action,
  so a render call can reset bundle expansion. `showList` (filter controls) and
  the graph-mode handler also call `showGraph`, but only a driver change can
  change the graph or node observation. Apply the `observations` transition
  once in `show()` before the graph-area renders, and let `showGraph` only set
  mode visibility and render. Keep the expansion reset rules and the render
  keys. Run the Node tests and the keyboard bundle and neighborhood checks.

- [x] Use one shape for the freshness and graph annotation disclosures.
  `renderNeighborhoodLayout` shows `fields({graph: annotation, freshness:
  attention})`, and `renderModelMap` shows `fields({graph: edge, freshness:
  attention})`. These dump the complete internal objects, including the sort
  and bundle fields `rank`, `bundleEligible`, and `group`, and the nested
  `state` copy of `endpointAnnotation`. `renderTopLevelCards` selects
  `{observation, status, retained}`, and `renderRelationshipAttention` writes
  observation, CLI status, and retained annotation as text. Thus the same
  annotation has three forms, and internal fields become visible output. Add
  one function (for example `freshnessFacts(attention)`) that returns the
  displayed facts (message, observation, CLI status, retained classification),
  and use it in the four renderers. Do the same for the graph annotation
  (title, type, observation, cause). Keep the separate graph and freshness
  provenance. Run the renderer check and the neighborhood check.

- [x] Give the links-pane annotations one render boundary. `show()` calls
  `renderRelationshipTitles` and `renderRelationshipAttention` on every driver
  change, with no input key, and `showMembership` is a third separate writer
  to `#relationships`. The other regions use `update` with their inputs. Thus
  each read change recomputes `orderByAttention` and moves the link rows,
  although the node, graph, and freshness inputs did not change. Add one
  function (for example `showLinks()`) that applies membership, titles, and
  attention after the detail render, keyed on the detail node, the graph
  region, the freshness region, and the list input. Keep the row order, open
  disclosures, and focus. Run the Node tests, the renderer check, and the
  keyboard occurrences flow.

- [x] Remove the unused and test-only output fields that remain.
  `modelMapLayout` gives each cluster `y: 0`, which never changes, and
  `height`, which no renderer or test reads; `renderModelMap` sets the heading
  top from the constant. `findingsAttention` returns `current`, `retained`,
  and `state`, but `renderFindingsAttention` reads only `message`,
  `observation`, `groups`, and `retainedGroups`; only
  `viewer/tests/attention.test.mjs` (about lines 81–99 and 142) reads the
  other fields. Code-shaper review 2 and test reviews 8 and 9 removed the same
  pattern. Remove these fields, and assert the same behavior through `groups`,
  `retainedGroups`, and `message`. Run the Node tests and the renderer check.

## Code-shaper review 4 follow-up — 2026-11-18

- [x] Use one source for outgoing attention. `listItems` returns `attention`
  from `outgoingAttention(graph, freshnessRegion)`, and `renderList` reads it.
  `modelMap` in `viewer/presentation.mjs` calls `outgoingAttention` again with
  the same graph and freshness region, although the app passes it the same
  `listed` input. Thus the map and the list compute the same value twice, and
  the two copies can become different. Let `modelMap` use `listed.attention`
  (or let one function supply it to both). Keep the counts before filtering.
  Run the Node tests and the renderer check.

- [x] Use one text form for attention counts. The same "N need attention;
  M unknown" text is written four times: `counts` in `findingsAttention`
  (`viewer/presentation.mjs`), and in `renderList` ("Outgoing links: …
  (freshness observation)"), `renderTopLevelCards` ("Incoming scope links: …"),
  and `renderModelMap` ("… outgoing links need attention; … unknown") in
  `viewer/render.mjs`. Add one pure function that returns the count text of an
  attention summary, and use it in the four places with their own prefixes.
  Keep the visible and accessible texts. Run the Node tests, the renderer
  check, and the keyboard flows that read these names.

- [x] Use one change-detection idiom in `show()` (`viewer/app.mjs`). This task
  added `shownListFreshness` and the `listChanged` guard around
  `showListPane`, and `shownGraph` controls both that guard and the summary
  render. `currentList` already keys the list input, and `update`/`changed`
  key the other regions. Also, `findingsAttention(freshness)` and the summary
  text run on every driver change, outside the `[freshness]` key. Key
  `renderFilters` and the findings attention input with `changed` on their
  inputs, call `showListPane` without the guard, and remove
  `shownListFreshness`. Keep the read order and the control state. Run the
  Node tests and the keyboard, layout, and findings-freshness checks.

- [x] Give `edgeAttention` one result shape. The non-reviewable branch returns
  no `retained` field, while the reviewable branch returns `retained` (null or
  a classification), so `freshnessFacts` depends on `undefined` handling.
  `bundleRows` reads `item.attention.entry.status` for every bundle-eligible
  reviewable row; this is safe only because `attentionValue` is the only
  eligible reviewable source, which is not visible at the call. Return
  `retained: null` for non-reviewable edges, and give the classification its
  status for counts (for example a `status` field: CLI status or
  `not-reviewable`), so `bundleRows` does not read `entry`. Keep the bundle
  status counts. Run the Node tests and the renderer check.

## Code-shaper review 5 follow-up — 2026-11-18

- [x] Use the `status` field of `edgeAttention` in `freshnessFacts`
  (`viewer/presentation.mjs`). Review follow-up 24 added `status` as the one
  count key, but `freshnessFacts` derives `'CLI status'` again from
  `attention.entry?.status ?? 'unavailable'`. Thus the two rules give different
  values for a non-reviewable edge: `status` is `not-reviewable`, and the
  disclosure shows `CLI status: unavailable`, which states that a read is
  missing when no freshness stream exists. Read `attention.status` in
  `freshnessFacts`, and add a Node check for the non-reviewable disclosure
  value. Run the Node tests and the renderer check.

- [x] Give `modelMap` one freshness source. Node marks come from
  `listed.attention`, which `listItems` computed with its freshness region,
  but edge attention uses the separate `freshnessRegion` argument. The two must
  be the same region, and only the caller enforces this; review follow-up 24
  had to change each test to pass the region twice. Let `listItems` return the
  freshness region that it used (or let `modelMap` take its edge attention from
  the same source), and remove the separate `freshnessRegion` argument of
  `modelMap`. Keep the counts before filtering and the separate edge freshness
  facts. Run the Node tests, the renderer check, and the keyboard exploration
  flow.

## Code-shaper review 6 follow-up — 2026-11-18

- [x] Give `topLevelCards` one freshness source, as review follow-up 25 did for
  `modelMap`. `topLevelCards(graph, listed, freshnessRegion)` in
  `viewer/presentation.mjs` still takes a separate freshness region for scope
  attention, although `listed.freshness` now carries the region that the list
  used. The two graph-area inputs now have different argument shapes, and the
  tests show the split: `viewer/tests/top-level.test.mjs` (`cardsOf`, line 17)
  and `viewer/tests/render.html` (about lines 341 and 360) build the list with
  a null region and pass a different region to `topLevelCards`. Use
  `listed.freshness` in `topLevelScopes`, remove the `freshnessRegion` argument,
  and change `showTopLevel` in `viewer/app.mjs` and the tests to pass the region
  once through `listItems`. Keep the full-model scope counts and the
  unavailable-attention assertions. Run the Node tests and the renderer check.

- [x] Remove the second writer of `#neighborhood` in `show()`
  (`viewer/app.mjs`). When the detail node becomes unavailable, `show()` clears
  `['detail', 'relationships', 'neighborhood']`, but `showNeighborhood` owns
  that region: its `update` key includes the node, and it already calls
  `replaceChildren()` when there is no node. Review follow-up 23 gave the links
  pane one render boundary for the same reason. Remove `'neighborhood'` from
  that list so that only `showNeighborhood` writes the region. Run the Node
  tests and the neighborhood and empty-model checks.

## Code-shaper review 7 follow-up — 2026-11-18

- [x] Remove the unused `columns` field of `neighborhoodLayout`
  (`viewer/presentation.mjs`, about line 524). Each side returns both
  `compact` and `columns: compact ? 2 : 1`, but `renderNeighborhoodLayout`
  reads only `compact` and the `column`/`row` of each node, and no test reads
  `columns` (`viewer/tests/render.html` line 264 measures its own rendered
  column count). Thus the same fact has two forms, and one has no reader.
  Code-shaper reviews 2 and 3 and test reviews 8 and 9 removed the same
  pattern. Remove `columns`. Run the Node tests and the renderer check.

- [x] Use one legend for the graph line styles in `viewer/render.mjs`.
  `renderNeighborhoodLayout` writes the line-style meanings as legend items
  ("Dashed: needs attention — …", "Dotted: unknown — …", "Solid: other — …"),
  and `renderModelMap` writes them again as a sentence ("dashed means
  attention, dotted means unknown, solid means other"). The two texts give the
  same group-to-line-style rule, and `viewer/viewer.css` sets the styles for
  each `data-attention` group. A change to one text or style can make the
  modes disagree. Define the groups, line names, and meanings once (for
  example, a constant list of `[group, line, meaning]`) and use it for both
  legends; keep the `data-attention` values that the CSS and tests use, and
  the full neighborhood meanings. Run the renderer check and the neighborhood
  check.

## Code-shaper review 8 follow-up — 2026-11-18

- [x] Use one label table for the attention groups in `viewer/render.mjs`.
  `renderRelationshipAttention` (about line 318) writes the headings from a
  local list (`attention` → "Needs attention", `unknown` → "Unknown", `other`
  → "Other"). `renderFindingsAttention` (about line 481) writes them again with
  `group === 'attention' ? 'Needs attention' : 'Unknown'`. `graphLineStyles`
  states the same group names a third time in its meanings. Review follow-up
  27 gave the line styles one source, but the group labels still have three.
  Define the group-to-label rule once (for example, add the label to
  `graphLineStyles`, or add one `attentionGroupLabels` map) and use it in the
  three places. Keep the visible texts that `viewer/tests/render.html` checks
  ("Needs attention: 1", "Retained stale — Needs attention: 1"). Run the
  renderer check and the keyboard occurrences flow.

- [x] Do not show the internal `statusCounts` object as JSON text.
  `renderNeighborhoodLayout` writes `Status counts:
  ${JSON.stringify(item.statusCounts)}` for each bundle (about line 394), so
  the user sees `{"fresh":7,"pending":1}`. Review follow-up 23 removed the same
  pattern for annotation disclosures (`freshnessFacts`, `graphFacts`). Write the
  counts as text (for example "fresh: 7; pending: 1", in a stable order) or
  with `fields`. Keep every status key and count. Add a renderer check for the
  bundle count text. Run the renderer check and the neighborhood check.

- [x] Remove the dead `.explorer` column rules in `viewer/viewer.css`. This
  task added `@media (max-width: 79.99rem) { .explorer {
  grid-template-columns: minmax(0, 1fr); } }` and the three-column rule for
  `min-width: 80rem`. Together they cover every width, so the base
  `grid-template-columns: minmax(15rem, 1fr) minmax(0, 2fr)` (line 5) and the
  `@media (max-width: 45rem)` `.explorer` rule (line 12) never apply. Thus three
  rules state the narrow layout, and a reader cannot see which one is active.
  Keep one narrow rule (in the base `.explorer` rule) and the desktop rule.
  Also merge the two adjacent `.interactive-neighborhood` rules. Run the layout
  check at 320 px and 1440 px.

## Code-shaper review 9 follow-up — 2026-11-18

- [x] Compute outgoing attention once for each graph and freshness read, not
  for each list change. `listItems` (`viewer/presentation.mjs`) calls
  `outgoingAttention(graph, freshnessRegion)` on every call, and
  `currentList` in `viewer/app.mjs` calls `listItems` on each search keystroke
  and filter change. The value does not depend on search or filters, and
  `outgoingAttention` filters all graph edges once for each node (nodes ×
  edges work). Thus `listItems` filters the list and also builds a
  filter-independent annotation. Compute the attention in a separate step keyed
  on the graph and freshness region (group edges by source once), and let
  `listItems` receive it and return it in `listed.attention` with
  `listed.freshness`, so the list, the map, and the top-level cards keep one
  source. Keep the counts before filtering and the attention filter. Run the
  Node tests and the renderer check.

- [x] State the desktop breakpoint and the single-line row rule once in
  `viewer/viewer.css`. This task added four `@media (min-width: 80rem)` blocks
  (lines 51, 61, 87, and 138) and two complementary `@media (max-width:
  79.99rem)` blocks (lines 56 and 91). The list row and the relationship row
  have parallel copies of the same rule: flex line, `nowrap` with
  `width: max-content` on desktop, and `flex-wrap: wrap` below the breakpoint.
  A breakpoint change must be made in six places, and the two `max-width`
  blocks repeat the narrow default, as the dead `.explorer` rules did (review
  follow-up 28). Put the wrap behavior in the base rules, keep one
  `min-width: 80rem` block for the desktop layout and the single-line rows,
  and give `.proposition-line` and `.relationship-line` one shared rule. Run
  the layout check at 320 px and 1440 px.

## Code-shaper review 10 follow-up — 2026-11-18

- [x] Compute the map layout and the top-level scopes once for each graph read,
  not for each list or selection change. `modelMap` (`viewer/presentation.mjs`)
  calls `modelMapLayout(graph)` on every call, and that calls
  `refinementLevels` (one reachability walk for each requirement). `showModelMap`
  in `viewer/app.mjs` calls `modelMap` on each search keystroke, filter change,
  and selection, because its key holds the list key and `graphState.selected`.
  `topLevelCards` likewise calls `topLevelScopes(graph, listed.freshness)` (one
  scope walk and one attention summary for each root) on each list change. The
  comments state that both values use the full graph only. Thus each function
  computes a filter-independent value and also filters it, the same pattern
  that review follow-up 29 removed from `listItems`. Split each into a step
  keyed on the graph read (and the freshness read for scope attention) and a
  filter/selection step that receives its output. Keep the full-model
  coordinates, the scope counts before filtering, and the empty and no-match
  states. Run the Node tests and the renderer check.

- [x] Use one keyed-memo helper in `viewer/app.mjs`. `currentOutgoing` and
  `currentList` each hold a `{key, value}` record and repeat the
  `key.some((value, index) => value !== shown.key[index])` comparison that
  `changed` also implements with `every`. Thus three copies state one
  "recompute when an input identity changes" rule, and the step above adds more
  keyed values. Define one helper (for example `memo(compute)` that returns
  `{key, value}` for an input list, with the comparison of `changed`) and use it
  for outgoing attention, the list input, and the new graph-keyed values. Keep
  the list key that `showListPane`, `showTopLevel`, and `showModelMap` use. Run
  the Node tests and the keyboard and neighborhood browser checks.

- [x] Make it impossible to pair a list with the attention of a different
  graph. `listItems(graph, search, filters, outgoing)` reads
  `attention[node.id].retainSource` for each node of `graph`, but `outgoing`
  comes from a separate `outgoingAttention(graph, region)` call; only a comment
  states that both use the same graph. A different graph gives a `TypeError`
  for an unknown node, or wrong marks. Also, `listItems` copies `attention` and
  `freshness` from `outgoing` to its result only so that `modelMap` and
  `topLevelCards` can read them. Let `outgoingAttention` return its graph with
  the attention and freshness region, and let `listItems` take that value in
  place of the separate graph (or check that the graphs are the same object).
  Keep one source of attention for the list, the map, and the top-level cards.
  Update the `listItems` wrappers in the six Node test files and the browser
  tests. Run the Node tests, the renderer check, and the observation test.

## Implementation review 8 follow-up — 2026-11-18

- [x] Run the full viewer suite in the foreground after code-shaper review
  follow-ups 23–30. These follow-ups changed product code (`app.mjs`,
  `presentation.mjs`, `render.mjs`, `viewer.css`) and have focused browser
  checks only. The last full pass followed review follow-up 22. The run in
  follow-up 30 exceeded the 900 s tool limit, and the full run takes about
  22 min. Use a timeout that is longer than the run, so that the 4 launcher
  tests also run in the foreground. Record the result and the duration in
  `implementation.md`. If a test fails, add a step for it.

- [x] Update the verification evidence in `viewer/README.md`,
  `ramora/systura-viewer.md`, and `munera/plan.md`. They state 116 Node tests;
  `node --test viewer/tests/*.test.mjs` now runs 119 tests. Follow-ups 29 and
  30 added tests but recorded "Doc counts unchanged". The documents also state
  that "code-shaper reviews 3, 4, and 5" have focused checks only; reviews 3–10
  changed product code. State the current Node count, and the full-run result
  from the step above. Check changed local Markdown links.

## Test review follow-up 15 — 2026-11-18

- [x] Make the map anchor check in `viewer/tests/model-map.test.mjs` ("map node
  size and edge anchors come from the layout", added in review follow-up 21)
  independent of the anchor sides. It requires `start.x === from.x + width` and
  `end.x === to.x`. Thus it fixes the plan choice that links leave the right
  side of the source and enter the left side of the target (the comment in
  `modelMap` states this choice). A change to other sides, or to centre or
  nearest-side anchors, would fail the test with no change in behavior. The
  design requires directed links between the nodes, not specific sides. Test
  review 7 removed exact layout constants for the same reason. Assert the
  behavior instead: `start` is on the boundary of the source node box and
  `end` is on the boundary of the target node box (inside the box, on an
  edge). Keep the node non-overlap and cluster-bounds assertions. Run the Node
  tests.

## Test review 16 follow-up — 2026-11-18

- [x] Remove the object-identity and rejection assertions that fix the
  memoization design (added in code-shaper review follow-ups 29–30):
  `viewer/tests/list-filters.test.mjs` "outgoing attention is computed once per
  read and reused" (`outgoing.graph === graph`, `outgoing.freshness === region`,
  `view.outgoing === outgoing`), and the `assert.throws(... /different graphs/)`
  and `assert.throws(... /different reads/)` checks in
  `viewer/tests/model-map.test.mjs` and `viewer/tests/top-level.test.mjs`. These
  assert how the app shares one value, not what the user sees. A change to
  another caching or argument shape with the same output would fail them. The
  design requires one attention source, so assert that: for one graph and
  freshness read, the list rows, the map node names, and the top-level cards
  give the same outgoing attention and unknown counts for each node, across
  searches and filters. Keep the per-source summary check and the filtered
  coordinate and descendant-count checks. Run the Node tests.

- [x] Replace `viewer/tests/graph-state.test.mjs` "transitions that change
  nothing keep the state identity" (`transition(expanded, action) === expanded`).
  State identity is the app's render-key choice (follow-up 21), not observable
  behaviour. Assert the state values instead: after each no-op action, the
  selection, mode, and expanded bundles are unchanged. Keep the top-level →
  root-selection checks. If no-op re-render avoidance must be shown, check it in
  an existing browser flow through retained focus or open disclosures after the
  action. Run the Node tests.

## Test review 17 follow-up — 2026-11-18

- [x] Stop exporting `edgeAttention` from `viewer/presentation.mjs` only for
  tests. Since review follow-up 21, the renderer does not call it; only
  `viewer/tests/attention.test.mjs` imports it (lines 27, 45–50, 69, 77–78,
  185–189). Test review 9 removed other test-only exports for the same reason.
  Assert the same classifications (group, message, status, retained, and the
  `freshnessFacts` CLI status) through the app functions instead: the items of
  `outgoingAttention(graph, region).attention[source]` (each item carries the
  edge and its classification), or the `attention` of `modelMap` edges. Keep
  all current cases (duplicate entries, missing entry, not reviewable, null and
  unavailable regions, "not approval" message). Remove the export. Run the Node
  tests.

## Test review 18 follow-up — 2026-11-18

- [x] Stop reading `dataset.graphControl` in `viewer/tests/render.html`
  (lines 253, 302, 312, 328, 331; added in this task). The attribute is the
  internal key that `preserveRenderInteraction` uses to find a replacement
  control; the checks fix that mechanism, not the behavior. Test review 6
  removed the same reads from the neighborhood browser check. Assert the
  identity through observable behavior instead: after each replacement, the
  focused link selects `N0` when clicked (the `select` callback), and the
  focused bundle button gives `outgoing`/`refines` when clicked (the expansion
  callback). Keep the label-change, reorder, removed-endpoint fallback, and
  bundle-count cases. Run the renderer check.

- [x] Stop identifying map edge paths by index in `viewer/tests/render.html`
  (`paths[0]` is the `other` edge, `paths.slice(1)` are the attention edges).
  This fixes the draw order to the graph edge order; a change to draw selected
  or attention links last (on top) would fail the check with no change in
  behavior. Group the paths by their attention group and assert the counts
  (one `other`, three `attention`), one line style within each group, and three
  different styles across `attention`, `unknown`, and `other`. Keep the
  distinct-path (`d`) check for self-loops and parallel kinds. Run the renderer
  check.

## Test review 19 follow-up — 2026-11-18

- [x] Stop asserting the internal `rank` and `bundleEligible` values. In
  `viewer/tests/attention.test.mjs`, "pending attention preserves CLI
  categories…" asserts `annotation.rank` (2, 1, 4, 3) and
  `annotation.bundleEligible`, and "exact matching…" asserts
  `notReviewable.rank === 6`. In `viewer/tests/neighborhood-layout.test.mjs`,
  "attention and unknown links stay individual…" asserts
  `attention.rank` `[1, 2, 3]`. These numbers and flags only feed
  `attentionComparator` and `bundleRows` in `viewer/presentation.mjs`. No
  renderer shows them (follow-up 23 removed them from the disclosures). If
  the rank encoding or the bundle flag changes and the order and bundles stay
  the same, the tests fail. Assert the behavior through the app functions
  instead: for order, check the row order from `orderByAttention` (stale or
  pending-mismatch, then no pin, then unknown, then pending-match, then
  fresh, then not reviewable). For bundles, use `neighborhoodLayout` with 7
  rows of one case: pending-match, fresh, and not-reviewable rows form a
  bundle; no-pin, mismatch, and unknown rows stay individual. Keep the
  `group`, `entry`, CLI status, and count checks. Run the Node tests.

- [x] Stop identifying map edges by position in
  `viewer/tests/model-map.test.mjs` "map membership keeps fixed slots…"
  (`all.edges[0]` is the `depends-on` edge, `all.edges[1]` is the
  `addresses` edge). This fixes the output order of `modelMap` edges to the
  graph edge order. Test review 18 removed the same index dependency from the
  rendered paths in `render.html`. Find each edge by its `edge.kind` (and its
  source and target), then assert its attention group and observation. Run
  the Node tests.

## Documentation review 4 follow-up — 2026-11-18

- [x] Correct the stale verification sentence in the last paragraph of the
  `viewer/README.md` "Verification evidence" section: "Focused renderer,
  layout, keyboard, observation, and Node checks passed after these changes;
  the full Python regression was not repeated in the foreground." It refers
  to the test-review follow-ups, but the first paragraph of the same section
  states that the foreground 145-test viewer run after code-shaper review 10
  passed, and that run covers test reviews 1–14 and the code-shaper
  follow-ups. The sentence also omits the code-shaper follow-ups. State
  instead: the viewer run after code-shaper review 10 covers the earlier
  follow-ups; the test review 15–19 follow-ups (test changes and the removed
  `edgeAttention` export) have Node and renderer checks only; the full
  Systura Python regression (408 tests) was last run in slice 5a. Keep
  `ramora/systura-viewer.md` consistent. Check changed local links.

## Code-shaper review 11 follow-up — 2026-11-18

- [x] Do not copy a complete read observation into each annotation disclosure.
  `freshnessFacts` and `graphFacts` (`viewer/presentation.mjs`) return
  `observation: attention.observation` and `observation:
  annotation.observation`. These are the complete objects from
  `observation()`, with `diagnostics` and `diagnosticCoverage`. `factText`
  (links pane) and `fields` (neighborhood, top-level cards, map edges) write
  them as JSON for each row. Thus each link row, neighborhood node, scope
  link, and map edge repeats the full diagnostics list of the graph or
  status-all read. The region observation block already shows that
  provenance once, so this conflicts with compact provenance. Return one
  short observation reference in both functions (for example `state`, `head`,
  and `loadedAt`) and keep the full observation in the region block. Keep the
  separate graph and freshness attribution. Run the Node tests, the renderer
  check, and the neighborhood check.

- [x] Give the neighborhood its real inputs, not the complete graph state.
  `showNeighborhood` (`viewer/app.mjs`) keys its render on `graphState`, and
  `neighborhoodLayout` receives the complete state. The layout reads only
  `selected` and `expanded` (through `graphBundleExpanded`). A mode change
  makes a new state object, so each mode change renders the hidden
  neighborhood again. The other boundaries key on the values that they read.
  Pass the selection and the expanded bundles to `neighborhoodLayout`, and
  use them as the render key. Keep the expansion reset rules. Run the Node
  tests and the keyboard bundle and neighborhood checks.

- [x] Compute the detail input once for each node read. `show()` and
  `showNeighborhood` in `viewer/app.mjs` call `detail(node.result,
  node.observation.loadedAt)` three times for one node read: for
  `renderDetail`, for `neighborhoodLayout`, and for `renderDetailFreshness`.
  The three copies must stay equal, and two run on each keyed render. Use the
  existing `memo` helper, keyed on `region('detail-node').good`, and use its
  value in the three places. Run the Node tests and the neighborhood check.

- [x] Move the map link geometry into `modelMap`. Review follow-up 21 moved
  the anchors to the layout, but `renderModelMap` (`viewer/render.mjs`) still
  computes the curve: it counts parallel links for each source and target
  pair, sets the bend (`30 + index * 8`), uses a fixed self-loop offset
  (`70`), and draws the arrowhead (`6`, `5`). This is layout computation in
  the renderer, with unnamed constants, and no Node test can check it. Let
  `modelMap` return the path data (or the bend and the parallel index) for
  each edge, with named constants beside the other map geometry. Let the
  renderer only write the value. Keep distinct paths for parallel kinds and
  self-loops. Run the Node tests and the renderer check.

- [x] Write the graph focus identity in one place. `graphLink`
  (`viewer/render.mjs`) sets `dataset.graphControl` to
  `JSON.stringify(identity)`, but `renderNeighborhoodLayout` sets it again
  for bundle buttons with its own `JSON.stringify([direction, 'bundle',
  kind])`. `preserveRenderInteraction` depends on this one encoding. Add one
  helper that sets the identity, and use it in `graphLink` and for bundle
  buttons. Keep focus restoration across replacement. Run the renderer
  check.

- [x] Derive the findings tab keys from `findingTabs` (`viewer/app.mjs`). The
  keydown handler uses `(index + 1) % 3`, `(index + 2) % 3`, and `End: 2`.
  A change to the tab list breaks keyboard navigation with no other change.
  Use `findingTabs.length` (and `length - 1` for End). Run the keyboard
  structural flow.

## Code-shaper review 12 follow-up — 2026-11-18

- [x] Remove the test-only `start` and `end` fields from `modelMap` edges
  (`viewer/presentation.mjs`). Since follow-up 38, `renderModelMap` reads only
  `path`, `selected`, and `attention`. Only `viewer/tests/model-map.test.mjs`
  ("map node size and edge anchors come from the layout…" and "map link paths run from start
  to end…") reads `start` and `end`. Code-shaper review 2 and test reviews 8
  and 9 removed the same pattern. Keep the anchors local to the edge mapping.
  Assert the source and target boundaries through the first `M x y` point and
  the end point of each `path`. Run the Node tests and the renderer check.

- [x] Encode the bundle expansion key in one place. `graphViewTransition`
  (`expand` case) and `graphBundleExpanded` in `viewer/presentation.mjs` each
  build `JSON.stringify([selected, direction, kind])`. Bundle expansion
  depends on the two encodings staying equal; code-shaper review 11 removed
  the same duplication for the graph focus identity (`setGraphIdentity`). Add
  one `bundleKey(selected, direction, kind)` helper and use it in both places.
  Keep the expansion reset rules. Run the Node tests and the keyboard bundle
  check.

- [x] Correct the comments that follow-up 38 made stale or misplaced. In
  `viewer/presentation.mjs`, the `graphViewTransition` comment says callers
  "use the state identity as a render input"; no caller does now. The
  neighborhood keys on `selected` and `expanded`, and the model map on
  `selected`. State that a no-op transition keeps these values (and the
  `expanded` array) identical. In `viewer/render.mjs`, the `graphLink`
  comment ("Graph controls are native links…") now sits above
  `setGraphIdentity`, stacked on its own comment. Move it back above
  `graphLink`, and keep one identity comment on `setGraphIdentity`.

- [x] Simplify the neighborhood view input. `neighborhoodLayout`
  (`viewer/presentation.mjs`) destructures `{selected, expanded}` and then
  rebuilds `view = {selected, expanded}` for `bundleRows`. Take one `view`
  parameter and pass it through. In `showNeighborhood` (`viewer/app.mjs`), the
  name `node` now holds the detail input from `currentDetail()`, not the node
  read that `node` means in `show()` and `showLinks`. Rename it (for example
  `input`). Run the Node tests and the neighborhood check.

## Code-shaper review 13 follow-up — 2026-11-18

- [x] Key the detail render with the one keyed-value rule. `show()` in
  `viewer/app.mjs` keeps a separate `shownDetail` variable and a single-use
  `nodeChanged` local for the `renderDetail` call. The other render
  boundaries use `changed`/`update` ("One rule for every keyed value").
  Replace them with `changed(byId('detail'), [node])` and remove
  `shownDetail` and `nodeChanged`. Keep the clear of `detail` and
  `relationships` when the node is unavailable, and keep `showLinks` after
  the detail render. Run the Node tests, the neighborhood check, and the
  empty-model and observation browser tests.

- [x] Remove the duplicate anchor check in `viewer/tests/model-map.test.mjs`.
  "map link paths run from start to end and stay distinct…" calls
  `map(graph)` twice (`edges` and `layout`), and its loop again checks that
  each path end lies inside its node box. That is a weaker copy of the
  `onBoundary` check in "map node size and edge anchors come from the
  layout…". Since follow-up 39, the edges have no `start`/`end`, so the name
  is also stale. Call `map(graph)` once; keep the count and distinct-path
  assertions; move `onBoundary` beside `pathEnds` and use it for the
  parallel and self-loop paths, or remove the second loop. Rename the test
  (for example "map link paths stay distinct for parallel kinds and
  self-loops"). Run the Node tests.

## Code-shaper review 14 follow-up — 2026-11-18

- [x] Remove the dead condition in `renderFilters` (`viewer/render.mjs`).
  Code-shaper follow-up "type filter" made `messages` start with
  `Hidden by type: …`. Before that, `messages` started empty. Now
  `if (messages.length)` is always true, so the count text always ends with
  "Hidden counts can overlap.", also when no filter hides a node ("Hidden by
  type: 0. Hidden counts can overlap."). The other facets add a message only
  when they are active. Use the same rule for type: add the type message only
  when `input.hidden.type > 0` (or when not all types are selected). Then the
  overlap note shows only when there is a hidden count. Keep the check in
  `tests/test_systura_viewer_browser_facets.py` ("Hidden by type: 3"). Run the
  renderer check and the facets browser test.

## Code-shaper review 15 follow-up — 2026-11-18

- [x] Take the map link attention from the shared outgoing value.
  `modelMap` (`viewer/presentation.mjs`) calls `edgeAttention(edge,
  freshness)` for each visible link. `outgoingAttention` already classified
  each of these links once for the same graph and freshness read
  (`listed.outgoing.attention[edge.source].items`), and the node marks use
  that value. The map render keys on the selection, so each selection
  classifies all visible links again. The comment states that the link and
  node attention use the same region, but only the call arguments keep this
  true. Look up the link item in `attention[edge.source].items` (match with
  `sameEdge`, because `attentionSummary` removes duplicate links), and use its
  classification. Keep the `freshnessFacts` display and the edge grouping by
  `data-attention`. Run the Node tests and the renderer check.

- [x] Use the one keyed-value rule for retained history and historical text.
  `show()` (`viewer/app.mjs`) keeps `shownHistory` and `shownHistoricalText`
  as separate variables with their own `!==` checks. Code-shaper review 13
  removed the same pattern for the detail render (`shownDetail`), and the
  comment above `sameInputs` says there is one rule for every keyed value.
  Replace them with `changed(byId('history-content'), [retained])` and
  `changed(byId('historical-text-content'), [historical])`, and remove the two
  variables. Keep `shownBasis`: it also holds the basis choice input. Run the
  Node tests and `tests/test_systura_viewer_browser_history_app.py`.

- [x] Name the evidence containers once in the Close handler. The
  `close-evidence` handler (`viewer/app.mjs`) clears five containers
  (`evidence-status-content`, `evidence-source-content`,
  `evidence-agreement`, and the basis and current comparison contents), then
  lists the same five again to delete their `shownInputs` keys. The two lists
  must stay equal; a container in only the first list keeps a stale key and
  is not rendered again when the same evidence opens. Use one array for both
  operations. Run `tests/test_systura_viewer_browser_evidence_app.py`.

## Code-shaper review 16 follow-up — 2026-11-18

- [x] Take the top-level scope attention from the shared outgoing value.
  `topLevelScopes` (`viewer/presentation.mjs`) calls
  `attentionSummary(links, freshnessRegion)` for each root, so it classifies
  each scope link again. `outgoingAttention` already classified every graph
  link once for the same graph and freshness read, and follow-up 42 made
  `modelMap` use those items for the same reason. Now the list and the map use
  one classification, and the top-level cards use a second one. Build each
  scope summary from the items in `outgoing.attention[edge.source].items` for
  the scope links (match with `sameEdge`; per-source items are already
  deduplicated, and scope links from different sources are distinct). Keep the
  card counts, items, and `attentionCounts` text. Update the
  `topLevelScopes` comment. Run the Node tests and the renderer check.

- [x] Remove two unused values in the graph-area code.
  `neighborhoodMembership` (`viewer/presentation.mjs`) returns `complete` on
  each side, but `neighborhoodLayout` reads only `items`, `total`, `hidden`,
  and `unknown`. Earlier follow-ups removed unused layout fields (`columns`,
  `rows`). `showLinks` (`viewer/app.mjs`) passes `listed ?? {items: []}` to
  `renderMembership`; `listed` is null only when there is no graph result, and
  then `listMembership` returns before it reads `listed`. The fallback forges a
  list shape. Remove `complete` from the returned side (keep the local value
  for the filters and counts) and pass `listed` directly. Run the Node tests
  and the observation browser test.

## Code-shaper review 17 follow-up — 2026-11-18

- [x] Remove the unused `freshness` field of `outgoingAttention` and the dead
  guard in `renderList`. Since follow-ups 42 and 43, `modelMap` and
  `topLevelScopes` take attention from `outgoing.attention[source].items`, so
  no product code or test reads `outgoing.freshness`. The comment above
  `outgoingAttention` ("carries the graph and region it came from") is now
  stale. In `renderList` (`viewer/render.mjs`), `attention &&` is always true:
  `outgoingAttention` gives a summary for each graph node, and the list items
  come from the same graph. Earlier follow-ups removed the same patterns
  (`complete`, `columns`, the `listed ?? {items: []}` fallback). Remove the
  field, update the comment, and remove the guard. Run the Node tests and the
  renderer check.

- [x] Use the one observation display in `renderFindingsAttention`
  (`viewer/render.mjs`). Its "Current/Retained stale freshness observation"
  disclosure writes `fields(document, input.observation ?? {})`, so the
  status-all `diagnostics` array becomes one JSON `dd` and
  `diagnosticCoverage` is a plain field. `renderObservation` is the one form
  for a complete observation (metadata fields, coverage text, and diagnostics
  in `pre`), and the Freshness tab shows the same read with it. The `?? {}`
  fallback forges an observation: `groups` is non-null only when the region
  has a good result, so `observation` is present. Render the disclosure body
  with `renderObservation` and remove the fallback. Keep the current/retained
  summary text. Run the renderer check and the findings-freshness browser
  check.

## Code-shaper review 18 follow-up — 2026-11-18

- [x] State one rule for graph edge sources. `outgoingAttention`
  (`viewer/presentation.mjs`) drops an edge whose source is not a graph node
  (`bySource.get(edge.source)?.push(edge)`). `topLevelScopes` reads
  `attention[edge.source].items` for every scope link, and it throws a
  `TypeError` for the same edge. `modelMap` avoids the problem only because it
  filters edges to visible endpoints. The graph branch of
  `scripts/systura_viewer_contract.py` checks each edge alone, so it does not
  state this rule. `systura_graph.graph` takes all edges from the records of
  the selected catalog, so each source is a node. Add this check to the graph
  branch of the contract (each `edge.source` is a node ID), with a contract
  test that rejects a graph with a dangling source. Then remove the `?.` in
  `outgoingAttention`. Run the contract tests and the Node tests.

- [x] Classify the node-read links once for each detail and freshness read.
  `orderByAttention` calls `edgeAttention` for each item. `showLinks` (through
  `renderRelationshipAttention`) and `showNeighborhood` (through
  `neighborhoodLayout`) call it for the same edges of `currentDetail()` with
  the same freshness region. The neighborhood also classifies the edges again
  when a bundle expands or the type filter changes, but the freshness read
  does not change. Follow-ups 42 and 43 made the map and the top-level cards
  use one classification for each read. Use the same rule here. Add one memo
  in `viewer/app.mjs`, keyed on the detail input and the freshness region,
  that classifies the incoming and outgoing edges. Give its value to the links
  pane and to `neighborhoodLayout`, and order the rows from it. Do not change
  the order, the groups, or the messages. Run the Node tests, the renderer
  check, the neighborhood check, and the observation browser test.

## Code-shaper review 19 follow-up — 2026-11-18

- [x] Make the link classification carry the detail input it came from.
  `linkAttention(edges, freshnessRegion)` (`viewer/presentation.mjs`) returns a
  `Map` keyed by edge object identity. `orderByAttention` reads
  `attention.get(item.edge)`. When an edge is not a key, `item.attention` is
  `undefined` and the sort throws a `TypeError`. Only the callers keep the rows
  and the map from the same `currentDetail()` value. `outgoingAttention` uses
  the opposite rule: it carries its graph, so a list cannot pair one graph
  with the attention of another (follow-up "make it impossible to pair").
  Also, each caller spreads `[...input.incoming, ...input.outgoing]`: `app.mjs`
  and four test helpers (`render.html`, `endpoint-annotations`,
  `graph-state`, and `neighborhood-layout` tests). Change `linkAttention` to
  take the detail input and return `{input, attention}`. Make
  `neighborhoodLayout` take this value in place of `input` and `attention`.
  Make `orderByAttention` throw a clear error for an edge that the value does
  not contain. Remove the spreads. In `neighborhood-layout.test.mjs`, do not
  shadow `neighborhoodLayout` with a wrapper of the same name; use a distinct
  name, as the other tests do (`layout`, `layoutInput`). Run the Node tests,
  the renderer check, the neighborhood check, and the observation browser
  test.

- [x] Rename the local `linkAttention` in `modelMap`
  (`viewer/presentation.mjs`). Follow-up 45 added the exported function
  `linkAttention(edges, region)`, which classifies edges. `modelMap` defines a
  local closure with the same name that looks up an already classified item
  by `sameEdge` and returns a different shape (no `edge`). The local name
  shadows the export in that function, and one name now has two meanings in
  one module. Rename the closure (for example `classifiedLink`). Run the Node
  tests.

## Code-shaper review 20 follow-up — 2026-11-18

- [x] Use one name for the `linkAttention` value in `viewer/app.mjs`, and key
  `showLinks` on it. Follow-up 46 renamed this value to `links` in
  `neighborhoodLayout`, `orderByAttention`, `renderRelationshipAttention`, and
  `showNeighborhood`. `showLinks` still calls it `attention` and uses `links`
  for the `relationships` container, so one name has two meanings in
  neighboring functions. The accessor `currentLinkAttention` also breaks the
  memo naming of the module (`outgoingInput`/`currentOutgoing`,
  `detailInput`/`currentDetail`, `listInput`/`currentList`); its memo is
  `linksInput`. The `showLinks` key `[node, graphRegion, attention, listed]`
  repeats `node`: the value carries `input`, which comes from the same node
  read, so a node change always gives a new value. Rename the accessor to
  `currentLinks`, rename the container to `container` and the value to
  `links` in `showLinks`, and remove `node` from the key. In
  `viewer/tests/render.html`, the comment "The app classifies the detail
  links once for each freshness read." stayed above `layoutInput` after
  `linksOf` was removed; remove it or move it to a statement that it
  describes. Run the Node tests, the renderer check, and the observation
  browser test.

## Implementation review 10 follow-up — 2026-11-18

- [x] Do not move open disclosures to other links when a graph render changes
  its rows. `preserveRenderInteraction` (`viewer/render.mjs`) restores the
  `open` state of `details` by index. The graph renders of this task add one
  disclosure for each row: "Separate annotations" in
  `renderNeighborhoodLayout`, one link disclosure for each visible edge in
  `renderModelMap`, and "Freshness annotations for …" in
  `renderTopLevelCards`. A type-filter change, a bundle expansion, or a list
  filter change adds or removes rows before an open row, so the open state
  moves to the disclosure of a different link or card. The same function
  already refuses to move focus to a different graph control ("A removed
  graph control must not transfer focus to a different endpoint"), and
  `showLinks` moves rows so that it does not restore disclosures by index.
  Use the same identity rule for disclosures in graph rows (for example, key
  each disclosure on the graph identity of its row or edge, and leave a
  disclosure closed when its identity is not present). Keep index restoration
  for containers without identities. Add a renderer check: open the
  disclosure of one neighborhood endpoint, hide or add a row before it, and
  assert that the same endpoint's disclosure is open and no other is. Run the
  renderer check and the neighborhood check.

- [x] Run the full viewer suite in the foreground after code-shaper review
  follow-ups 34–47, and update the verification evidence. These follow-ups
  changed `viewer/app.mjs`, `viewer/presentation.mjs`, `viewer/render.mjs`,
  and the graph branch of `scripts/systura_viewer_contract.py` (edge-source
  check), with focused checks only. The last full viewer run followed
  code-shaper review 10. `node --test viewer/tests/*.test.mjs` now runs 124
  tests, but `viewer/README.md`, `ramora/systura-viewer.md`, and
  `munera/plan.md` state 123, and they name only the code-shaper review 11
  follow-ups as having focused checks. Use a timeout that is longer than the
  run (about 23 min) so that the 4 launcher tests also run. Record the result
  and the duration in `implementation.md`, and state the current Node count
  and the full-run scope in the three documents. If a test fails, add a step
  for it.

## Implementation review 11 follow-up — 2026-11-18

- [x] Apply the disclosure identity rule of follow-up 48 to the two other row
  lists of this task that restore `open` by index. `showListPane` renders
  `#list` through `update` → `preserveRenderInteraction`; each proposition
  row has a "Metadata for …" disclosure (`renderList`), and a search or
  filter change adds or removes rows before an open row. The findings
  drawer renders through `preserveRenderInteraction` on each freshness
  read; each attention row has an "Exact freshness facts" disclosure
  (`renderFindingsAttention`), and a new read moves rows between groups or
  changes their order. In both cases the open state moves to a different
  proposition or link. Key the list disclosure on the node ID and the
  drawer disclosure on the group (or retained state) and the edge identity
  with `setDisclosureIdentity`. Add renderer checks: open one row
  disclosure, render with a row before it removed and then added, and
  assert that the same row's disclosure is open and no other is; remove
  that row and assert that no disclosure is open. Run the renderer check,
  the facets browser test, and the findings-freshness browser test.

## Test review 22 follow-up — 2026-11-18

- [x] Remove the test "links order rejects a link that is not in the
  classified detail input" from `viewer/tests/attention.test.mjs`. It asserts
  a product guard of `orderByAttention` with `assert.throws` and its error
  text. The guard is a programming-error check, not observable behaviour of
  the design, and test review 16 removed the same kind of guard checks
  ("the product guards stay"). Keep the guard. Run the Node tests and update
  the doc counts if the count changes.

- [x] Do not tie the map anchor checks to the path encoding.
  `pathEnds` in `viewer/tests/model-map.test.mjs` takes the 1st/2nd and
  7th/8th numbers of the first subpath, so it requires one cubic `C` segment
  directly after `M`. A change to a quadratic curve, a polyline, or a
  two-segment self-loop fails both anchor tests while the anchors stay on
  the node boundaries. Read the anchors without a fixed command layout (for
  example, interpret the absolute `M`/`L`/`C`/`Q` commands of the link
  subpath and take its first and last points, or check the rendered path in
  `render.html` with `getPointAtLength(0)` and `getPointAtLength(total)` of a
  link-only path). Keep the boundary check and the distinct-path check. Run
  the Node tests and, if changed, the renderer check.

## Test review 23 follow-up — 2026-11-18

- [x] Replace the reference-identity checks on edges, CLI entries, and the
  center node in the task's Node tests with value checks. `assert.equal`
  (`Object.is`) in `classify` of `viewer/tests/attention.test.mjs`
  (`item.edge` vs. the displayed edge), the "pending attention preserves CLI
  categories" test (`annotation.entry` vs. the entry), and the two
  `view.center` checks in `viewer/tests/neighborhood-layout.test.mjs` fail if
  the product copies or normalizes these values, which the display cannot
  observe. Use `assert.deepEqual`. Keep the observation identity checks: they
  show which read supplied the observation (the design keeps separate
  provenance for each read). Run the Node tests.

## Test review 24 follow-up — 2026-11-18

- [x] Remove the remaining reference-identity checks from
  `viewer/tests/endpoint-annotations.test.mjs`. Test review 23 fixed the same
  kind of check in `attention.test.mjs` and `neighborhood-layout.test.mjs`
  only. `assert.equal(view.center, input.node)` (two tests) and
  `.find(node => node.edge === input.outgoing[0])` fail if the product copies
  or normalizes the center or the edge; the display cannot observe this. Use
  `assert.deepEqual` for the center, and find the row by its edge values
  (source, target, kind). Also remove
  `assert.equal(recovered.good.result, graph.good.result)`: it checks
  `finishRegion` in `regions.mjs`, which this task did not change, and not a
  displayed annotation. Keep the observation identity checks. Run the Node
  tests.

- [x] Check pane and graph-mode visibility from the rendered result, not from
  the `hidden` property. Widen graph, the restore rails, the mode switch, and
  evidence-replaces-definition are checked with `.hidden` in
  `tests/test_systura_viewer_browser_layout.py` (`.list-pane`, `.links-pane`),
  `viewer/tests/keyboard.mjs` (`#list-pane`, `#links-pane`, `#restore-list`,
  `#restore-links`), `tests/test_systura_viewer_browser_neighborhood.py`
  (`#neighborhood`, `#model-map`), `tests/test_systura_viewer_browser_empty.py`
  (mode panel, `#overview-observation`), and
  `viewer/tests/keyboard-occurrences.mjs` (`#detail`, `#neighborhood`). A
  collapse or mode change made with CSS (a class, `display`, or a zero-width
  rail) fails these checks while the user sees the same result. Use the
  `checkVisibility()` and non-empty rendered box rule of test review 13 (as
  `shown` in the neighborhood check). Run the layout, neighborhood, empty, and
  four keyboard browser checks.

## Test review 25 follow-up — 2026-11-18

- [x] Use one rendered-visibility rule in the task's browser checks. Follow-up
  52 added a fifth and sixth copy of `shown` (`checkVisibility` with
  visibility and opacity, and a non-empty client rect). The copies are in
  `viewer/tests/render.html`, `keyboard.mjs`, `keyboard-occurrences.mjs`,
  `tests/test_systura_viewer_browser_layout.py`, `_neighborhood.py`, and
  `_empty.py`. The `fits` loop of the layout check also uses a different rule
  (bare `control.checkVisibility()`, without the box check). When the rule
  changes, the copies can diverge. Test review 13 fixed the same issue for the
  focus check with `viewer/tests/focus-indicator.mjs`. Put `shown` in one
  self-contained module (as `focusIndicator`, so that the keyboard flows can
  evaluate its source in the page), and use it in all copies and in the
  `fits` loop. Do not change the assertions. Run the renderer, layout,
  neighborhood, empty, and four keyboard browser checks.

- [x] Check the remaining visibility facts of this task's behaviour from the
  rendered result, not from the `hidden` property. Follow-up 52 kept these
  reads because they were outside that step's scope. This task added or
  changed the behaviour that they check: evidence replaces the definition and
  Close restores it, the findings tabs, and the attention-first link groups.
  The reads are `#evidence` (`viewer/tests/keyboard.mjs`, five reads;
  `keyboard-occurrences.mjs`, one read), `#freshness-panel`
  (`keyboard.mjs`; `tests/test_systura_viewer_browser_evidence_findings_app.py`),
  and `[data-attention-group="attention"]` (`viewer/tests/render.html`, the
  retained-status and recovery checks). If one of these regions is hidden
  with CSS, these checks fail, but the user sees the same result. Use the
  shared `shown` rule. Run the renderer, the evidence-findings app check, and
  the keyboard flows.

- [x] Find the replacement Inspect control in
  `tests/test_systura_viewer_browser_evidence_app.py` from its visible or
  accessible text, not from `dataset.edgeKey`. This task added the lookup
  `control.dataset.edgeKey === JSON.stringify({source: 'B', kind:
  'depends-on', target: 'A'})`. It reads the internal focus-restoration key
  and its JSON encoding. Test review 18 removed the same kind of read
  (`dataset.graphControl`) from `render.html`. If the key encoding changes,
  this check fails, but the user sees the same focus. Identify the row by its
  displayed source, kind, and target (or the accessible name of the control).
  Keep the focus assertion. Run the evidence app check.

## Test review 26 follow-up — 2026-11-18

- [x] Check the last visibility facts that this task added from the rendered
  result, not from the `hidden` property. Test reviews 24 and 25 did not
  list these reads. In `tests/systura_viewer_failure_scenarios.mjs`,
  `checkRetainedOverviews` (added by this task) asserts the mode change with
  `!panel.hidden` (`#top-level`, `#model-map`) and `!observation.hidden`
  (`#overview-observation`). In
  `tests/test_systura_viewer_findings_freshness.py`, this task added
  `!document.querySelector('#freshness-panel').hidden` for the findings tab.
  If a mode panel or a tab panel is hidden with CSS, these checks fail, but
  the user sees the same result. Use the shared `shown` rule
  (`viewer/tests/rendered-visibility.mjs`, through
  `with_rendered_visibility` in the Python page, or the same source in the
  scenarios script). Do not change the other assertions. Run the browser
  failures check and the findings-freshness check.

## Documentation review 6 follow-up — 2026-11-18

- [x] State the verification scope of review follow-ups 49–54 in
  `viewer/README.md` (Verification evidence) and `ramora/systura-viewer.md`
  (Product scope). Both say that the last full viewer run (146 Python tests)
  followed implementation review 10 and covers all earlier follow-ups. They
  do not say that later follow-ups have only focused checks. Follow-up 49
  (c4640a6) changed product code (`viewer/render.mjs`: list and findings row
  disclosures keyed on row identity), and follow-ups 50–54 changed the shared
  test harness (`viewer/tests/rendered-visibility.mjs`,
  `with_rendered_visibility` in `tests/systura_viewer_fixtures.py`) and many
  browser checks. These follow-ups ran Node, renderer, and selected browser
  checks only. Documentation review 4 required the same statement for test
  review 15–19 follow-ups. Add one sentence to each document (and to the
  `munera/plan.md` task entry) that names follow-ups 49–54 and their focused
  checks, or run the full viewer suite in the foreground and record that run.

## Code-shaper review 21 follow-up — 2026-11-18

- [x] Use one edge identity encoding. Follow-ups 48 and 49 added three more
  forms of the `(source, kind, target)` identity. `viewer/render.mjs` now
  writes `[direction, source, kind, target]` twice on adjacent lines in
  `renderNeighborhoodLayout` (graph link and disclosure),
  `['model-map', source, kind, target]` in `renderModelMap`, and
  `['findings', retained, group, source, kind, target]` in
  `renderFindingsAttention`. `inspectControl` uses the object
  `{source, kind, target}`, and the Close handler and `inspect` in
  `viewer/app.mjs` compare it through `JSON.stringify` (key order).
  `evidenceReads` in `viewer/changes.mjs` uses `[source, kind, target]`. Only
  `sameEdge` in `viewer/basis.mjs` states the rule. The container prefixes
  are also inconsistent (`list`, `top-level`, `model-map`, `findings`, but
  none for the neighborhood), and they have no effect, because
  `preserveRenderInteraction` matches identities in one container only. Add
  one `edgeIdentity(edge)` beside `sameEdge` and use it in these places;
  compute the neighborhood identity once for the link and its disclosure;
  remove the container prefixes (or use them in all identities). Keep the
  direction for self-loops and the retained and group parts of the findings
  identity. Run the Node tests, the renderer check, and the evidence app
  check.

- [x] Split `preserveRenderInteraction` (`viewer/render.mjs`) into one step
  for disclosures and one step for focus. Follow-up 48 added a third
  restoration rule to the function (index disclosures, identity disclosures,
  and focus). It now calls `allDisclosures()` four times and filters with
  `keyed` four times to partition the same lists before and after the render.
  Partition the disclosures once before and once after the render (for
  example, `restoreDisclosures(container)` returns a function to call after
  the render, and `restoreFocus(container)` likewise). Keep the index rule for
  disclosures without identity, the identity rule with closed default, and the
  graph-identity focus rule. Run the renderer check and the neighborhood
  check.

## Code-shaper review 22 follow-up — 2026-11-18

- [x] Use one encoder for the evidence edge key. Follow-up 56 added
  `edgeIdentity`, but three modules still write the encoding
  `JSON.stringify(edgeIdentity(edge))` themselves: `inspectControl`
  (`viewer/render.mjs`, `data-edge-key`), the Close handler
  (`viewer/app.mjs`, which must produce the same text to find the control),
  and `evidenceReads` (`viewer/changes.mjs`). The graph and disclosure
  identities each have one encoder (`setGraphIdentity`,
  `setDisclosureIdentity`); the edge key does not, so the writer in
  `render.mjs` and the reader in `app.mjs` agree only by copy. Add one
  `edgeKey(edge)` beside `edgeIdentity` in `viewer/basis.mjs` and use it in
  the three places. In `inspectControl`, the local `key` is the edge value
  given to `inspect`, not the key; rename it (for example, `value`). Run the
  Node tests, the evidence app check, and the evidence ordering check.

- [x] Use different names for the two data shapes in `restoreDisclosures`
  (`viewer/render.mjs`). `partition` declares `indexed` and `keyed` as arrays
  of `details` elements, and the enclosing function declares `indexed` (array
  of open states) and `keyed` (Map from identity to open state) with the same
  names. The inner names shadow the outer names, so a reader must track scope
  to know the shape. Rename the outer values (for example, `indexedOpen` and
  `keyedOpen`). Run the renderer check.

## Code-shaper review 23 follow-up — 2026-11-18

- [x] Move the opt-in offline acceptance flow
  (`viewer/tests/repository-offline.mjs`, run by
  `viewer/tests/repository_offline.py`) to the B2 regions. Slice 2e moved the
  relationship and Inspect controls from `#detail` to `#relationships`, and
  slices 2f–2h updated the other browser selectors. This script still waits
  for `#detail button` (line 67), takes the endpoint from `#detail button`
  and clicks it (lines 73, 75), and clicks
  `#detail [data-inspect-location]` (line 93). `#detail` now has only the
  definition, so the wait times out and the flow cannot reach the history,
  evidence, refresh, and committed-state stages. The `viewer/README.md`
  offline-check statement depends on this flow. Use `#relationships` for
  these selectors (the endpoint text stays `Open <ID>`). Run
  `PYTHONPATH=. python3 -B viewer/tests/repository_offline.py`, or record
  in implementation.md that it was not run.

- [x] Use one lookup for the classified item of a graph edge in the outgoing
  value (`viewer/presentation.mjs`). `scopeAttention` in `topLevelScopes` and
  `classifiedLink` in `modelMap` both write
  `attention[edge.source].items.find(item => sameEdge(item.edge, edge))`,
  each with its own comment on why it matches with `sameEdge`. The two
  copies state one rule (per-source items are deduplicated; match by edge
  identity). Add one function beside `outgoingAttention` (for example,
  `classifiedItem(outgoing, edge)`) and use it in both places. Keep the
  `Set` in `scopeAttention` and the `edge` removal in `classifiedLink`. Run
  the Node tests.

- [x] Use one name for each Inspect location. `inspectControl` callers in
  `viewer/render.mjs` pass `'detail'` and `'freshness'`. Since slice 2e the
  `'detail'` controls are in `#relationships`, not `#detail`. The Close
  handler in `viewer/app.mjs` translates the names again
  (`location === 'detail' ? 'relationships' : 'freshness-content'`), so the
  location names and the fallback containers agree only by copy across two
  modules. Use the container IDs as the locations (`'relationships'`,
  `'freshness-content'`) and let Close use `byId(location)` as the
  fallback. Run the evidence app check and the keyboard flows.

## Code-shaper review 24 follow-up — 2026-11-18

- [x] Read the reviewable rule from the edge in `topLevelScopes`
  (`viewer/presentation.mjs`). The scope links filter writes
  `['addresses', 'depends-on'].includes(edge.kind)`. The graph read already
  supplies this rule: the viewer contract
  (`scripts/systura_viewer_contract.py`) requires
  `edge.reviewable == (kind in ("addresses", "depends-on"))`, and
  `edgeAttention`, `relationship`, and `detailFreshness` read
  `edge.reviewable`. The task added a second copy of the kind list, so a
  change of reviewable kinds must find it by search. Use `edge.reviewable`.
  Run the Node tests.

- [x] Use one text form for a link row. The task writes the source, target,
  kind, and attention message of one link in four places with three
  separators: the neighborhood row and the model-map link summary use
  `source → target; kind; message`, the top-level card disclosure uses
  `source → target; kind: message`, and the findings drawer
  (`renderFindingsAttention`) uses `source → target · kind · message`. Add one
  function in `viewer/render.mjs` (for example, `linkText(edge, message)`)
  and use it in the four places. The `render.html` check splits the drawer
  text on ` · `; update it to the new form. Run the renderer check and the
  findings-freshness check.

## Code-shaper review 25 follow-up — 2026-11-18

- [x] Derive the requirement refinement relation once
  (`viewer/presentation.mjs`). `topLevelScopes` builds `children` (target →
  sources) and `refinementLevels` builds `parents` (source → targets). Both
  read the same rule: `refines` links whose two endpoints are requirements.
  Each function also has its own iterative reachability walk (descendants in
  `topLevelScopes`, ancestors in `refinementLevels`). A change to the rule
  (for example, to ignore retired nodes) must find both copies by search. Add
  one function for the relation (for example, `requirementRefinements(graph)`
  that returns parents and children) and one walk (for example,
  `reachable(start, next)`), and use them in both places. Keep `refining` in
  `topLevelScopes` as it is (any `refines` source is not a root). Run the Node
  tests.

- [x] Use one grouping idiom in `viewer/presentation.mjs`. The task groups
  values into a Map in four places: `eligible` in `bundleRows`, `groups` in
  `topLevelCards`, and `entities` and `rows` in `modelMapLayout`. Three use
  `get(key) ?? []` then `push` then `set`; `bundleRows` copies the array
  (`[...eligible.get(kind) ?? [], row]`). Add one function (for example,
  `groupBy(items, key)` that returns a Map in first-seen order) and use it in
  the four places. Keep the current order of groups and members. Run the Node
  tests.

- [x] Indent `viewer/index.html` to show its structure. The task moved
  elements without a new indent: the children of `.graph-slot` are at the
  level of `.graph-slot`, `#evidence` is four levels less than its parent
  `#definition-slot`, and the three tab panels are less than their parent
  `.findings-body`. A reader must count tags to know which pane holds an
  element. Indent each element one level more than its parent; change no
  element or attribute. Run the renderer check and the layout check.

## Code-shaper review 26 follow-up — 2026-11-18

- [x] Use one rule for "this source has outgoing links that need attention or
  are unknown". `attentionSummary` (`viewer/presentation.mjs`) adds
  `retainSource: items.some(item => item.group !== 'other')` to every summary,
  and `listItems` filters on it. `renderList` (`viewer/render.mjs`) decides the
  same fact for the row mark with `attention.attention || attention.unknown`.
  The two expressions agree only because `tally` counts the same groups. The
  name `retainSource` also states the use of one caller (the list filter), but
  `findingsAttention` and `linkAttention` summaries carry it too. Add one
  predicate beside `tally` (for example, `needsAttention(summary)`, from the
  `attention` and `unknown` counts), use it in `listItems` and `renderList`,
  and remove `retainSource`. Update the `retainSource` assertion in
  `viewer/tests/list-filters.test.mjs` to assert the list behaviour. Run the
  Node tests and the renderer check.

- [x] State the graph modes and the proposition types once. The three modes
  are written in `index.html` (`#graph-mode` options), in
  `graphViewTransition` (`['neighborhood', 'top-level', 'model-map']`), and in
  `showGraph` (`viewer/app.mjs`, one `hidden` line for each panel ID). The
  three types are written in `nodeTypes` (`viewer/presentation.mjs`) and in the
  `#filter-type` checkboxes in `index.html`; the type change handler reads only
  the checkboxes, and `initialFilters` reads only `nodeTypes`. A change to one
  list breaks mode switching or the type filter with no other change.
  Code-shaper review 11 fixed the same issue for `findingTabs`. Export one
  `graphModes` list and use it in `graphViewTransition` and in a `showGraph`
  loop over the panel IDs; export `nodeTypes` and check (or render) the
  `#filter-type` checkboxes from it. Keep the option labels and the control
  order. Run the Node tests, the keyboard flows, and the facets and layout
  browser checks.

- [x] Key the findings attention render on the container that it renders.
  `show()` (`viewer/app.mjs`) calls `changed(byId('findings-attention-summary'),
  [freshness])` and then calls `preserveRenderInteraction` on
  `#findings-attention-content`. All other render boundaries key the container
  that they render, through `update` ("One rule for every keyed value").
  Use `update(byId('findings-attention-content'), [freshness], …)` and set the
  summary text in the same render function. Keep the summary update on each
  freshness-region change. Run the renderer check and the findings-freshness
  check.

## Code-shaper review 27 follow-up — 2026-11-18

- [x] State the attention group order once (`viewer/presentation.mjs`,
  `viewer/render.mjs`). Each classification literal in `attentionValue`,
  `unknownAttention`, and `edgeAttention` sets `group` and `rank` as two
  independent values (attention 1–2, unknown 3, other 4–6). The group order
  is also written as the row order of `attentionGroups` (`render.mjs`) and as
  `['attention', 'unknown']` in `findingsAttention`. The neighborhood sorts
  by `rank` only, but the links pane groups by `group` and then sorts by
  `rank`. The two orders agree only while every rank falls in its group's
  range; no code enforces this. Export one group order (for example,
  `attentionGroupOrder`), make the comparator sort by group position and
  then by an in-group rank, and use the list in `findingsAttention` and as
  the key order of the `attentionGroups` table (check or derive it). Keep the
  current order and the labels. Run the Node tests and the renderer check.

- [x] Use one text form for an unavailable endpoint title. `endpointAnnotation`
  (`viewer/presentation.mjs`) returns `message`:
  `Title unavailable; ${cause}. Type unavailable; …`, which the neighborhood
  row shows. `renderRelationshipTitles` (`viewer/render.mjs`) writes its own
  `Title unavailable; ${annotation.cause}` for the same fact. A change to
  one text does not change the other. Make the title text in one place (for
  example, a `render.mjs` function from the annotation, used by both
  renderers, with `endpointAnnotation` keeping only the facts) and keep the
  displayed texts. Run the Node tests and the renderer check.

## Code-shaper review 28 follow-up — 2026-11-18

- [x] Derive bundle eligibility from the attention group
  (`viewer/presentation.mjs`). Each classification literal in
  `attentionValue`, `unknownAttention`, and `edgeAttention` sets
  `bundleEligible` beside `group`. The value is always
  `group === 'other'` (attention and unknown: `false`; pending-match, fresh,
  and not reviewable: `true`). This is the rule of the design ("Attention
  links are never bundled"). Code-shaper review 27 removed the same pattern for
  `rank`: two values that agree only by the literals. The same group fact is
  also written as `group !== 'other'` in `findingsAttention` and as the two
  counted groups in `tally`. Add one predicate beside `attentionGroupOrder`
  (for example, `bundleEligible(attention)` from the group), use it in
  `bundleRows`, and remove the field from the literals. Do not change which
  rows bundle. Run the Node tests and the neighborhood check.

- [x] Do not add an empty paragraph to each neighborhood endpoint row.
  `renderNeighborhoodLayout` (`viewer/render.mjs`) appends
  `element(document, 'p', annotation.cause ? … : '')`, so every row whose
  endpoint has a title gets an empty `p`. Follow-up 62 kept this from the
  removed `annotation.message` (`''` with no cause). Append the paragraph only
  when `annotation.cause` is set. Keep the text. Run the renderer check and the
  neighborhood check.

## Code-shaper review 29 follow-up — 2026-11-18

- [x] State the flagged attention groups once (`viewer/presentation.mjs`).
  The split between flagged groups (attention, unknown) and `other` is still
  written three times: `bundleEligible` (`group === 'other'`),
  `findingsAttention` (`attentionGroupOrder.filter(group => group !== 'other')`),
  and `tally` (counts `'attention'` and `'unknown'` by name, which
  `needsAttention` and `attentionCounts` read). Review 28 named the last two;
  follow-up 63 changed only `bundleRows`. A new group in
  `attentionGroupOrder` changes one expression and not the others. Export one
  list beside `attentionGroupOrder` (for example, `flaggedGroups`), derive
  `bundleEligible` from it, use it for the drawer groups, and make `tally`
  count each group of the list. Keep the summary fields, the counts, the
  drawer groups, and which rows bundle. Run the Node tests, the renderer
  check, and the findings-freshness check.

## Code-shaper review 30 follow-up — 2026-11-18

- [ ] Derive the attention count text from `flaggedGroups`
  (`viewer/presentation.mjs`). Follow-up 64 made `tally`, `needsAttention`,
  `bundleEligible`, and the drawer groups use `flaggedGroups`, but
  `attentionCounts` still reads `summary.attention` and `summary.unknown` by
  name and writes its own nouns (`need attention`, `unknown`). A new flagged
  group is counted and makes a row need attention, but the list rows, the
  drawer summary, and the top-level cards do not show its count. Put the count
  noun of each flagged group in one table keyed by `flaggedGroups` (check or
  derive the key order) and make `attentionCounts` join one part for each
  group. Keep the current texts. Also remove the `export` from
  `flaggedGroups`: no other module uses it. Run the Node tests, the renderer
  check, and the findings-freshness check.
