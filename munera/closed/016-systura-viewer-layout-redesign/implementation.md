# Implementation notes

## 2026-11-17 — baseline measurements (task creation)

Viewer at `b8eeafb`, this repository, headless Chrome, 1440×1000 px, VIEW-R2
selected, Working state, no filters. Measured with element bounding boxes.

| Region | y (px) | height (px) |
|---|---|---|
| `.explorer` grid | 164 | 31,212 |
| `#model-summary` (left column) | 519 | 417 |
| `#list` (142 rows) | 951 | 30,409 |
| `#detail` | 286 | 2,601 |
| incoming relationships (3 rows) | 1,363 | 816 |
| neighborhood SVG | 2,597 | 290 |
| structural findings (95) | 31,396 | 41,655 |
| freshness findings (220) | 73,071 | 178,153 |
| page | 0 | 251,256 |

- `main` maximum width is 70rem (1120 px). Content starts at x = 160.
- The `node --content` read gives edges as `{source, target, kind, pin,
  reviewable}`. It does not give endpoint titles. The `graph` read has titles.
- `renderMembership` already annotates relationship rows from the graph
  observation. Endpoint titles can use the same path.
- `render.mjs` comment: "SVG is a view of this node read only; relationship lists
  own navigation." This implements VIEW-D18.

## 2026-11-17 — mockups

Four static mockups are in [mockups/](mockups/index.html). All use the shared
`mockup.css`. `mockups/generate.py` writes the HTML files from shared data
fragments. Edit it, not the HTML, then run `python3 generate.py`. At 1440×900 px, the page does not scroll in any mockup; panes scroll
independently. The mockups have no behavior and no narrow-width layout.

## 2026-11-17 — round-1 feedback and round-2 mockups

User feedback on round 1: graph-first (B) preferred, but it lacks a definition
area; findings in a drawer with clear marking of links that need attention; a
whole-model map or a top-level toggle is of interest; no preference for large
neighborhoods; add type toggles to the list.

Round 2 adds five B2 pages, generated from `mockups/data/model-snapshot.json`
(graph and `status --all`, working state, HEAD `b8eeafb`).

Discoveries:

- The `graph` read has all 142 nodes and 364 edges. A top-level view and a model
  map need no new CLI read.
- The 95 structural `incomplete-pin` findings and the 95 freshness `unassessed`
  entries describe the same links.
- A first draft of the drawer merged both streams into one row for each link.
  That conflicts with VIEW-D17. The draft now derives "needs attention" from the
  freshness stream only.
- The current model has no stale links. The mockups mark one link
  (VIEW-D9 → VIEW-R2) as stale for illustration and say so on the page.
- "Active requirement that refines nothing" gives 44 top-level roots. Many
  `systura` requirements have no parent.
- At 1440 px, the model map in the center column is small (pill text ≈ 7 px).
- Layout check (headless Chrome, 1440×900): no page scroll on any page; no graph
  node overlaps; no node text outside its box.

## 2026-11-17 — round-2 answers; design stable

User answers: B2 selected; neighborhood only (top level and model map deferred);
large neighborhoods use attention first, kind bundles, and compact wrap; type
toggles filter the list and the graph; top-level definition accepted for later.

Mockups updated: neighborhood pages drop the mode switch; new bundled and
expanded large-neighborhood pages; top-level and map pages marked deferred.
Layout check: 11 pages, no page scroll at 1440×900, no node overlaps, no node
text outside its box (empty title lines are now omitted; they gave a false
positive).

## 2026-11-17 — top-level and model-map views back in scope

The user put the top-level and model-map views in task 016. Design and project
decision 5 now specify three graph modes. Designer defaults (user can change):
mode keeps the selection; top-level card selects and switches to neighborhood;
map node selects and stays; map and top level apply all list filters, the
neighborhood only the type toggles; Widen graph collapses side panes to rails.

Mockups: the mode switch and a Widen graph control are on all B2 pages; new
`b2-model-map-wide.html`. The map column count now follows its width (2 at 760,
3 at 1360). At 1360 the map renders at about 97 % scale.

Discovery: `.panel { display: flex }` overrides the `hidden` attribute. The
mockup needed `[hidden] { display: none }`; the product CSS needs the same care
for collapsed panes.

## 2026-11-17 — mode defaults confirmed

The user confirmed the five graph-mode defaults. Design is ready for planning.

## 2026-11-17 — plan-review: ambiguity

- Ambiguity review added 2 new design steps in `design-steps.md`.
- Reviewed the stable design and decisions, plan, read-only implementation
  checklist, viewer presentation/rendering/read-state code, CLI status and node
  contracts, and relevant pure/browser tests. Mockups remain reference only.
  This pass did not run tests or perform the later inconsistency review.

## 2026-11-17 — plan-review: inconsistency

- No new inconsistency review feedback. The two ambiguity follow-ups remain open.

## 2026-11-17 — handoff for ambiguity follow-ups

- `viewer/tests/findings.test.mjs` tests grouping, not CLI classification: its
  synthetic `unassessed` entry has a non-null pin. Do not use those combinations
  as the attention truth table. Check `scripts/systura_review.py::freshness_entry`
  and `scripts/systura_viewer_contract.py::freshness_entry`; the latter validates
  fields but does not enforce their classification relationships.
- `viewer/tests/presentation.test.mjs` explicitly forbids borrowed endpoint
  metadata in node-owned neighborhood inputs. Preserve that observation boundary
  when adding graph-derived type annotations; do not merely delete the assertion.
  `tests/test_systura_viewer_detail_freshness.py` provides an existing example of
  retained working-state annotations beside HEAD detail after a failed read.

## 2026-11-17 — plan follow-up: pending attention

- Resolved the first follow-up in `plan.md` and scheduled pure checks in
  `steps.md`; no product behavior changed. Supporting layout and execution sections moved under `plan/` to keep each
  document below 1,000 words. `plan.md` remains the entry point.
- `viewer/presentation.mjs::priority` ranks every pending finding high. That
  existing finding priority is not the new attention-membership or neighborhood
  order rule; keep those calculations separate.
- Checked the CLI classifier and viewer contract against the table. Tests were
  not run for this planning-only change.

## 2026-11-17 — plan follow-up: neighborhood type availability

- Resolved the second follow-up and scheduled pure checks and rendering work.
  `viewer/app.mjs::show` currently refreshes list/membership inputs only when
  `graph.good` changes. `viewer/regions.mjs::prepareRegion` and `failRegion`
  retain that object while changing availability. The new type filter must
  observe those regional changes too, not only result identity.
- Review was limited to planning. No code, tests, design, decisions, or mockups
  changed. Product test execution remains unchecked; task notes suffice because
  no implemented feature or project structure changed.
- Validation: `git diff --check`, plan-link targets, plan section word limits,
  and completion of both follow-up checkboxes passed. Product tests were not run.

## 2026-11-17 — plan-review: ambiguity after follow-ups

- No new actionable ambiguity feedback. The revised plan resolves both prior
  ambiguity follow-ups.

## 2026-11-17 — plan-review: inconsistency after follow-ups

- No new actionable inconsistency feedback. The revised plan and steps remain
  consistent with the confirmed design, decisions, and existing behavior boundaries.

## 2026-11-17 — review handoff: graph focus

- `viewer/app.mjs::update` restores focus by searching only `button, summary`,
  using position and text. New graph links are not covered. During graph wiring,
  check focus after annotation-driven rerenders; a title or status change must
  not lose the focused endpoint or bundle. This is implementation context, not
  a new design follow-up.


## 2026-11-17 — slice 1a: attention inputs and baseline

- Added `edgeAttention`, `attentionSummary`, and `outgoingAttention` to the existing
  presentation module. No new component, dependency, read, route, or UI change.
  Inputs take the full freshness region so loading, waiting, stale, and failure
  changes remain visible even when the successful result is unchanged.
- An annotation keeps the exact CLI entry and its observation. Unavailable reads
  yield current unknown counts; old classifications exist only under `retained`
  with `stale: true`. Counts deduplicate source/kind/target; status ambiguity and
  pin disagreement remain unknown. Source retention considers outgoing edges only.
- Pure tests cover the pending table, exact matching, pin disagreement, duplicate
  entries, retained facts, failure, and outgoing counts. They assert values without
  mocks. Clojure standards were read; this slice changes JavaScript only.
- Verification: Node v26.12.0 baseline 83/83 passed; after changes 87/87 passed.
  Python 3.14.6 viewer baseline: 144 tests passed in 487.395 seconds using
  `python3 -m unittest discover -s tests -p 'test_systura_viewer*.py'`.
  The command exceeded the first tool wait; the same process completed successfully.
  Full CLI regression and new layout/keyboard checks remain for later slices.
- Next slice: use these inputs for multi-type/list filtering, then add graph-owned
  endpoint annotations and mode state. Group/rank/bundle fields are pure inputs;
  no renderer consumes them yet. Keep category priority separate from attention.
- Initial assertion inventory: browser neighborhood tests explicitly require a
  non-interactive SVG and hide it at narrow widths; those assertions must change.
  Preserve their arrows, parallel edges, cycle navigation, read order, and repository
  preservation checks. Layout tests cover 320 px long-value reachability; keyboard
  tests cover summary facets and evidence navigation. Complete renderer/facet/evidence
  inventory remains unchecked. No feature shift requires a working-state update.


## 2026-11-17 — slice 1b: list-filter inputs

- `listItems` now accepts a type array (empty means hide all), an `attention`
  filter, and a fourth argument for the full freshness region. It returns outgoing
  attention annotations for every source and an independent attention exclusion
  count. Missing freshness retains unknown outgoing sources, not incoming targets.
- Scalar type filters remain supported for the existing UI until slice 2 replaces
  its controls. Clearing to default filters restores all types and disables attention.
  No UI wiring, reads, dependencies, or components changed. Endpoint annotations
  and graph-mode state remain the next pure-input work.
- Verification: all 90 Node tests passed. New tests use real pure collaborators,
  with no mocks; they cover combined filters, absent selections, empty types,
  unchanged whole-graph counts, and unavailable/recovered freshness using the same
  successful result. Existing scalar-filter assertions retain their behavior checks.
  Python/browser checks were not repeated for this pure JavaScript slice.
- Clojure standards do not apply to these JavaScript changes. Task notes suffice;
  no implemented UI feature or project structure shift requires a state update.


## 2026-11-17 — slice 1c: endpoint annotations

- Added pure `endpointAnnotation` and `neighborhoodMembership` inputs in the
  existing presentation module. Annotations keep graph provenance and regional
  state separate from node-owned rows. Unavailable graphs supply neither retained
  titles nor types. Membership returns complete rows, visible rows, and per-side
  total/hidden/unknown counts; the selected center is unchanged.
- Tests use real region transitions and pure collaborators, without mocks. They
  cover parallel edges, absent endpoints, all types off, waiting/loading/stale/
  failed reads, and recovery with the same result object. Existing assertions
  against graph metadata in node-owned neighborhood endpoints remain unchanged.
- Verification: all 93 Node tests passed. Python and browser tests were not
  repeated for these unwired pure inputs. Bundle count checks remain scheduled
  for slice 3. No reads, routes, dependencies, or components changed; no Clojure
  files changed. Design remains unchanged. Task notes suffice for working state.
- Next: graph-mode state and the assertion inventory, then B2 UI wiring. Call
  membership on regional state changes, not just successful-result replacement.

## 2026-11-17 — slice 1d: graph interaction inputs

- Added pure graph state transitions and bundle-expansion lookup in the existing
  presentation module. Mode changes retain selection; top-level card navigation
  returns to neighborhood; map navigation keeps map mode. Expansion is independent
  by selected ID, direction, and kind. No component, dependency, or read changed.
- Wiring must pass `region.good` as the observation identity, not `good.result`
  or the full region. A new successful observation resets expansion, even if it
  reuses a result object. Loading/stale changes that retain `good` do not reset it.
  Annotation recomputation still follows the full region independently.
- Verification: all 96 Node tests passed without mocks. The first test run exposed
  an incorrect test call to `prepareRegion`; fixed its identity argument and reran
  the suite. Python/browser checks were not repeated for these unwired pure inputs.
- Next: complete the assertion inventory and begin B2 wiring. Bundle rendering
  and unknown-type counts remain in slice 3. Design is unchanged; task notes
  suffice because no UI feature or project structure changed. No Clojure changed.

## 2026-11-17 — slice 1e: assertion inventory

- Added `plan/assertion-inventory.md` with replacement locations and behavior
  checks to retain for shell, facets, neighborhood, keyboard, and evidence work.
  Next is slice 2. No product code, tests, dependencies, or components changed.
- Additional traps: the renderer fixture bans all anchors, including future
  application graph links; pending-evidence tests depend on list metadata tables
  and the graph being inside detail. Closed findings require explicit drawer/tab
  activation in keyboard tests, not programmatic clicks on hidden controls.
- Verification: 96 Node tests passed; `git diff --check` passed. Browser/Python
  suites were not repeated for this task-document-only slice. Design is unchanged;
  no new tests are needed until UI implementation. Clojure standards were read;
  no Clojure changed. Task notes suffice; no working-state feature shift occurred.

## 2026-11-17 — slice 2a: compact regional provenance

- Each read region now has one closed disclosure. Its summary retains requested,
  reported, and retained states, stale labels, and failure messages. Full failure
  detail and each observation's metadata remain separate inside the disclosure.
  Long summaries can wrap; final desktop sizing remains part of shell verification.
- No reads, routes, components, or dependencies changed. Existing disclosure
  preservation uses the same native details/summary controls. Next: B2 shell,
  then compact list/link rendering and evidence placement.
- Verification: 96 Node tests and the real-Chromium renderer test passed. Added
  state-based DOM checks for service versus CLI failures, retained provenance,
  closed disclosures, and literal hostile failure text; no mocks. Full browser
  flows and desktop/narrow measurements remain unchecked. Clojure standards were
  read; no Clojure changed. Task notes suffice; no working-state feature shift.


## 2026-11-17 — slice 2b: global/filter shell

- Moved existing controls and their unchanged IDs into full-width global/filter
  bars. Removed the 70rem cap; model-summary groups now wrap horizontally.
  Added explicit hidden handling and stacking below 1280 px. No read, route,
  dependency, component, or filter behavior changed.
- This is a partial shell, not the completed B2 layout. Content panes still use
  the old renderer; independent scrolling, graph/definition separation, drawer,
  and compact rows remain unchecked. Keep type-control migration together with
  the existing keyboard/facet assertion updates in the next slice.
- Verification: 96 Node tests passed. Real-Chromium layout, facet, and renderer
  tests passed (3 tests); the extended layout test then passed again. It checks
  full available bar width at 1440×900, removal of the width cap, hidden handling,
  and return to 320 px with long content. This does not prove no desktop page
  scroll. Full regression and keyboard verification remain for subsequent work.
- Tests use the real browser/service and state assertions, without mocks.
  Clojure standards were read; no Clojure changed. Design scope is unchanged.
  Task notes suffice for this partial layout; working-state orientation remains
  accurate and no new Systura component needs recording.


## 2026-11-17 — slice 2c: compact proposition rows

- List navigation is one line at desktop widths, with local horizontal scrolling
  for long values. Exact revision, lifecycle, and pending fields remain in a closed,
  ID-labeled disclosure. Narrow rows wrap. No metadata or hostile-text protection
  was removed; selected detail still shows the full fields.
- Outgoing attention marks use the full freshness region, including stale/failure
  changes with an unchanged successful result. Unknown counts are explicit and
  marks name the freshness observation. List rerenders use the existing focus and
  disclosure preservation boundary. Type/attention controls remain unwired.
- Verification: 96 Node tests and 7 real-Chromium renderer, layout, and pending
  evidence tests passed. The extended layout test passed again with compact-row
  measurements at 1440 px. Renderer checks cover closed exact metadata, absent
  freshness, known attention, and retained stale freshness without mocks.
- No reads, routes, dependencies, or components changed. Clojure standards were
  read; no Clojure changed. Full regression, final pane layout, and keyboard checks
  remain scheduled. No design deviation or new Systura choice. Task notes suffice
  for this partial UI change; working-state orientation remains accurate.


## 2026-11-17 — slice 2d: list filter controls

- Replaced the type select with three native checkboxes in the list header.
  Summary type buttons select one type; Clear all restores all three and clears
  attention. Attention includes unknown outgoing links, as specified by the pure
  inputs. Counts remain whole-graph exclusions and can overlap.
- Filter changes retain selection and node content. Existing regional freshness
  updates also recompute attention membership. Graph rendering still needs the
  type array in slice 3; this slice does not claim graph filtering.
- Verification: 96 Node tests and 6 real-Chromium facet, keyboard, layout, and
  renderer tests passed. Tests cover multiple/no types, attention, clear, native
  Space activation, accessible names, unchanged observations and exact read order.
  No mocks. One verification command named a nonexistent renderer test module;
  reran the correct module successfully. Full regression remains scheduled.
- No new reads, routes, dependencies, components, or design choices. Clojure
  standards were read; no Clojure changed. Task notes suffice for this partial UI
  change; working-state orientation remains accurate. Next: separate graph,
  definition, and links regions before the remaining B2 shell and drawer work.


## 2026-11-17 — slice 2e: separate node-owned rendering regions

- `renderDetail` accepts explicit `linksContainer` and `graphContainer` destinations.
  The app uses `#detail`, `#relationships`, and `#neighborhood`; the graph now
  precedes the definition. All three still use the same node observation. Default
  destinations keep the existing renderer consumers valid. No new component,
  dependency, read, route, or schema. Source-status and history remain separate.
- Membership annotations and evidence Close fallback now target relationships.
  Updated application test selectors without removing navigation, pin, pending,
  hostile-content, or evidence assertions. Added real-DOM split/replacement checks.
  Pane placement, compact links, evidence placement, and drawer remain next work.
- Verification: 96 Node tests and 13 focused real-Chromium tests passed. The full
  viewer Python run executed 144 tests in 572 seconds and reported 73 failures
  before the Close fallback assertion was updated. Most report old provenance
  disclosure assumptions; freshness timeout/read-order failures also need review.
  Two representative failures (`browser_app` separate provenance and `browser_empty`
  no invented provenance) reproduce in a clean archive of the starting HEAD.
  Do not treat the full suite as passing or all failures as baseline failures.
  Added an explicit follow-up in steps. Full CLI tests and final layout checks
  were not run. `git diff --check` passed.
- No design deviation or new Systura choice. Clojure standards were read; no
  Clojure changed. Tests use real collaborators and Chromium, not mocks. Task
  notes suffice; no project structure or completed feature shift requires state.md.


## 2026-11-17 — slice 2f: compact-provenance regression repair

- Updated four browser flows for one disclosure with separate labeled reported
  and retained metadata sections. Initial loading checks now forbid invented
  metadata, not the request-summary disclosure. Collapsed-state checks inspect
  the visible summary. No product behavior or design scope changed.
- The hostile-content flow rejected the new type/attention checkboxes. It now
  permits exactly four checkboxes in the read-only filter locations; judgment,
  write, editing, hostile-content, network, and preservation checks remain.
- Verification: 96 Node tests passed. Seven focused real-Chromium flows passed:
  app, empty, history app, observations, detail freshness, catalog sequence, and
  hostile content. The hostile flow first failed on its obsolete checkbox ban;
  it passed after repair. No mocks or Clojure changes.
- Next: remaining B2 pane placement and regression repairs. These focused runs
  do not resolve or explain all 73 failures from the prior full run. The broad
  repair checklist item stays open; full regression remains scheduled. No new
  component, dependency, API, or Systura choice. Design remains synchronized
  without changes; task notes suffice for working-state orientation.


## 2026-11-17 — slice 2g: failure/recovery regression repair

- Repaired the shared browser failure scenarios to compare observation metadata,
  not the disclosure summary that changes when a result becomes stale. Tests now
  require one closed disclosure, separate real CLI/retained metadata, and a visible
  failure code. Service failures still must not invent CLI provenance.
- Verification: reproduced the old retained-provenance failure, then passed all
  19 failure/recovery tests (including their parameterized cases), 3 freshness/
  evidence flows, 21 ordering tests, and 96 Node tests. Existing real-service,
  real-Chromium, repository-preservation, and recovery assertions remain. No mocks.
- No product code, reads, dependencies, components, or design choices changed.
  Clojure standards were read; no Clojure changed. Task notes suffice for working
  state. Next: remaining B2 panes; repeat the full viewer suite before claiming
  all earlier failures resolved. Focused runs did not reproduce timeout/order
  failures and do not establish their cause in the earlier full run.


## 2026-11-17 — slice 2h: full viewer regression repair

- The full viewer run found two remaining failures: keyboard exploration and
  occurrence choice still searched for relationship controls inside `#detail`.
  Updated those selectors to `#relationships`, including evidence Close focus
  checks. No product behavior changed; keyboard activation, visible focus,
  accessibility-tree, and repository-preservation assertions remain intact.
- Verification: initial full run had 2 failures in 144 tests; all 3 focused
  keyboard tests then passed. A second full run passed all 144 viewer Python
  tests in 491.635 seconds; all 96 Node tests passed. Tests use real Chromium,
  service, and CLI collaborators without mocks. No Clojure files changed.
- Next: remaining B2 panes, compact links, evidence placement, and drawer.
  This resolves the earlier viewer regressions at the current layout only;
  full CLI regression and final B2 acceptance measurements remain unchecked.
  No dependencies, components, API, or design choices changed. Task notes
  suffice; working-state orientation has no feature or structure change.


## 2026-11-17 — slice 2i: evidence in the definition slot

- Evidence now replaces only `#detail` below the graph. Inspect focuses its
  heading; Close restores the definition and the matching opener, or its owning
  region if the opener was removed. Native ancestor disclosures reopen before
  focus restoration. No modal trap, new component, dependency, or read change.
- Next: keep Close restoration aware of drawer tabs and collapsed side panes
  when those controls are added. The current regions have neither. Complete B2
  pane placement, compact links, and drawer work remain open.
- Verification: 96 Node tests and 4 real-Chromium keyboard/layout tests passed.
  The occurrence smoke checks focus entry, definition replacement, graph retention,
  restoration, and 320 px evidence reachability. Existing keyboard checks retain
  agreement, occurrence choice, replaced/missing openers, and repository preservation.
  No mocks. Full regression and final desktop measurements were not repeated.
- Design scope and project choices are unchanged. Clojure standards were read;
  no Clojure changed. Task notes suffice for this partial layout change; working
  state has no completed feature or structure shift.


## 2026-11-17 — slice 2j: three content panes

- Placed links/history in the right pane, with graph and definition in separate
  scrolling center slots. Narrow layouts retain document flow and all existing
  action IDs. No reads, dependencies, components, or domain behavior changed.
- The content height is temporarily 65vh. Findings still use document flow;
  the drawer slice must replace this with remaining-viewport sizing. This slice
  does not establish no desktop page scroll. Evidence focus tests still pass.
- Verification: 96 Node tests and 4 real-Chromium layout/keyboard tests passed.
  Layout assertions cover three columns, independent scroll containers, separate
  graph/definition space, and 320 px long values, history, and evidence. No mocks.
  Full regression and final desktop measurements remain scheduled. Clojure
  standards were read; no Clojure changed. Design and plan reflect the partial
  shell. Task notes suffice; no new component or completed feature shift requires
  a Systura record or working-state update.


## 2026-11-17 — slice 2k: compact links and graph titles

- Relationship navigation is compact; exact direction, pin, and meaning stay in
  closed disclosures. Graph titles and their full observation/state are separate
  annotations. Every show pass updates titles, including stale/failure changes
  and recovery with the same successful result. No new reads or dependencies.
- This is a partial compact-links slice: freshness marks and attention-first
  grouping remain unchecked. Existing evidence buttons remain outside disclosures.
  No new component or project choice; design and plan retain the remaining work.
- Verification: 96 Node tests, the real-Chromium renderer test, three keyboard
  flows, and the narrow layout test passed. The first command named two nonexistent
  test modules; corrected the names. Layout then exposed flex-item overflow with
  long endpoints; added minimum-width and wrapping rules and reran it successfully.
  Tests use real collaborators, not mocks. Full regression and final desktop
  measurements remain scheduled. Clojure standards were read; no Clojure changed.
- Next slice must add freshness annotation/grouping without moving source-status
  facts into node-owned fields. Task notes suffice for this partial UI change;
  no completed feature or structure shift requires a working-state update.


## 2026-11-17 — slice 2l: links-pane attention

- Links now use Needs attention, Unknown, and Other groups per direction, ordered
  by the existing freshness ranks, kind, and endpoint. Node facts and exact pins
  remain unchanged in disclosures; status-all provenance and retained annotations
  are separate. Every show pass recomputes attention, including failure/stale
  changes and recovery with the same successful result.
- Existing rows move between groups instead of rebuilding controls. Open
  disclosures and keyboard focus survive moves. No new reads, dependencies,
  components, or project choices. Design scope is unchanged. Next: findings
  drawer, closed summary, and remaining-viewport sizing; keep evidence Close
  restoration aware of drawer visibility.
- Verification: all 96 Node tests, the real-Chromium renderer test, three keyboard
  flows, and the narrow layout test passed. Added DOM checks for grouping,
  unavailable freshness, recovery, complete links, provenance, and focus retention.
  No mocks; no Clojure changed. Full regression and final desktop measurements
  remain scheduled. Task notes suffice; no completed feature or structure shift
  requires a working-state update.


## 2026-11-17 — slice 2m: findings attention summary

- Added `findingsAttention` in the existing presentation module. Totals use only
  status-all entries, deduplicate edge identities, and keep ambiguous edges unknown.
  Unavailable reads have no current counts, including empty retained results.
  Old counts are explicitly retained/stale. The app updates the summary on every
  show pass; recovery with the same result restores current counts.
- Next: move `#findings-attention-summary` into the closed drawer header when
  adding tabs and viewport sizing. The summary currently precedes the separate
  finding streams; drawer, category controls, and evidence focus behavior are unchanged.
- Verification: 98 Node tests and the real-Chromium empty-model/refresh flow
  passed. Added pure state assertions and browser checks for waiting versus valid
  zero counts without mocks. Full regression and layout checks remain scheduled.
  No reads, routes, dependencies, components, or design choices changed. Clojure
  standards were read; no Clojure changed. Task notes suffice for this partial
  UI change; no completed feature or structure shift requires a state update.


## 2026-11-17 — slice 2n: drawer group inputs

- `findingsAttention` now supplies `groups` and `retainedGroups`, each with
  separate attention and unknown rows. Null means unavailable; empty arrays mean
  a valid empty group. Rows retain exact entries and the freshness observation;
  ambiguous identities remain one unknown row without an arbitrary entry.
- The next drawer slice must render retained groups only as stale, using the
  returned state and observation. Groups exclude known non-attention entries;
  the existing Freshness tab inputs and CLI category counts remain unchanged.
  Ordering is rank, kind, source, then target. No UI wiring is claimed here.
- Verification: all 100 Node tests passed. New state-based tests use real pure
  collaborators without mocks and cover pending cases, ambiguity, waiting/loading,
  stale/failure retention, recovery with the same result, and empty results.
  Browser/Python checks were not repeated for these unwired pure inputs.
- No component, dependency, read, route, or project choice changed. Clojure
  standards were read; no Clojure changed. Design and plan reflect the partial
  drawer work. Task notes suffice; no feature or structure shift requires state.md.


## 2026-11-17 — slice 2o: attention group rendering

- Added attention group rendering in the existing renderer and wired it to the
  full freshness region. Exact facts use native disclosures; ambiguous identities
  show no arbitrary entry. Unavailable groups do not become empty groups; retained
  groups and their provenance are explicitly stale. Source/target buttons use
  existing selection. No reads, dependencies, components, or schema changed.
- Next: move the attention region and summary into the closed drawer, add tabs,
  and replace interim viewport sizing. The new region is still in document flow.
  Evidence controls remain in the complete Freshness stream; this view adds only
  endpoint navigation. No new evidence Close location is needed for this slice.
- Verification: all 100 Node tests and the real-Chromium renderer check passed.
  DOM assertions cover exact facts, navigation, ambiguity, unavailable versus
  empty state, retained labels, and same-result recovery, without mocks. Full
  browser regression and final layout checks remain scheduled. Clojure standards
  were read; no Clojure changed. Design and plan describe the partial drawer.
  Task notes suffice; no completed feature or structure shift requires state.md.


## 2026-11-17 — slice 2p: closed findings drawer

- Wrapped the existing finding regions in a native details drawer, closed by
  default. Its summary contains the existing freshness-only attention summary.
  Existing evidence Close logic opens ancestor disclosures, so it also reveals
  a findings opener after the drawer closes. No new reads, dependencies,
  components, or project choices.
- Next: add the three tabs and their visibility restoration to evidence Close,
  then replace 65vh sizing. The open drawer still uses document flow; no desktop
  no-scroll claim is made. Category controls and observations are unchanged.
- Verification: 100 Node tests and four real-Chromium layout/keyboard tests
  passed. The three keyboard tests passed again after adding the closed-drawer
  evidence restoration check. Tests use real browser/service/CLI collaborators,
  not mocks. Full regression and final layout measurements remain scheduled.
  Clojure standards were read; no Clojure changed. Design and plan reflect this
  partial drawer slice. Task notes suffice; no completed feature or structure
  shift requires a working-state update.


## 2026-11-17 — slice 2q: findings tabs

- Added native buttons with tab semantics and roving focus. Arrow keys wrap;
  Home/End select the first/last tab. Tab changes only panel visibility, so
  category filters, counts, and observations remain separate and unchanged.
  Evidence Close now reveals its owning tab before restoring focus.
- Verification: all 100 Node tests and three real-Chromium keyboard flows passed.
  The first browser run used Tab to reach inactive tabs; corrected tests to use
  arrow keys, as required by roving focus. Tests cover category persistence and
  Close after a tab change and drawer closure, without mocks.
- Next: remaining-viewport sizing and final layout checks. Full regression was
  not repeated; other browser flows may need explicit tab activation. No reads,
  dependencies, components, or project choices changed. Clojure standards were
  read; no Clojure changed. Task notes suffice for this partial layout change;
  no completed feature or structure shift requires a working-state update.


## 2026-11-17 — slice 2r: remaining-viewport sizing

- Desktop main now allocates the remaining viewport to the three panes. The
  drawer scrolls within 30vh; global/filter bars each scroll above 25vh so long
  expanded provenance cannot remove the graph and definition. Below 1280 px,
  document scrolling remains unchanged. No reads, dependencies, or components changed.
- Verification: 100 Node tests, the real-Chromium layout test, and three keyboard
  flows passed without mocks. Layout checks cover 1440×900 with open/closed
  findings, populated long values, expanded provenance, visible center slots,
  and return to 320 px. Full regression and model-scale measurements remain open.
- Next: finish regional wiring verification, then interactive neighborhood work.
  No design deviation or new project choice. Clojure standards were read; no
  Clojure changed. Task notes suffice; no completed feature or structure shift
  requires a working-state update.


## 2026-11-17 — slice 2s: regional wiring verification

- Verified existing full-region attention wiring. The real-service findings flow
  now checks current counts in the closed drawer and unavailable/current versus
  retained-stale counts after a failed refresh. Findings evidence flows explicitly
  reveal the drawer and Freshness tab before Inspect. Read-order and repository
  preservation assertions remain unchanged.
- Verification: 100 Node tests and five real-Chromium renderer, facets, findings,
  evidence, and layout tests passed, without mocks. The first new count assertion
  incorrectly treated pending with a matching committed pin as attention; corrected
  it to two attention links after checking the fixture and classification table.
  Full regression remains in slice 5. No Clojure files changed.
- Next: slice 3 pure neighborhood ordering, bundles, and wrap thresholds. No product
  changes, dependencies, components, or new project decisions in this pass. Design
  scope is unchanged. Task notes suffice; no working-state feature shift occurred.


## 2026-11-17 — slice 3a: pure neighborhood layout

- Added `neighborhoodLayout` to the existing presentation module. It composes
  node-owned membership with separate freshness annotations, then orders, bundles,
  and assigns row/column positions per side. Bundles retain constituent rows,
  exact status counts (including pending), and unknown-type counts. Expansion
  uses the existing selection/direction/kind state. No renderer consumes it yet.
- Next: render these inputs as selectable nodes and bundle controls. Pass full
  graph/freshness regions so unavailable annotations stay unknown; keep complete
  links and selected center independent of filtering. Positions describe slots,
  not pixels; fixed readable sizes remain renderer work.
- Verification: all 104 Node tests passed without mocks. New checks cover 6/7
  bundling, 8/9 wrapping, side/kind expansion, mixed pending/fresh bundles, failed
  freshness, unknown types, parallel edges, cycles, and hidden center type. The
  first run exposed a test fixture with the wrong status result shape; corrected
  it to dependencies/addresses and reran successfully. `git diff --check` passed.
- Browser/Python checks were not repeated for these unwired pure inputs. No reads,
  routes, dependencies, components, or project choices changed. Clojure standards
  were read; no Clojure changed. Design and plan reflect this slice. Task notes
  suffice; no completed UI feature or structure shift requires state.md.


## 2026-11-17 — slice 3b: neighborhood DOM renderer

- Added `renderNeighborhoodLayout` in the existing renderer. It consumes the pure
  slot layout and exposes native endpoint and bundle controls, directed text
  arrows, fixed-width slots, focus/hover title text, and separate graph/freshness
  disclosures. Bundle counts retain exact statuses and unknown types.
- This renderer is not yet consumed by the app. Next: wire regional updates,
  selection and expansion state, then replace the old diagram and its obsolete
  assertions. The application must retain node provenance and restore focus across
  presentation updates. No reads, routes, dependencies, or components changed.
- Verification: all 104 Node tests and the real-Chromium renderer check passed.
  DOM checks cover navigation, direction, compact columns, unknown causes, and
  bundle identity/counts without mocks. CSS layout, focus-visible titles, keyboard
  activation, and full regression remain unverified for the new renderer.
  Clojure standards were read; no Clojure changed. No new project choice or design
  deviation. Task notes suffice for this unwired change; state.md remains accurate.


## 2026-11-18 — slice 3c: native graph links

- The standalone neighborhood renderer now uses native endpoint links with a
  constant local fragment and intercepted selection. Authored IDs never become
  URLs. Endpoint and bundle controls expose stable graph identities for the next
  application focus-restoration slice. No new component, dependency, or read.
- Verification: 104 Node tests and the real-Chromium renderer test passed without
  mocks. DOM checks cover focus, selection without fragment navigation, and stable
  endpoint identity after replacement. Application wiring, CSS measurements, and
  integrated keyboard navigation remain unchecked; this is not a completed graph UI.
- Next: include anchors in application focus restoration and prefer graph-control
  identity over position/text when annotations change. Wire full regional inputs
  and expansion state before replacing the old diagram assertions. No Clojure
  changed; its standards were read. Design scope and project choices are unchanged.
  Task notes suffice; no completed feature or structure shift requires state.md.


## 2026-11-18 — slice 3d: graph focus restoration

- Application render boundaries now use `preserveRenderInteraction` in the existing
  renderer. Links join buttons and summaries; graph controls restore focus by
  identity, not label or position. Removed graph controls fall back to their region.
  Existing disclosure and non-graph focus behavior remains unchanged.
- Verification: 104 Node tests, the real-Chromium renderer test, and three keyboard
  flows passed without mocks. New DOM checks cover changed endpoint labels/order,
  changed bundle counts, and removed endpoints. An initial keyboard discovery
  pattern matched no tests; the corrected module passed all three.
- Next: wire the neighborhood renderer and full regional inputs, then verify
  integrated graph navigation and CSS. Full regression was not repeated. No reads,
  dependencies, components, or project choices changed. Clojure standards were read;
  no Clojure changed. Design scope is unchanged. Task notes suffice; no completed
  feature or structure shift requires a working-state update.


## 2026-11-18 — slice 3e: neighborhood style verification

- The real-DOM renderer fixture now loads packaged CSS. It verifies full graph
  titles on keyboard focus, meaningful compact-link names, visible focus, fixed
  12rem node widths, non-overlapping two-column rows, and local scrolling within
  a 288 px pane. No product change was needed; no new component or dependency.
- Verification: all 104 Node tests and the real-Chromium renderer test passed,
  without mocks. This is standalone renderer evidence, not integrated graph
  navigation or a final 320 px page check. Full regression was not repeated.
- Next: wire the renderer and full regional inputs into the application, then
  replace obsolete diagram assertions. Design and project choices are unchanged.
  Clojure standards were read; no Clojure changed. Task notes suffice because no
  completed feature or project structure changed.


## 2026-11-18 — slice 3f: application neighborhood wiring

- The app now renders the interactive neighborhood from node-owned detail and
  full graph/freshness regions. Type changes recompute it without reads. Bundle
  expansion resets on selection or successful observation replacement, not stale
  transitions. `renderDetail` accepts a null graph destination to omit its legacy
  diagram; existing callers retain the default. No component or dependency added.
- Verification: 104 Node tests and six real-Chromium neighborhood, renderer,
  layout, and keyboard tests passed (three keyboard flows). Initial integration
  passed the legacy diagram shape instead of detail inputs; corrected it. The
  narrow layout assertion now permits controls inside the bounded local graph
  scroller, as required by the design. No mocks or Clojure changes.
- Next: integrated graph keyboard/bundle and filter checks, remaining legacy
  diagram selectors, then overview modes. Full regression was not repeated.
  Existing keyboard flows pass but do not prove new graph keyboard activation.
  No design choice changed; Systura handoff remains scheduled in slice 5.


## 2026-11-18 — slice 3g: graph keyboard and filter smoke checks

- Extended the existing real-Chromium keyboard flow with native graph-link Enter
  activation, visible focus, accessible endpoint name, and Back. Extended the
  neighborhood flow with per-side type exclusions, selected-center retention,
  retained evidence controls, and parallel-edge restoration in Working and HEAD.
- Verification: 104 Node tests and four browser tests passed (neighborhood and
  three keyboard flows). Tests use real browser/service/CLI collaborators, not
  mocks. No product, dependency, component, or read changes; no Clojure changed.
- Selector audit found an app evidence test that still expects SVG center metadata.
  Repair remains explicit in steps; do not remove its revision/lifecycle/pending
  checks. Observation tests use the supported standalone legacy renderer and
  should retain their assertions. Bundle keyboard coverage remains next work.
- Design scope is unchanged. Full regression was not run. Task notes suffice
  because this test-only slice changes no feature or project structure.


## 2026-11-18 — slice 3h: evidence graph assertions

- Replaced the application evidence test's obsolete SVG labels with the compact
  selected-center identity. Exact revision, lifecycle, pending flag, and named
  pending states are compared between the list disclosure and definition. The
  standalone legacy renderer checks remain unchanged.
- Verification: all 104 Node tests and all five real-Chromium pending-evidence
  tests passed. Working/HEAD attribution, literal adverse notes, stale-kind
  questions, changed pins, fixed evidence reads, and repository preservation
  remain covered without mocks. No product code or Clojure changed.
- Next: integrated bundle keyboard coverage, then overview modes. Full regression
  remains open. No component, dependency, read, or design choice changed; task
  notes suffice because this test-only slice has no feature or structure shift.


## 2026-11-18 — slice 3i: integrated bundle keyboard checks

- Added one real-Chromium bundle smoke flow with nine Refines children. Space
  and Enter expand the bundle; all nine links remain in the links pane. Expansion
  keeps selection and observations and adds no API reads. Navigation and Back
  reset expansion. No mocks, dependencies, components, or read changes.
- The check found that the app's neighborhood destination could not receive
  fallback focus after its bundle button was removed. Added `tabindex="-1"`;
  focus now returns to that region, then Tab reaches an expanded endpoint.
- Verification: 104 Node tests and all four browser keyboard tests passed. The
  strengthened bundle read/count assertions then passed again. Initial runs
  exposed an incorrect test selector and the focus bug above. No Clojure changed;
  its standards were read. Full regression and final layout checks remain open.
- Next: finish the neighborhood status legend and remaining integration checklist,
  then overview modes. Design scope is unchanged. No new Systura choice; task
  notes suffice because this fix adds no feature or project structure.


## 2026-11-18 — slice 3j: neighborhood status legend

- Added a wrapping status legend with the same dashed, dotted, and solid styles
  as graph rows. Text distinguishes attention, unknown, pending-match, fresh, and
  non-reviewable links; bundle counts remain explicit. No reads, components,
  dependencies, or project choices changed.
- Verification: all 104 Node tests, the real-Chromium renderer check, and the
  existing browser layout check passed without mocks. DOM checks compare computed
  line styles and verify the unavailable-freshness row against the legend. Full
  regression and final model-scale measurements remain open. No Clojure changed;
  its standards were read.
- Slice 3 is complete. Next: full-graph refinement roots and cycle-safe scopes
  for top-level cards, before filtering. Design and plan retain that scope.
  Task notes suffice; this legend adds no feature or structure shift that changes
  working-state orientation. Systura decision reconciliation remains in slice 5.


## 2026-11-18 — slice 4a: top-level scope inputs

- Added `topLevelScopes` in the existing presentation module. Roots come from
  the full graph before filtering. Iterative visited sets count unique refining
  requirements, including retired descendants, through diamonds and cycles.
  Incoming addresses/depends-on sources count once; attention edges retain
  separate freshness annotations and unknown counts. No renderer consumes this yet.
- Verification: all 106 Node tests passed without mocks. New pure checks cover
  roots before filtering, multiple parents, cycles, retired nodes, missing parents,
  cross-entity sources, duplicate links, and unavailable freshness. Browser/Python
  checks were not repeated for these unwired pure inputs. No Clojure changed;
  its standards were read. No dependency, component, read, or project choice changed.
- Next: filter these root cards by list membership without recomputing scopes;
  render known attention with unknown counts, never as a complete zero on failure.
  Card selection must use existing selection and switch to neighborhood. Design
  scope is unchanged. Task notes suffice; no feature shift requires state.md.


## 2026-11-18 — slice 4b: filtered top-level card inputs

- Added `topLevelCards` in the existing presentation module. It groups full-model
  scopes by entity after applying list membership. Total/visible/hidden counts
  count roots, not all propositions. Empty-model, no-roots, and no-match remain
  distinct. Hidden descendants and incoming sources still contribute to scopes.
- Verification: all 108 Node tests passed without mocks. Added pure checks for
  combined filters, attention membership, all types off, input-order independence,
  unchanged scope counts, and empty states. Browser/Python tests were not repeated
  for these unwired inputs. No Clojure changed; its standards were read.
- Next: render these groups and counts, keep freshness unknown counts explicit,
  then wire card selection to neighborhood mode. No reads, dependencies,
  components, or project choices changed. Design scope is unchanged. Task notes
  suffice because no implemented UI feature or project structure changed.


## 2026-11-18 — slice 4c: top-level card renderer

- Added `renderTopLevelCards` in the existing renderer. Native links expose stable
  graph identities and emit root IDs; the app must switch to neighborhood on card
  selection. Full-model counts and unknown attention remain explicit. Each card
  keeps separate freshness facts and retained annotations in a disclosure.
- Verification: all 108 Node tests and the real-Chromium renderer check passed,
  without mocks. DOM checks cover filtered scope counts, literal hostile values,
  native focus and accessible names, selection, and distinct empty states. No
  application wiring or integrated mode navigation is claimed. Full regression
  and final layout measurements remain open.
- Next: wire cards and mode controls with graph-region provenance and explicit
  unavailable states. No reads, dependencies, components, or project choices
  changed. Clojure standards were read; no Clojure changed. Design scope is
  unchanged. Task notes suffice for this unwired renderer; no feature or structure
  shift requires a working-state update.


## 2026-11-18 — slice 4d: application top-level cards

- Added a native two-mode control and wired cards to existing selection. Card
  selection returns to neighborhood and focuses that region. Overview uses full
  graph-region provenance, including retained-state labels; no successful graph
  shows an explicit unavailable message. No reads, dependencies, or components added.
- Verification: all 108 Node tests and two real-Chromium neighborhood/layout tests
  passed without mocks. The existing smoke now covers Working/HEAD card navigation,
  root filtering, native focus, definition retention, and unchanged node-read order.
  Full regression and explicit overview failure/recovery smoke remain open.
- Next: add model-map layout and its third mode option, then widening. The current
  control intentionally exposes only implemented modes. No Clojure changed; its
  standards were read. Design scope and project choices are unchanged. Task notes
  suffice; working-state orientation already lists overview work as incomplete.


## 2026-11-18 — slice 4e: fixed map coordinates

- Added `modelMapLayout` in the existing presentation module. Iterative reachability
  collapses refinement cycles for level calculation only; longest-parent levels
  retain every original node and edge. Coordinates use the full graph, fixed
  wrapped slots, and entity size/name ordering. No renderer consumes them yet.
- Verification: all 111 Node tests passed without mocks. New pure checks cover
  cycles, missing endpoints, multiple parents, numeric levels above nine, retired
  nodes, input order, fixed wrapping, and filter membership. Selection and width
  are absent from the coordinate API. Browser/Python checks were not repeated
  for these unwired inputs; integrated width/selection checks remain open.
- Next: render filtered nodes without repacking, then visible-endpoint edges and
  separately attributed freshness annotations. The layout returns original edges,
  including missing endpoints; the renderer must omit edges without visible ends.
  No reads, dependencies, components, or project choices changed. Clojure standards
  were read; no Clojure changed. Task notes suffice because no implemented UI
  feature or project structure changed.


## 2026-11-18 — slice 4f: map display inputs

- Added `modelMap` in the existing presentation module. It preserves full-model
  canvas bounds and slots, filters edges to visible endpoints, and annotates nodes
  and edges with selection and separate freshness facts. Outgoing attention counts
  include hidden targets; a hidden selection is not forced into the map.
- Verification: all 113 Node tests passed without mocks. New checks cover parallel
  kinds, self-loops, missing endpoints, hidden targets/selection, failed retained
  freshness, empty states, unchanged coordinates, and input preservation.
  Browser/Python checks were not repeated for these unwired pure inputs. No
  Clojure changed; its standards were read.
- Next: consume these inputs in the map DOM renderer, with native node links,
  status text/styles, and separate graph/freshness provenance. Keep empty clusters
  and canvas bounds when filtering; do not repack. No dependency, component, read,
  or project choice changed. Design scope is unchanged. Task notes suffice because
  no implemented UI feature or project structure changed.


## 2026-11-18 — slice 4g: map node renderer

- Added standalone `renderModelMap` in the existing renderer. Native node links
  retain full-model pixel positions and canvas bounds after filtering. Selection,
  full focus-visible titles, outgoing attention/unknown counts, and empty states
  are explicit. The caller owns graph provenance and selection mode behavior.
- Verification: all 113 Node tests and the real-Chromium renderer check passed
  without mocks. DOM checks cover literal hostile values, focus, selection,
  unknown attention, hidden counts, and unchanged filtered positions/bounds.
  Full regression and application keyboard/narrow measurements were not run.
- Next: render visible-endpoint edges with direction, status styles/text, and
  separate freshness facts before app wiring. No new read, dependency, component,
  or project choice. Clojure standards were read; no Clojure changed. Design
  scope is unchanged. Task notes suffice for this unwired renderer; no completed
  feature or project structure shift requires a working-state update.


## 2026-11-18 — slice 4h: map edge renderer

- The standalone map now draws directed visible-endpoint edges behind nodes.
  Selected links are emphasized; dashed/dotted/solid styles and text distinguish
  attention, unknown, and other states. Native disclosures retain exact graph
  edges and separate freshness facts. Self-loops and parallel kinds remain drawn.
- Verification: 113 Node tests and the real-Chromium renderer check passed without
  mocks. New DOM checks cover selection emphasis, status styles, hidden endpoints,
  direction, provenance, parallel kinds, and self-loops. The first check expected
  “unavailable” instead of the actual “Freshness not loaded”; corrected it.
  Full regression and integrated layout/keyboard checks were not run.
- Next: wire the third mode and preserve map mode on selection, then widening.
  No reads, dependencies, components, or project choices changed. Clojure standards
  were read; no Clojure changed. Design scope is unchanged. Task notes suffice
  for this unwired renderer; no feature or structure shift requires state.md.


## 2026-11-18 — slice 4i: application model map

- Wired the third mode to the existing map renderer and graph-region provenance.
  Map selection uses the existing selection action and retains map mode. Selected
  ID is a render input, so highlights update without changing coordinates. No
  reads, routes, dependencies, components, or project choices changed.
- Verification: all 113 Node tests and two real-Chromium neighborhood/layout tests
  passed without mocks. The existing smoke now covers Working/HEAD map navigation,
  native focus, filtering and selection coordinate stability, definition updates,
  and unchanged node-read order except the requested map selection. This does not
  establish keyboard activation or overview failure/recovery behavior.
- Next: integrated keyboard and unavailable/retained overview checks, then widening.
  Full regression and final measurements remain open. Clojure standards were read;
  no Clojure changed. Design scope is unchanged. Task notes suffice; working-state
  orientation still correctly lists overview work and final verification as open.


## 2026-11-18 — slice 4j: overview keyboard smoke

- Extended the existing real-Chromium keyboard flow with native mode selection,
  unchanged observations and selection on mode changes, map Enter activation,
  visible focus, outgoing-attention naming, selected-node marking, and Back.
  Map selection stays in map mode. No product change was needed.
- Verification: all 113 Node tests and the keyboard exploration flow passed
  without mocks. No Clojure changed; its standards were read. Full regression,
  overview failure/recovery, and widening remain open. No read, dependency,
  component, or project choice changed.
- Next: reuse the existing loading/offline/recovery smoke for overview states,
  then implement widening. Design scope is unchanged. Task notes suffice because
  this test-only slice has no feature or project structure shift.


## 2026-11-18 — slice 4k: overview loading and empty states

- Extended the existing real-Chromium empty-model flow for both overview modes.
  The real response barrier verifies unavailable content with loading provenance;
  successful reads, search, and refresh show a valid empty model. Mode changes
  preserve graph observations and do not invent nodes or selection.
- Verification: all 113 Node tests and the browser empty-model flow passed,
  without mocks. No product code, reads, dependencies, components, or project
  choices changed. Clojure standards were read; no Clojure changed. Full
  regression and stale/failed overview recovery checks remain open.
- Next: extend the existing failure/recovery smoke, then implement widening.
  Design scope is unchanged. Task notes suffice because this test-only slice
  changes no feature or project structure.


## 2026-11-18 — slice 4l: overview failure and recovery

- Extended the existing failure smoke for both overview modes. It checks retained
  nodes, exact graph metadata, explicit stale/failure state, selected definition,
  map selection, and recovery. Mode changes preserve the graph observation.
  Existing real-service read-order and repository-preservation checks remain.
- Verification: 113 Node tests and four real-Chromium failure/recovery flows
  passed (unavailable CLI, busy CLI, disconnection, timeout). After strengthening
  map-selection assertions, the unavailable-CLI flow passed again. No mocks,
  product changes, dependencies, components, or new project choices. Clojure
  standards were read; no Clojure changed. Full regression was not run.
- Next: Widen graph and restore rails, including evidence Close visibility and
  focus restoration. Design scope is unchanged. Task notes suffice because this
  test-only slice changes no feature or project structure.


## 2026-11-18 — slice 4m: graph width and restore rails

- Widen hides both side panes without rebuilding content. Either labeled rail
  restores both panes and focuses the width control. Evidence Close restores a
  hidden links pane before focusing its opener. Narrow rails stay in document
  flow; desktop rails use vertical labels. No reads, dependencies, components,
  or new project choices changed.
- Verification: 113 Node tests and six real-Chromium layout, neighborhood, and
  keyboard tests passed without mocks. Extended existing checks for desktop width,
  narrow rails, selection/content retention, stable map positions, and evidence
  Close. Native keyboard activation of the new controls remains an explicit
  follow-up; existing keyboard flows passed unchanged. Full regression was not run.
- Next: width-control keyboard smoke, then slice 5 verification and handoff.
  Clojure standards were read; no Clojure changed. Design and plan reflect this
  slice. Task notes suffice until final feature verification updates working state.


## 2026-11-18 — slice 4n: width-control keyboard smoke

- Extended the existing real-Chromium keyboard flow for Widen graph and both
  restore rails. Enter/Space activation, accessible rail names, visible focus
  restoration, selection, map positions, and unchanged observations pass.
- Verification: all 113 Node tests and the keyboard exploration flow passed
  without mocks. No product changes, reads, dependencies, components, or project
  choices. Clojure standards were read; no Clojure changed. Full post-layout
  regression and final model-scale measurements remain open.
- Next: slice 5 regression, layout measurements, documentation, and Systura
  handoff. Design scope is unchanged. Task notes suffice because this test-only
  slice changes no feature or project structure.


## 2026-11-18 — slice 5a: full regression verification

- The first full Python run found two test failures. Evidence Close correctly
  restored B's incoming control, but attention sorting put C first. The test now
  finds the exact edge identity. The detail-freshness flow now waits for final
  status-all failure before reporting, so Chromium does not stop mid-sequence.
  Exact read-order and focus assertions remain; no product behavior changed.
- Verification: 113 Node tests passed. Both repaired real-Chromium tests passed
  separately, then all 408 Systura Python tests passed in 754.043 seconds in the
  foreground. This includes existing preservation, identity, hostile-content,
  HTTP policy, and write-safety checks. No mocks or dependencies added.
  `git diff --check` passed. Clojure standards were read; no Clojure changed.
- Next: final model-scale desktop/narrow measurements and keyboard acceptance
  review, documentation, and Systura decision reconciliation. No manual checks
  were performed in this pass; automated regression is not full conformance.
  Design scope and project choices are unchanged. Task notes suffice because
  this test-only slice changes no feature or project structure.


## 2026-11-18 — slice 5b: narrow overview reachability

- Extended the existing layout smoke to include native links, all three modes,
  restore rails, and selection retention across 320×800 and 1440×900 resizing.
  It found page overflow from unbroken top-level card IDs/titles. Added wrapping
  for those links; fixed map and neighborhood nodes still scroll locally.
- Verification: the initial browser run failed on top-level page overflow. After
  the CSS fix, the real-Chromium layout test and all 113 Node tests passed without
  mocks. The layout flow retains long definitions, exact revisions, history,
  evidence, expanded provenance, and repository-preservation checks.
- Next: final model-scale measurements and keyboard acceptance review, then docs
  and Systura handoff. This is automated two-node fixture evidence, not manual
  inspection or model-scale measurement. Full Python regression was not repeated
  after this CSS change. No dependencies, components, reads, or project choices
  changed. No Clojure changed; its standards were read. Task notes suffice because
  this corrective slice adds no feature or project structure.


## 2026-11-18 — slice 5c: user guide

- Updated the viewer guide for B2 panes, graph modes, multi-select types, outgoing
  attention, bundles, drawer tabs, width rails, narrow scrolling, and evidence
  placement. Removed the obsolete whole-model-layout exclusion. No product code,
  reads, dependencies, components, or project choices changed.
- Verification: all 113 Node tests passed. Checked local README links and the
  diff. No browser or Python run was needed for this documentation-only slice.
  Evidence text separates the prior full regression from the later CSS smoke
  and leaves model-scale measurements and keyboard acceptance review open.
- Next: final measurements and acceptance review, then Systura reconciliation.
  No Clojure changed; its standards were read. No mocks added. Task notes suffice
  because this documentation change has no feature or structure shift.


## 2026-11-18 — slice 5d: final keyboard smoke pass

- Reviewed and ran all four existing keyboard flows. Extended exploration with
  320/1440 px resize checks: selection, map slots, observations, native rail
  activation, restored focus, and graph-link reachability remain intact. Existing
  flows cover named controls, visible focus, non-spatial navigation, bundles,
  findings tabs, and evidence Close. No product change was needed.
- Verification: four real-Chromium keyboard tests passed in 21.518 seconds;
  all 113 Node tests passed. Real browser/service/CLI collaborators; no mocks.
  No manual visual or spoken screen-reader check was performed. Full Python
  regression was not repeated for this test-only change. No Clojure changed;
  its standards were read.
- Next: final model-scale desktop/narrow measurements, consolidated acceptance
  evidence and limits, then Systura reconciliation. No dependency, component,
  read, or project choice changed. Design scope is unchanged. Task notes suffice
  because this test-only slice changes no feature or project structure.


## 2026-11-18 — slice 5e: implementation decision reconciliation

- Reconciled all seven choices against the presentation, renderer, application,
  markup, and CSS. Choices and task-local boundaries remain unchanged; no new
  component entity is needed. Replaced the stale “not implemented” status in
  project-decisions.md with an explicit recording-pending status.
- Next: model-scale measurements and acceptance evidence, then Systura recording.
  VIEW-D18 revision 1 still states the old interaction choice; reconciliation is
  not a revision. Preserve its summary choice when recording the interaction and
  whole-model changes. Pending and unknown attention qualifications must survive
  the transfer; do not reduce them to a stale/no-pin shortcut.
- Verification: all 113 Node tests passed; diff whitespace check passed. No
  product code changed, so browser/Python regression was not repeated. No manual
  checks or approval claims. Clojure standards were read; no Clojure changed.
  No mocks added. Task notes suffice for this documentation-only slice; working
  state already identifies final verification as open.


## 2026-11-18 — slice 5f: model-scale layout and acceptance evidence

- Measured the production viewer in headless Chromium against a temporary local
  clone of the current committed model (142 propositions). Real service and CLI;
  no mocks or product changes. The clone's file bytes and Git index were unchanged.
  The one-off measurement harness was not added to the smoke suite (VIEW-D21).
- At 1440×900, every measured mode had a 1440×900 document. Global/filter bars
  were each 1408 px wide inside the 16 px page margins. Proposition and relationship
  navigation lines were 33.59 px high with no wrapping. All four content scroll
  regions accepted independent scroll offsets. With VIEW-R1 selected, graph and
  definition slots were each 287.70 px high; opening findings reduced each to
  161.70 px without page scrolling. The +17 refines bundle expanded successfully;
  graph content height increased from 630 to 1564 px within its scroll region.
  The map rendered all 142 nodes. Widen increased center width from 688 to 1280 px
  without page scroll; the definition remained below the graph.
- At 320×800, all three modes and their restore rails kept document width at
  320 px. Narrow document heights were 30,929 px for top level, 23,904 px for map,
  and 23,908 px for expanded neighborhood. With side panes collapsed, these were
  11,934, 4,909, and 4,913 px. Long document scrolling is a known narrow-layout
  limit, not a desktop regression. This measurement checks dimensions, not every
  model value or every action. The existing long-value layout smoke passed again
  (3.290 seconds): complete definitions/revisions, disclosures, history, evidence,
  native links, all modes, rails, and resize retention remain reachable.
- Acceptance evidence: all 113 pure Node tests passed (no skips or failures).
  The existing four keyboard smoke flows passed in slice 5d; full 408-test Python
  regression passed in slice 5a. Later layout/keyboard checks cover subsequent
  changes; full Python regression was not repeated here. Pure checks cover
  attention cases, filters, roots/scopes, bundles, and stable map coordinates.
  Browser checks cover real interaction, regional states, focus, layout, and
  preservation. No manual visual inspection or spoken screen-reader check was
  performed; no large-model performance or full accessibility conformance claim.
  No failures occurred in this pass.
- Next: record and validate the reconciled Systura decisions, especially VIEW-D18,
  then final diff and working-state handoff. No new decision, component, dependency,
  or read. Clojure standards were read; no Clojure changed. Task notes suffice for
  this verification-only slice; final feature orientation remains for handoff.


## 2026-11-18 — slice 5g: Systura recording and final handoff

- Recorded the seven choices as VIEW-D23–VIEW-D29. Material decision replacement
  rules require VIEW-D24 to replace VIEW-D18, rather than revise its established
  choice in place. Retired VIEW-D18 at lifecycle revision 2; retained history had
  only revision 1. Summary filters survive in VIEW-D24; map choice is VIEW-D27.
  No incoming reviewable edge targets VIEW-D18. All candidate reviewable links
  remain unpinned and unassessed; no judgment or approval is inferred.
- The maintenance preview refused an existing skill symlink before any write.
  Applied the bounded lifecycle/navigation repair directly, preserving targets
  and pins; published the generated relationship index through preview/apply.
  No CLI, skill, component, dependency, or product code changed.
- Verification: working catalog validation and exact relationship-index check
  pass; status-all succeeds with explicit incomplete/pending evidence, not
  approval. All 113 Node tests pass, with no mocks. Diff whitespace and changed
  Markdown links pass after correcting wrapped evidence URLs. Browser/Python regression was not repeated for model/docs
  changes; prior slice evidence and its limits remain applicable. Clojure
  standards were read; no Clojure changed.
- Updated feature orientation in state.md and model navigation. Task checklist
  is complete. Definitions remain pending until this commit; reviewable links
  remain unassessed after commit. No manual visual, screen-reader, large-model
  performance, or full conformance claim. Next review should use the evidence
  limits in slice 5f and the ID/path mapping in project-decisions.md.

## 2026-11-18 — implementation review

- Added 2 steps to be addressed.

## 2026-11-18 — review follow-up: map labels

- Addressed 1 review step. Map links now have bounded 80 px boxes, ellipsis
  labels, and scrollable full text on focus/hover. Accessible identities and fixed
  coordinates remain unchanged; expanded text cannot cover adjacent navigation.
- Extended the existing renderer check with five adjacent roots and a 121-character
  ID. Geometry, complete-value scrolling, real pointer clicks, and Tab/Enter pass
  at desktop and narrow widths. All 113 Node tests and six Chromium renderer,
  layout, and keyboard tests pass. Full Python regression and manual checks were
  not repeated. No new component or architectural choice. Design is unchanged.

## 2026-11-18 — review follow-up: handoff documentation

- Addressed 1 review step. Updated the viewer guide, Ramora scope, and Munera
  task entry to separate completed implementation and measurements from the later
  review fixes. Preserved narrow-scroll and verification limits. Checked changed
  local Markdown links and diff whitespace; no tests repeated for prose-only edits.
  No new decision, component, or feature shift; state.md remains accurate.

## 2026-11-18 — implementation review 2

- Added 1 step to be addressed.

## 2026-11-18 — review follow-up 2: design status

- Addressed 0 of 1 review steps. Design-status pruning remains open: it requires
  an edit to `design.md`, and this follow-up pass has `design.md` as read-only
  context. Needs a pass that permits `design.md` edits.

## 2026-11-18 — implementation review 3

- No new steps. The design-status step from review 2 is still open.

## 2026-11-18 — review follow-up 3: design status

- Addressed 0 of 1 review steps. Blocked: the design-status step requires a
  `design.md` edit; this pass has `design.md` as read-only context.

## 2026-11-18 — implementation review 4

- No new steps. The design-status step stays open after two blocked passes;
  the next follow-up pass must be allowed to edit `design.md`.

## 2026-11-18 — review follow-up 4: design status

- Addressed 0 of 1 review steps. Blocked: the design-status step requires a
  `design.md` edit; this pass has `design.md` as read-only context.

## 2026-11-18 — implementation review 5

- Added 1 step to be addressed. The design-status step is still open.

## 2026-11-18 — review follow-up 5: plan and design status

- Addressed 1 of 2 review steps. Replaced the ~1,080-word progress paragraph in
  the `plan.md` Approach with one sentence that points to `steps.md` and
  `implementation.md`. Other plan sections are unchanged. The assertion-inventory
  link remains in `steps.md`.
- Design-status step blocked: it requires a `design.md` edit; this pass has
  `design.md` as read-only context.

## 2026-11-18 — implementation review 6

- No new steps. The design-status step is still open.

## 2026-11-18 — review follow-up 6: design status

- Addressed 0 of 1 review steps. Blocked: the design-status step requires a
  `design.md` edit; this pass has `design.md` as read-only context.

## 2026-11-18 — implementation review 7

- No new steps. No code changed since review 6. The design-status step is still
  open. Five follow-up passes could not edit `design.md`, so it needs a pass
  that is allowed to edit `design.md`.

## 2026-11-18 — test review

- Added 2 steps to be addressed. The design-status step is still open.

## 2026-11-18 — review follow-up 7: test review

- Addressed 2 of 3 review steps.
- Removed the test-only SVG neighborhood path: `neighborhood` and
  `nestedIntents.neighborhood` (presentation), `renderNeighborhood` and the
  `graphContainer`/`overviewSemantics` options of `renderDetail` (render), the
  `.neighborhood svg` CSS, and their tests. The app never passed center-intent
  semantics, so no center-intent diagnostic needed a new assertion. Links and
  definition destinations are unchanged.
- `render.html` now checks the 8/9 column boundary from measured slot positions
  and node widths, not `gridTemplateColumns`.
- Verification: 111 Node tests; render and observation checks pass. Full viewer
  run: 145 tests, 1 failure, `test_inspect_fixed_states_and_close` timed out
  (20 s wait). It passes alone in 19.5 s, which shows a timing-sensitive wait,
  not a regression.
- Design-status step blocked: it requires a `design.md` edit; this pass has
  `design.md` as read-only context.

## 2026-11-18 — test review 2

- Added 2 steps to be addressed. The design-status step is still open.

## 2026-11-18 — review follow-up 8: test review 2

- Addressed 2 of 3 review steps.
- `renderDetail(container, linksContainer, input, select, options)` now takes
  the links destination as a required argument. The default and the
  `linksContainer !== container` guard are removed. `app.mjs`, `render.html`,
  and the observation test pass a separate links container; the observation
  test reads relationship rows, membership, fallback, and Inspect controls from
  it. No assertion was removed.
- `test_inspect_fixed_states_and_close`: the completion limit is now 60 s
  (measured about 20 s alone). The test was not split, because its read-order
  and fixture-mutation assertions are sequential across one page session.
- Verification: 111 Node tests; render, observation, and evidence-app checks
  pass. Full viewer run: 145 tests in 1,421 s; the evidence-app test passes.
  The only errors are the 4 launcher tests, because the run was in the
  background (it is longer than the 20 min foreground tool limit). The launcher
  tests pass in the foreground (5 tests), as slice 5a records.
- Design-status step blocked: it requires a `design.md` edit; this pass has
  `design.md` as read-only context.

## 2026-11-18 — test review 3

- Added 3 steps to be addressed. The design-status step is still open.

## 2026-11-18 — review follow-up 9: test review 3

- Addressed 3 of 4 open review steps (53e8bed, 58bde59, d19dddb).
- `presentation.mjs`: removed the scalar `filters.type` branch, the
  `graph.edges ?? []` fallback, and the `types`/`state` defaults of
  `neighborhoodLayout` and `neighborhoodMembership`. The `listItems` filter and
  freshness defaults are also removed, because `{}` has no type array. New
  exports `nodeTypes` and `initialFilters()` are the single source for the app's
  cleared filters. `app.mjs` uses them. Tests pass the app shapes: complete
  filters, graphs with `edges`, typed nodes, explicit types and graph state.
  Also updated: `render.html` (long-ID map fixture type `requirement` →
  `requirements`) and the `listItems` calls in the observation test.
- Layout test: list and relationship rows with long titles are checked for one
  line (all text fragments share one horizontal band). The fixture R2 title is
  now long. Panes and the open drawer accept their own scroll offset while the
  document stays unscrolled. The `hidden` filter-bar check is removed. Limit:
  the scroll-offset check does not separate `overflow: auto` from
  `overflow: hidden`, because a script can scroll both. CSS mutations showed
  that the one-line checks fail when rows wrap, and that the scroll check fails
  for `overflow: visible`.
- Model-map checks: selected links have more prominence (opacity × stroke
  width); attention, unknown, and other links have three different line styles;
  node positions relative to the canvas and the canvas size are compared, not
  inline styles.
- Verification: 111 Node tests; render, observation, layout, and neighborhood
  checks pass; app, facets, empty, keyboard, and hostile flows pass (8 tests).
  The full Python regression was not repeated.
- Design-status step blocked: it requires a `design.md` edit; this pass has
  `design.md` as read-only context.

## 2026-11-18 — test review 4

- Added 2 steps to be addressed. The design-status step is still open.

## 2026-11-18 — review follow-up 10: test review 4

- Addressed 2 of 3 open review steps.
- `render.html`: the legend check renders attention, unknown, and other graph
  rows (unassessed, missing-entry, non-reviewable edges), and asserts that each
  legend entry has the line style of its group's row and that the three styles
  differ. The unavailable-freshness row is compared with the unknown legend
  entry. No exact CSS value is asserted. A CSS mutation (unknown → solid) fails
  the check.
- `graph-state.test.mjs`: expansion is observed only through
  `graphBundleExpanded` over the side/kind bundles; no `state.expanded` access.
- Verification: 111 Node tests and the renderer check pass.
- Design-status step blocked: it requires a `design.md` edit; this pass has
  `design.md` as read-only context.

## 2026-11-18 — test review 5

- Added 1 step to be addressed. The design-status step is still open.

## 2026-11-18 — review follow-up 11: test review 5

- Addressed 1 of 2 open review steps.
- `keyboard.mjs`: map-position checks compare the canvas size and each node's
  text and rendered position relative to the map canvas
  (`getBoundingClientRect`), not `style.cssText`, after Widen graph, both rail
  restores, and 320/1440 px resizing.
- Verification: the keyboard exploration flow passes.
- Design-status step blocked: it requires a `design.md` edit; this pass has
  `design.md` as read-only context.

## 2026-11-18 — test review 6

- Added 2 steps to be addressed. The design-status step is still open.

## 2026-11-18 — review follow-up 12: test review 6

- Addressed 2 of 3 open review steps.
- Neighborhood check: side from the rendered side region; source, target, and
  kind from the visible row text; direction checked against the side and the
  selected center; accessible names checked for the same facts; map nodes found
  by accessible name. `dataset.graphControl` is not read.
- `render.html`: removed the dash requirement on the selected unknown map edge;
  kept its `data-attention === 'unknown'` check.
- Verification: 111 Node tests, the renderer check, and the neighborhood check pass.
- Design-status step blocked: it requires a `design.md` edit; this pass has
  `design.md` as read-only context.

## 2026-11-18 — test review 7

- Added 2 steps to be addressed. The design-status step is still open.

## 2026-11-18 — review follow-up 13: test review 7

- Addressed 2 of 3 open review steps.
- `render.html` and the neighborhood check: visibility from `checkVisibility()`
  and a non-empty rendered box, not `display`; visible focus as a change in the
  rendered focus indicator (outline, box shadow, border) between the unfocused
  and the focused link, not `outlineStyle !== 'none'`.
- `model-map.test.mjs`: slots wrap to a lower row that restarts at the first
  column; positions are unique and stable for reversed input; no 100-unit
  spacing. `render.html`: one node width per side, and the 288 px container
  keeps the wide node width; no `>= 192` constant.
- Verification: 111 Node tests, the renderer check, and the neighborhood check pass.
- Design-status step blocked: it requires a `design.md` edit; this pass has
  `design.md` as read-only context.

## 2026-11-18 — test review 8

- Added 2 steps to be addressed. The design-status step is still open.

## 2026-11-18 — review follow-up 14: test review 8

- Addressed 2 of 3 open review steps.
- `presentation.mjs`: `topLevelScopes` and `modelMapLayout` are no longer
  exported; removed `scope` from scopes, `level`/`row` from map items, and
  `edges` from the layout (`modelMap` supplies its own edges).
- `top-level.test.mjs` and `model-map.test.mjs` test through `topLevelCards`
  and `modelMap`: root identity, `descendantCount`, `sourceCount`, attention
  counts, and refinement order as relative `y` (child below each parent; cycle
  members share a row; roots, self-loops, and missing parents on the first
  row). Removed the self-comparing filter loop and the test-computed scope
  filter; added a filtered-root check that keeps the full descendant count.
- `keyboard-bundles.mjs`: `focus` records the rendered indicator (outline, box
  shadow, border) of each matching control before Tab and requires a change on
  focus, with `:focus-visible`; no `outlineStyle !== 'none'`.
- Verification: 111 Node tests, the renderer check, the neighborhood check, and
  the four keyboard flows pass.
- Design-status step blocked: it requires a `design.md` edit; this pass has
  `design.md` as read-only context.

## 2026-11-18 — test review 9

- Added 2 steps to be addressed. The design-status step is still open.

## 2026-11-18 — review follow-up 15: test review 9

- Addressed 2 of 3 open review steps.
- `presentation.mjs`: `nodeTypes`, `attentionSummary`, `outgoingAttention`,
  `neighborhoodMembership`, and `graphBundleExpanded` are no longer exported.
  `neighborhoodLayout` sides return only `total`, `hidden`, `unknown`,
  `nodes`, `compact`, and `columns`; bundle nodes no longer carry `rows`.
- Tests use the app functions: per-source summaries and source retention
  through `listItems` (`attention` map and attention filter); membership and
  endpoint annotations through `neighborhoodLayout` endpoint nodes; bundle
  expansion through bundle presence in `neighborhoodLayout` after each
  `graphViewTransition`; bundle constituents (including the self-loop row)
  through endpoint nodes after expansion; the type list through
  `initialFilters().type`.
- Verification: 111 Node tests, the renderer check, the neighborhood check, and
  the four keyboard flows pass.
- Design-status step blocked: it requires a `design.md` edit; this pass has
  `design.md` as read-only context.

## 2026-11-18 — test review 10

- No new steps. The design-status step is still open.

## 2026-11-18 — test review 11

- Added 1 step to be addressed. The design-status step is still open.

## 2026-11-18 — review follow-up 16: test review 11

- Addressed 1 of 2 open review steps.
- `test_systura_viewer_browser_layout.py` `fits`: each rendered graph control
  is scrolled into view (`block`/`inline: 'nearest'`), then must lie inside its
  graph region and the 320 px viewport. Ancestors that the scroll moved must
  not have `overflow` `hidden` or `clip`, because script can scroll a clipped
  container. Controls inside closed disclosures (`checkVisibility()` false) are
  skipped. Scroll offsets are restored after each control.
- Verification: the layout check passes. Mutation check: with
  `.model-map` and `.interactive-neighborhood` set to `overflow: hidden` or
  `clip`, the check fails; the CSS was restored.
- Design-status step blocked: it requires a `design.md` edit; this pass has
  `design.md` as read-only context.

## 2026-11-18 — test review 12

- Added 1 step to be addressed. The design-status step is still open.

## 2026-11-18 — review follow-up 17: test review 12

- Addressed 1 of 2 open review steps.
- The `focus` helpers of `keyboard.mjs`, `keyboard-occurrences.mjs`, and
  `keyboard-structural.mjs` now use the `keyboard-bundles.mjs` check:
  `:focus-visible`, and a rendered indicator (outline, box shadow, border) that
  differs from the unfocused one. All four helpers are the same.
- The unfocused indicators are recorded before each Tab, because rendering can
  replace targets (for example, `#list button` after a search). The records
  persist across calls. If a control has focus on entry and has no record
  (`#widen-graph` after Tab from `#graph-mode`), the helper moves focus back
  with Shift+Tab, records the control, and moves focus to it again with Tab.
- Verification: the four keyboard flows pass. Mutation check: with a
  `box-shadow` focus ring and `outline: none`, the flows pass; with no focus
  indicator, all four flows fail. The CSS was restored.
- Design-status step blocked: it requires a `design.md` edit; this pass has
  `design.md` as read-only context.

## 2026-11-18 — test review 13

- Added 1 step to be addressed. The design-status step is still open.

## 2026-11-18 — review follow-up 18: test review 13

- Addressed 1 of 2 open review steps.
- `viewer/tests/focus-indicator.mjs` holds the one `focusIndicator` function.
  It is self-contained, because the keyboard flows evaluate its source in the
  page. `render.html` imports it.
- `viewer/tests/keyboard-harness.mjs` holds the shared DevTools harness
  (`keyboardSession`: Chromium start, timeout, `evaluate`, `until`, `key`,
  `tab`, `shiftTab`, `enter`, `focus`, `close`) and names the modifier `SHIFT`.
  The four keyboard flows import it. The assertions and the failure message are
  unchanged.
- Verification: the four keyboard flows, the renderer check, and 111 Node tests
  pass. Mutation check: with `focusIndicator` returning a constant, all four
  flows and the renderer check fail; the file was restored.
- Design-status step blocked: it requires a `design.md` edit; this pass has
  `design.md` as read-only context.

## 2026-11-18 — test review 14

- No new steps. The design-status step is still open.

## 2026-11-18 — documentation review

- Added 3 steps to be addressed. The design-status step is still open.

## 2026-11-18 — review follow-up 19: documentation review

- Addressed 3 of 4 open review steps.
- `viewer/README.md`, `ramora/systura-viewer.md`, and `munera/plan.md` now state
  111 Node tests, the last full run (145 tests; 4 launcher failures from the
  background run only), and that the test-review changes have focused checks
  only. `munera/plan.md` names the open design-status step.
- README and Ramora name VIEW-D23–VIEW-D29 and state that VIEW-D24 replaces
  retired VIEW-D18. Ramora describes the three graph modes.
- README Model map item describes the bounded labels and full text on focus or
  hover.
- Verification: 111 Node tests pass. Prose-only edits; no browser tests repeated.
- Design-status step blocked: it requires a `design.md` edit; this pass has
  `design.md` as read-only context.

## 2026-11-18 — documentation review 2

- Added 1 step to be addressed. The design-status step is still open.

## 2026-11-18 — review follow-up 20: documentation review 2

- Addressed 1 of 2 open review steps.
- `viewer/README.md` and `ramora/systura-viewer.md` now state that the 145-test
  full run followed review follow-up 8, that the foreground launcher evidence is
  from slice 5a, and that review follow-ups 9–18 have focused checks only.
- Prose-only edits; no tests repeated.
- Design-status step blocked: it requires a `design.md` edit; this pass has
  `design.md` as read-only context.

## 2026-11-18 — documentation review 3

- No new steps. The design-status step is still open.

## 2026-11-18 — code-shaper review

- Added 6 steps to be addressed. The design-status step is still open.

## 2026-11-18 — review follow-up 21: code-shaper review

- Addressed 6 of 7 open review steps.
- `regionAvailability(region, name)` in `presentation.mjs` gives the state and
  cause; `edgeAttention`, `endpointAnnotation`, `findingsAttention`, and
  `showEvidence` use it. Messages unchanged.
- Map geometry constants are named once in `presentation.mjs`; `modelMap`
  returns `node` size, cluster width, and edge `start`/`end` anchors; the
  renderer sizes nodes and headings from them; CSS no longer copies them. The
  neighborhood slot width is one CSS custom property (`--neighborhood-slot`)
  with `grid-auto-columns`; the renderer no longer sets `gridTemplateColumns`.
- `listItems.facets` covers `entity` and `lifecycle` only; type has its own
  match and hidden count; both `Array.isArray` checks are removed.
- `neighborhoodLayout`: named `bundleThreshold` (6) and `wrapThreshold` (8),
  extracted `bundleRows`, and exported `orderByAttention`, which the links pane
  also uses (render no longer calls `edgeAttention`).
- `app.mjs`: `currentList()` (memoized on its inputs), `showGraph`,
  `showTopLevel`, `showModelMap`, `showNeighborhood`. `graphState` owns the
  selection; only `select` and Back dispatch `select`. No-op graph transitions
  now return the same state, so the neighborhood key uses `graphState`, not
  `graphState.expanded`.
- `graphLink` in `render.mjs` builds neighborhood, top-level, and map links.
- New Node tests: map node non-overlap and anchors, attention order, no-op
  transition identity. 114 Node tests pass. Full foreground viewer run:
  145 Python tests pass, including the 4 launcher tests.
- Not updated: `viewer/README.md`, `ramora/systura-viewer.md`, and
  `munera/plan.md` still state 111 Node tests and the follow-up 8 full run.
- Design-status step blocked: it requires a `design.md` edit; this pass has
  `design.md` as read-only context.

## 2026-11-18 — code-shaper review 2

- Added 5 steps to be addressed. The design-status step is still open.

## 2026-11-18 — review follow-up 22: code-shaper review 2

- Addressed 5 of 6 open review steps.
- `findingsAttention` builds retained counts and groups from `item.retained`
  of one `attentionSummary` (no forged region). `attentionComparator(rankOf,
  tie)` gives one order (rank, kind, tie) for `orderByAttention` and the
  drawer groups. Retained drawer rows carry `stale: true`; the test compares
  edge, group, message, entry, and observation.
- Removed `from`/`to` of `modelMap` edges and `complete`/`other` of
  `attentionSummary`; tests use `unknown`, `items.length`, and endpoint
  positions looked up by edge source and target.
- `topLevelScopes`: `parents` → `refining`.
- `show()` computes `findingsAttention` once. `showList` = `showListPane` +
  `showMembership` + `showGraph` for filter controls; `show()` calls each once
  per change (membership after the detail render).
- Docs and `munera/plan.md` state 114 Node tests and the full foreground viewer
  run: 145 Python tests pass, including the 4 launcher tests (21.7 min).
- Design-status step still blocked: it requires a `design.md` edit; this pass
  has `design.md` as read-only context.

## 2026-11-18 — code-shaper review 3

- Added 4 steps to be addressed. The design-status step is still open.

## 2026-11-18 — review follow-up 23: code-shaper review 3

- Addressed 4 of 5 open review steps.
- `show()` applies the graph `observations` transition once; `showGraph` only
  sets mode visibility and renders.
- `freshnessFacts` and `graphFacts` (presentation) give one displayed shape;
  the neighborhood, map, top-level cards, and links pane use them. Map
  disclosures keep the literal graph edge. `endpointAnnotation` drops `state`.
- `showLinks()` applies membership, titles, and attention, keyed on node,
  graph region, freshness region, and list input. It uses a key check without
  `preserveRenderInteraction`, because rows move and index-based disclosure
  restoration would be wrong.
- Removed cluster `y`/`height` (CSS `top: 0`) and `findingsAttention`
  `current`/`retained`/`state`; tests use `groups`, `retainedGroups`, `message`.
- Checks: 114 Node tests; renderer, 4 keyboard flows, neighborhood, layout,
  empty, findings-freshness, evidence-app, and observation browser tests pass.
  Full viewer suite not repeated.
- Design-status step still blocked: it requires a `design.md` edit; this pass
  has `design.md` as read-only context.

## 2026-11-18 — code-shaper review 4

- Added 4 steps to be addressed. The design-status step is still open.

## 2026-11-18 — review follow-up 24: code-shaper review 4

- Addressed 4 of 5 open review steps.
- `modelMap` reads `listed.attention`; the list and the map share one value.
  Tests pass the same freshness region to `listItems` and `modelMap`.
- `attentionCounts(summary, subject)` gives the one count text; the findings
  message, list rows, top-level cards, and map names use it. Texts unchanged.
- `show()`: `renderFilters`, the findings attention input, and the model
  summary are keyed with `changed`; `showListPane` runs without a guard;
  `shownListFreshness` and `shownGraph` removed.
- `edgeAttention` always returns `retained` (null when not reviewable) and a
  `status` count key; `bundleRows` reads `attention.status`, not `entry`.
- Checks: 115 Node tests; renderer, 4 keyboard flows, layout, neighborhood,
  findings-freshness, empty, facets, app, evidence-app, and observation browser
  tests pass. Full viewer suite not repeated. Docs and `munera/plan.md` counts
  updated.
- Design-status step still blocked: it requires a `design.md` edit; this pass
  has `design.md` as read-only context.

## 2026-11-18 — code-shaper review 5

- Added 2 steps to be addressed. The design-status step is still open.

## 2026-11-18 — review follow-up 25: code-shaper review 5

- Addressed 2 review steps.
- `freshnessFacts` reads `attention.status`; a non-reviewable edge shows
  `CLI status: not-reviewable`. New Node check covers it.
- `listItems` returns the `freshness` region it used; `modelMap(graph, listed,
  selectedId)` takes edge attention from `listed.freshness`. Callers and tests
  pass the region once.
- Checks: 116 Node tests; renderer, 4 keyboard flows, and neighborhood browser
  tests pass. Full viewer suite not repeated. Doc counts updated.
- Design-status step still blocked: it requires a `design.md` edit; this pass
  has `design.md` as read-only context.

## 2026-11-18 — code-shaper review 6

- Added 2 steps to be addressed. The design-status step is still open.

## 2026-11-18 — review follow-up 26: code-shaper review 6

- Addressed 2 review steps.
- `topLevelCards(graph, listed)` takes scope attention from `listed.freshness`;
  `showTopLevel` and the tests pass the region once through `listItems`.
- `show()` clears only `detail` and `relationships` when the node is
  unavailable; `showNeighborhood` is the only writer of `#neighborhood`.
- Checks: 116 Node tests; renderer, neighborhood, and empty-model browser tests
  pass. Full viewer suite not repeated. Doc counts unchanged.
- Design-status step still blocked: it requires a `design.md` edit; this pass
  has `design.md` as read-only context.

## 2026-11-18 — code-shaper review 7

- Added 2 steps to be addressed. The design-status step is still open.

## 2026-11-18 — review follow-up 27: code-shaper review 7

- Addressed 2 review steps.
- `neighborhoodLayout` sides no longer return `columns`; `compact` is the one form.
- `graphLineStyles` (`[group, line, meaning]`) and `graphStatusLegend` in
  `viewer/render.mjs` give one legend for both modes; the map shows the same
  legend list in place of its sentence. The bundle note moved to the
  neighborhood intro. New renderer check: map and neighborhood legend text match.
- Checks: 116 Node tests; renderer and neighborhood browser tests pass. Full
  viewer suite not repeated. Doc counts unchanged.
- Design-status step still blocked: it requires a `design.md` edit; this pass
  has `design.md` as read-only context.

## 2026-11-18 — code-shaper review 8

- Added 3 steps to be addressed. The design-status step is still open.

## 2026-11-18 — review follow-up 28: code-shaper review 8

- Addressed 3 review steps.
- `attentionGroups` (`[group, label, line, detail]`) in `viewer/render.mjs` is
  the one table for links-pane headings, findings-drawer headings, and both
  graph legends; visible texts are unchanged.
- Bundle status counts render as sorted text (`status: N; …`), not JSON. New
  renderer check: exact bundle count text.
- `viewer/viewer.css`: one narrow `.explorer` rule (base) plus the desktop
  rule; removed the dead base two-column and two max-width rules; merged the
  `.interactive-neighborhood` rules.
- Checks: 116 Node tests; renderer, neighborhood, layout (320/1440 px), and
  keyboard (occurrences, bundle) browser tests pass. Full viewer suite not
  repeated. Doc counts unchanged.
- Design-status step still blocked: it requires a `design.md` edit; this pass
  has `design.md` as read-only context.

## 2026-11-18 — code-shaper review 9

- Added 2 steps to be addressed. The design-status step is still open.

## 2026-11-18 — review follow-up 29: code-shaper review 9

- Addressed 2 review steps.
- `outgoingAttention(graph, region)` in `viewer/presentation.mjs` is exported and
  returns `{attention, freshness}`; it groups edges by source in one pass.
  `listItems` takes it as its fourth argument and returns the same `attention`
  and `freshness`. `currentOutgoing` in `viewer/app.mjs` keys it on the graph and
  freshness reads, so search and filter changes reuse it. Tests pass it
  explicitly; new Node check: one value reused across searches and filters.
- `viewer/viewer.css`: base rules state the narrow layout (shared
  `.proposition-line, .relationship-line` rule with `flex-wrap: wrap`); one
  `min-width: 80rem` block at the end holds the desktop layout, rails, and
  single-line rows. No `max-width: 79.99rem` blocks remain.
- Checks: 117 Node tests; renderer, observations, keyboard, facets,
  neighborhood, and layout (320/1440 px) browser tests pass. Full viewer suite
  not repeated. Doc counts unchanged.
- Design-status step still blocked: it requires a `design.md` edit; this pass
  has `design.md` as read-only context.

## 2026-11-18 — code-shaper review 10

- Added 3 steps to be addressed. The design-status step is still open.

## 2026-11-18 — review follow-up 30: code-shaper review 10

- Addressed 3 review steps.
- `outgoingAttention(graph, region)` returns `{graph, freshness, attention}`.
  `listItems(outgoing, search, filters)` takes it in place of the graph and
  returns it as `listed.outgoing`; `renderList` reads attention from it.
- `modelMapLayout(graph)` and `topLevelScopes(outgoing)` are exported for the
  app. `modelMap(layout, listed, selectedId)` and `topLevelCards(scoped,
  listed)` filter their output and throw if the layout graph or the scope
  read differs from `listed.outgoing`.
- `viewer/app.mjs`: one `memo(compute)` helper and one `sameInputs` rule (also
  used by `changed`) for outgoing attention, the list input, the map layout
  (graph key), and the scopes (outgoing key).
- New Node checks: layout reuse across list/selection and graph mismatch;
  scope reuse across lists and read mismatch.
- Checks: 119 Node tests; renderer, observations, keyboard (4 flows),
  neighborhood, facets, layout, empty, and app browser tests pass. The full
  viewer suite run exceeded the 900 s tool limit in this session; not
  recorded as a pass. Doc counts unchanged.
- Design-status step still blocked: it requires a `design.md` edit; this pass
  has `design.md` as read-only context.

## 2026-11-18 — implementation review 8

- Added 2 steps to be addressed. The design-status step is still open.

## 2026-11-18 — review follow-up 31: implementation review 8

- Addressed 2 review steps.
- Full viewer suite in the foreground
  (`python3 -m unittest discover -s tests -p 'test_systura_viewer*.py'`):
  145 tests, OK, 0 skipped, including the 4 launcher tests; 1359 s (about
  23 min). `node --test viewer/tests/*.test.mjs`: 119 tests pass.
- `viewer/README.md`, `ramora/systura-viewer.md`, `munera/plan.md`: 119 Node
  tests; the last full viewer run followed code-shaper review 10. Removed the
  "focused checks only" limit for code-shaper reviews 3–5. No links changed.
- Design-status step still blocked: it requires a `design.md` edit; this pass
  has `design.md` as read-only context.

## 2026-11-18 — implementation review 9

- No new steps. The design-status step is still open. It needs a pass that is
  allowed to edit `design.md`.

## 2026-11-18 — test review 15

- Added 1 step to be addressed. The design-status step is still open.

## 2026-11-18 — review follow-up 32: test review 15

- Addressed 1 review step. The map anchor check now requires that `start` and
  `end` are on the boundary of the source and target node boxes; it does not
  require specific sides. `node --test viewer/tests/*.test.mjs`: 119 tests pass.
- Design-status step still blocked: it requires a `design.md` edit; this pass
  has `design.md` as read-only context.

## 2026-11-18 — test review 16

- Added 2 steps to be addressed. The design-status step is still open.

## 2026-11-18 — review follow-up 33: test review 16

- Addressed 2 review steps. `list-filters.test.mjs` now checks that the list
  rows, the map nodes, and the top-level card links give the same attention
  for one read across searches and filters; the identity and `assert.throws`
  checks are removed (the product guards stay). `graph-state.test.mjs` checks
  selection, mode, and expanded bundles after each no-op action.
  `node --test viewer/tests/*.test.mjs`: 119 tests pass.
- Design-status step still blocked: it requires a `design.md` edit; this pass
  has `design.md` as read-only context.

## 2026-11-18 — test review 17

- Added 1 step to be addressed. The design-status step is still open.

## 2026-11-18 — review follow-up 34: test review 17

- Addressed 1 review step. `edgeAttention` is no longer exported.
  `attention.test.mjs` reads each classification from the item of
  `outgoingAttention(graph, region).attention[source]`; all cases are kept.
  `node --test viewer/tests/*.test.mjs`: 119 tests pass.
- Design-status step still blocked: it requires a `design.md` edit; this pass
  has `design.md` as read-only context.

## 2026-11-18 — test review 18

- Added 2 steps to be addressed. The design-status step is still open.

## 2026-11-18 — review follow-up 35: test review 18

- Addressed 2 review steps. `render.html` no longer reads
  `dataset.graphControl`: the replacement endpoint link must select `N0` on
  click, and the focused bundle button must report `outgoing`/`refines` on
  click. Map edge paths are grouped by `data-attention` (one `other`, three
  `attention`, one style per group, three styles across groups), not by index.
  Renderer check passes; a mutation of the group count fails it.
- Design-status step still blocked: it requires a `design.md` edit; this pass
  has `design.md` as read-only context.

## 2026-11-18 — test review 19

- Added 2 steps to be addressed. The design-status step is still open.

## 2026-11-18 — review follow-up 36: test review 19

- Addressed 2 review steps. `attention.test.mjs` and
  `neighborhood-layout.test.mjs` no longer read `rank` or `bundleEligible`:
  order is checked through `orderByAttention` (endpoints sort opposite to the
  expected order), and bundling through `neighborhoodLayout` with 7 rows of
  each case. `model-map.test.mjs` finds map edges by kind, source, and target.
  `node --test viewer/tests/*.test.mjs`: 121 tests pass; doc counts updated
  (119 → 121). Mutations of the pending-match rank and of the unknown bundle
  flag each fail one test.
- Design-status step still blocked: it requires a `design.md` edit; this pass
  has `design.md` as read-only context.

## 2026-11-18 — test review 20

- No new steps. The design-status step is still open.

## 2026-11-18 — test review 21

- No new steps. The design-status step is still open.

## 2026-11-18 — documentation review 4

- Added 1 step to be addressed. The design-status step is still open.

## 2026-11-18 — review follow-up 37: documentation review 4

- Addressed 1 review step. `viewer/README.md` and `ramora/systura-viewer.md`
  now state that the viewer run after code-shaper review 10 covers the earlier
  follow-ups, that test review 15–19 follow-ups have Node and renderer checks
  only, and that the full Systura Python regression (408 tests) was last run in
  slice 5a. No local links changed; existing task links resolve.
- Design-status step still blocked: it requires a `design.md` edit; this pass
  has `design.md` as read-only context.

## 2026-11-18 — documentation review 5

- No new steps. The design-status step is still open.

## 2026-11-18 — code-shaper review 11

- Added 6 steps to be addressed. The design-status step is still open.

## 2026-11-18 — review follow-up 38: code-shaper review 11

- Addressed 6 review steps. `freshnessFacts` and `graphFacts` return a short
  observation reference (`state`, `head`, `loadedAt`); the region block keeps
  the full observation. `neighborhoodLayout` takes `{selected, expanded}`, and
  `showNeighborhood` keys on them, so a mode change does not re-render it. One
  `detailInput` memo, keyed on the node read, feeds the detail pane, the
  neighborhood, and detail freshness. `modelMap` returns the link `path` from
  named `mapCurve` constants; the renderer writes it. `setGraphIdentity` is
  the one focus-identity encoder. Findings tab keys use `findingTabs.length`.
- Added 2 Node tests (observation reference; distinct map paths). 123 Node
  tests pass. Renderer, neighborhood, 4 keyboard flows, layout, and empty-model
  browser checks pass. Doc counts updated (121 → 123).
- Design-status step still blocked: it requires a `design.md` edit; this pass
  has `design.md` as read-only context.

## 2026-11-18 — code-shaper review 12

- Added 4 steps to be addressed. The design-status step is still open.

## 2026-11-18 — review follow-up 39: code-shaper review 12

- Addressed 4 review steps. `modelMap` edges carry no `start`/`end`; the map
  tests read the anchors from the first point and the first-curve end of
  `path`. One `bundleKey` encodes expansion keys. The `graphViewTransition`
  comment states the keyed values; the `graphLink` comment is back above
  `graphLink`. `neighborhoodLayout` takes one `view`; `showNeighborhood` names
  the detail input `input`.
- 123 Node tests pass. Renderer, neighborhood, and 4 keyboard browser checks
  pass. Doc counts unchanged.
- Design-status step still blocked: it requires a `design.md` edit; this pass
  has `design.md` as read-only context.

## 2026-11-18 — code-shaper review 13

- Added 2 steps to be addressed. The design-status step is still open.

## 2026-11-18 — review follow-up 40: code-shaper review 13

- Addressed 2 review steps. `show()` keys the detail render with
  `changed(byId('detail'), [node])`; `shownDetail` and `nodeChanged` are
  removed. The map test "map link paths stay distinct for parallel kinds and
  self-loops" calls `map(graph)` once and uses the shared `onBoundary` check.
- 123 Node tests pass. Renderer, neighborhood, empty-model, and observation
  browser checks pass. Doc counts unchanged.
- Design-status step still blocked: it requires a `design.md` edit; this pass
  has `design.md` as read-only context.

## 2026-11-18 — code-shaper review 14

- Added 1 step to be addressed. The design-status step is still open.

## 2026-11-18 — review follow-up 41: code-shaper review 14

- Addressed 1 review step. `renderFilters` adds the type message only when
  `input.hidden.type > 0`, so the overlap note shows only with a hidden count.
  The facets browser test asserts empty count text after Clear filters.
- 123 Node tests pass. Renderer and facets browser checks pass. Doc counts
  unchanged.
- Design-status step still blocked: it requires a `design.md` edit; this pass
  has `design.md` as read-only context.

## 2026-11-18 — code-shaper review 15

- Added 3 steps to be addressed. The design-status step is still open.

## 2026-11-18 — review follow-up 42: code-shaper review 15

- Addressed 3 review steps. `modelMap` takes link attention from
  `listed.outgoing.attention[source].items` (matched with `sameEdge`) and no
  longer calls `edgeAttention`. `show()` keys retained history and historical
  text with `changed`; `shownHistory` and `shownHistoricalText` are removed.
  The Close handler clears containers and deletes their keys from one list.
- 123 Node tests pass. Renderer, history app, and evidence app browser checks
  pass. Doc counts unchanged.
- Design-status step still blocked: it requires a `design.md` edit; this pass
  has `design.md` as read-only context.

## 2026-11-18 — code-shaper review 16

- Added 2 steps to be addressed. The design-status step is still open.

## 2026-11-18 — review follow-up 43: code-shaper review 16

- Addressed 2 review steps. `topLevelScopes` builds each scope summary from
  `outgoing.attention[source].items` (matched with `sameEdge`, one entry per
  item) and no longer calls `attentionSummary`. `neighborhoodMembership` no
  longer returns `complete`; `showLinks` passes `listed` directly.
- 123 Node tests pass. Renderer and observation browser checks pass. Doc
  counts unchanged.
- Design-status step still blocked: it requires a `design.md` edit; this pass
  has `design.md` as read-only context.

## 2026-11-18 — code-shaper review 17

- Added 2 steps to be addressed. The design-status step is still open.

## 2026-11-18 — review follow-up 44: code-shaper review 17

- Addressed 2 review steps. `outgoingAttention` no longer returns `freshness`;
  its comment is updated; `renderList` drops the `attention &&` guard.
  `renderFindingsAttention` renders its observation disclosure with
  `renderObservation` and has no `?? {}` fallback. The renderer check asserts
  the diagnostics `pre` in that disclosure.
- 123 Node tests pass. Renderer and findings-freshness checks pass. Doc counts
  unchanged.
- Design-status step still blocked: it requires a `design.md` edit; this pass
  has `design.md` as read-only context.

## 2026-11-18 — code-shaper review 18

- Added 2 steps to be addressed. The design-status step is still open.

## 2026-11-18 — review follow-up 45: code-shaper review 18

- Addressed 2 review steps. The graph contract requires each edge source to be
  a graph node (new contract test rejects a dangling source);
  `outgoingAttention` drops the `?.`. New `linkAttention(edges, region)` gives
  one classification map per detail and freshness read (memo in `app.mjs`);
  `orderByAttention`, `neighborhoodLayout`, and `renderRelationshipAttention`
  take that map in place of the freshness region.
- 18 contract tests and 123 Node tests pass. Renderer, neighborhood, and
  observation browser checks pass. Doc counts unchanged.
- Design-status step still blocked: it requires a `design.md` edit; this pass
  has `design.md` as read-only context.

## 2026-11-18 — code-shaper review 19

- Added 2 steps to be addressed. The design-status step is still open.

## 2026-11-18 — review follow-up 46: code-shaper review 19

- Addressed 2 review steps. `linkAttention(input, region)` returns
  `{input, attention}`; `neighborhoodLayout(links, graphRegion, types, view)`
  takes it; `orderByAttention` throws for an edge outside the value (new Node
  test). Spreads removed from `app.mjs` and the test helpers;
  `neighborhood-layout.test.mjs` uses `layout`. The `modelMap` closure is
  `classifiedLink`.
- 124 Node tests pass. Renderer, neighborhood, and observation browser checks
  pass. Doc counts unchanged.
- Design-status step still blocked: it requires a `design.md` edit; this pass
  has `design.md` as read-only context.

## 2026-11-18 — code-shaper review 20

- Added 1 step to be addressed. The design-status step is still open.

## 2026-11-18 — review follow-up 47: code-shaper review 20

- Addressed 1 review step. `currentLinkAttention` is `currentLinks`; `showLinks`
  names the container `container` and the value `links`, and keys on
  `[graphRegion, links, listed]` (no `node`). Removed the stale comment above
  `layoutInput` in `render.html`.
- 124 Node tests pass. Renderer and observation browser checks pass. Doc
  counts unchanged.
- Design-status step still blocked: it requires a `design.md` edit; this pass
  has `design.md` as read-only context.

## 2026-11-18 — implementation review 10

- Added 2 steps to be addressed. The design-status step is still open.

## 2026-11-18 — review follow-up 48: implementation review 10

- Addressed 2 review steps. `preserveRenderInteraction` restores graph-row
  disclosures by identity (`setDisclosureIdentity`: neighborhood rows, map
  links, top-level cards); a missing identity stays closed; other disclosures
  restore by index. New renderer check (fails without the fix).
- Full viewer suite in the foreground: 146 Python tests pass (including the 4
  launcher tests) in 23 min 47 s. 124 Node tests pass. Counts and run scope
  updated in `viewer/README.md`, `ramora/systura-viewer.md`, `munera/plan.md`.
- Design-status step still blocked: it requires a `design.md` edit; this pass
  has `design.md` as read-only context.

## 2026-11-18 — implementation review 11

- Added 1 step to be addressed. The design-status step is still open.

## 2026-11-18 — review follow-up 49: implementation review 11

- Addressed 1 review step. `renderList` keys each "Metadata for …" disclosure
  on `['list', id]`; `renderFindingsAttention` keys each "Exact freshness
  facts" disclosure on `['findings', retained, group, source, kind, target]`.
  New renderer checks for both row lists (each fails without its fix).
- 124 Node tests pass. Renderer, facets, and findings-freshness browser tests
  pass. Doc counts unchanged.
- Design-status step still blocked: it requires a `design.md` edit; this pass
  has `design.md` as read-only context.

## 2026-11-18 — implementation review 12

- No new steps. The design-status step is still open. It needs a pass that is
  allowed to edit `design.md`.

## 2026-11-18 — test review 22

- Added 2 steps to be addressed. The design-status step is still open.

## 2026-11-18 — review follow-up 50: test review 22

- Addressed 2 review steps. Removed the `orderByAttention` guard test (the
  guard stays). `pathEnds` in `model-map.test.mjs` now interprets the absolute
  `M`/`L`/`H`/`V`/`C`/`S`/`Q`/`T` commands of the link subpath and takes its
  first and last points; boundary and distinct-path checks kept. Product code
  and `render.html` unchanged, so the renderer check was not rerun.
- 123 Node tests pass. Doc counts updated (124 → 123) in `viewer/README.md`,
  `ramora/systura-viewer.md`, `munera/plan.md`.
- Design-status step still blocked: it requires a `design.md` edit; this pass
  has `design.md` as read-only context.

## 2026-11-18 — test review 23

- Added 1 step to be addressed. The design-status step is still open.

## 2026-11-18 — review follow-up 51: test review 23

- Addressed 1 review step. `assert.deepEqual` replaces `assert.equal` for the
  edge in `classify`, the CLI entry in "pending attention preserves CLI
  categories" (both checks), and the two `view.center` checks. Observation
  identity checks kept.
- 123 Node tests pass. Doc counts unchanged.
- Design-status step still blocked: it requires a `design.md` edit; this pass
  has `design.md` as read-only context.

## 2026-11-18 — test review 24

- Added 2 steps to be addressed. The design-status step is still open.

## 2026-11-18 — review follow-up 52: test review 24

- Addressed 2 review steps. `endpoint-annotations.test.mjs`: `deepEqual` for
  `view.center` (two tests), row found by edge source, target, and kind, and
  the `finishRegion` result-identity check removed. Observation identity
  checks kept. Pane and graph-mode visibility in the layout, neighborhood,
  empty, `keyboard.mjs`, and `keyboard-occurrences.mjs` checks now use a
  `shown` rule (`checkVisibility()` and a non-empty client rect) in place of
  `.hidden`. The `#evidence` and `#freshness-panel` `.hidden` reads are not in
  the step scope and stay.
- 123 Node tests pass. Layout, neighborhood, empty, and four keyboard browser
  tests pass (7 tests, 96 s). Doc counts unchanged.
- Design-status step still blocked: it requires a `design.md` edit; this pass
  has `design.md` as read-only context.

## 2026-11-18 — test review 25

- Added 3 steps to be addressed. The design-status step is still open.

## 2026-11-18 — review follow-up 53: test review 25

- Addressed 3 review steps. One `shown` rule in
  `viewer/tests/rendered-visibility.mjs`: `render.html` imports it, the
  keyboard flows evaluate its source, and the Python pages get its source
  through `with_rendered_visibility` (`tests/systura_viewer_fixtures.py`). The
  layout `fits` loop uses it. `#evidence`, `#freshness-panel`, and the
  attention-group reads use `shown`; `keyboard.mjs` had 7 `#evidence` reads,
  not 5. The `#evidence` reads in the evidence-findings app check also use
  `shown`. The evidence app check finds B's Inspect control from the row text
  (`incoming · depends-on`, `Open B`, `Inspect evidence`); its `#evidence`
  `.hidden` reads are not in the step scope and stay.
- 123 Node tests pass. Renderer, layout, neighborhood, empty,
  evidence-findings app, evidence app, and four keyboard browser tests pass
  (10 tests, 131 s). Doc counts unchanged.
- Design-status step still blocked: it requires a `design.md` edit; this pass
  has `design.md` as read-only context.

## 2026-11-18 — test review 26

- Added 1 step to be addressed. The design-status step is still open.

## 2026-11-18 — review follow-up 54: test review 26

- Addressed 1 review step. `checkRetainedOverviews`
  (`tests/systura_viewer_failure_scenarios.mjs`) and the findings tab check
  (`tests/test_systura_viewer_findings_freshness.py`) use the shared `shown`
  rule through `with_rendered_visibility` in place of `.hidden`.
- Browser failures check (19 tests, 781 s) and findings-freshness check pass.
  Doc counts unchanged.
- Design-status step still blocked: it requires a `design.md` edit; this pass
  has `design.md` as read-only context.

## 2026-11-18 — test review 27

- No new steps. The design-status step is still open.

## 2026-11-18 — test review 28

- No new steps. The design-status step is still open.

## 2026-11-18 — documentation review 6

- Added 1 step to be addressed. The design-status step is still open.

## 2026-11-18 — review follow-up 55: documentation review 6

- Addressed 1 review step. `viewer/README.md`, `ramora/systura-viewer.md`,
  and the `munera/plan.md` task entry state that review follow-ups 49–54 have
  Node, renderer, and selected browser checks only (no full viewer run). No
  local links changed.
- Design-status step still blocked: it requires a `design.md` edit; this pass
  has `design.md` as read-only context.

## 2026-11-18 — documentation review 7

- No new steps. The design-status step is still open.

## 2026-11-18 — code-shaper review 21

- Added 2 steps to be addressed. The design-status step is still open.

## 2026-11-18 — review follow-up 56: code-shaper review 21

- Addressed 2 review steps. `edgeIdentity(edge)` in `viewer/basis.mjs` (beside
  `sameEdge`) is the one `[source, kind, target]` tuple; `render.mjs`
  (neighborhood, model map, findings, `edgeKey`), `changes.mjs`
  (`evidenceReads`), and `app.mjs` (Close lookup; `inspect` now uses
  `sameEdge`) use it. Container prefixes removed from disclosure and graph
  identities; the neighborhood computes `[direction, ...edgeIdentity]` once.
  The `edgeKey` encoding changed from an object to the tuple, so three Python
  checks that parse it were updated. `preserveRenderInteraction` now composes
  `restoreDisclosures` (one partition before and after) and `restoreFocus`.
- Node tests (123), renderer, neighborhood, evidence app, observations,
  evidence ordering, and findings-freshness checks pass. Doc counts unchanged.
- Design-status step still blocked: it requires a `design.md` edit; this pass
  has `design.md` as read-only context.

## 2026-11-18 — code-shaper review 22

- Added 2 steps to be addressed. The design-status step is still open.

## 2026-11-18 — review follow-up 57: code-shaper review 22

- Addressed 2 review steps. `edgeKey(edge)` in `viewer/basis.mjs` (beside
  `edgeIdentity`) is the one evidence edge key encoding; `inspectControl`
  (`render.mjs`), the Close handler (`app.mjs`), and `evidenceReads`
  (`changes.mjs`) use it. `inspectControl` local renamed `key` → `value`.
  `restoreDisclosures` outer values renamed `indexedOpen` and `keyedOpen`.
- Node tests (123), renderer, evidence app, and evidence ordering checks pass.
  Doc counts unchanged.
- Design-status step still blocked: it requires a `design.md` edit; this pass
  has `design.md` as read-only context.

## 2026-11-18 — code-shaper review 23

- Added 3 steps to be addressed. The design-status step is still open.

## 2026-11-18 — review follow-up 58: code-shaper review 23

- Addressed 3 review steps. `repository-offline.mjs` uses `#relationships` for
  the endpoint and Inspect selectors. `classifiedItem(outgoing, edge)` (module
  local, beside `outgoingAttention`) is the one lookup; `topLevelScopes` and
  `modelMap` use it. Inspect locations are now the container IDs
  (`relationships`, `freshness-content`); Close uses `byId(location)`.
- Node tests (123), the four keyboard flows, and the evidence app and
  evidence-findings app checks pass. Doc counts unchanged.
- Offline flow: the browser script exited 0 (all stages through committed
  state). The final working-tree check failed because a concurrent session
  wrote untracked files under `munera/open/017-…` and `.psi/metrics.edn`
  during the run; it does not show a viewer write.
- Design-status step still blocked: it requires a `design.md` edit; this pass
  has `design.md` as read-only context.

## 2026-11-18 — code-shaper review 24

- Added 2 steps to be addressed. The design-status step is still open.

## 2026-11-18 — review follow-up 59: code-shaper review 24

- Addressed 2 review steps. `topLevelScopes` filters scope links on
  `edge.reviewable`. `linkText(edge, message)` in `viewer/render.mjs` gives
  one form (`source → target; kind; message`) for the neighborhood row, the
  map link summary, the top-level card disclosure, and the findings drawer;
  the `render.html` drawer check splits on `; `.
- Node tests (123), the renderer check, and the findings-freshness check
  pass. Doc counts unchanged.
- Design-status step still blocked: it requires a `design.md` edit; this pass
  has `design.md` as read-only context.

## 2026-11-18 — code-shaper review 25

- Added 3 steps to be addressed. The design-status step is still open.

## 2026-11-18 — review follow-up 60: code-shaper review 25

- Addressed 3 review steps. `requirementRefinements(graph)` gives the parents
  and children of the requirement `refines` relation, and `reachable(start,
  next)` is the one walk; `topLevelScopes` and `refinementLevels` use them.
  `groupBy(items, key)` replaces the four Map grouping loops. `index.html`
  is indented by structure (whitespace-only diff).
- Node tests (123), the renderer check, and the layout check pass. Doc counts
  unchanged.
- Design-status step still blocked: it requires a `design.md` edit; this pass
  has `design.md` as read-only context.

## 2026-11-18 — code-shaper review 26

- Added 3 steps to be addressed. The design-status step is still open.

## 2026-11-18 — review follow-up 61: code-shaper review 26

- Addressed 3 review steps. `needsAttention(summary)` beside `tally` replaces
  `retainSource` in `listItems` and the row mark in `renderList`; the
  list-filters test asserts that the attention filter keeps only the sources.
  `graphModes` and `nodeTypes` are exported from `presentation.mjs`;
  `graphViewTransition` and the `showGraph` panel loop use `graphModes`, and
  `app.mjs` checks at start that `#graph-mode` and `#filter-type` offer the
  two lists in order (labels stay in `index.html`). The findings attention
  render uses `update` on `#findings-attention-content` and sets the summary
  text in the same render.
- Node tests (123), the renderer check, the four keyboard flows, and the
  facets, layout, and findings-freshness checks pass. Doc counts unchanged.
- Design-status step still blocked: it requires a `design.md` edit; this pass
  has `design.md` as read-only context.

## 2026-11-18 — code-shaper review 27

- Added 2 steps to be addressed. The design-status step is still open.

## 2026-11-18 — review follow-up 62: code-shaper review 27

- Addressed 2 review steps. `attentionGroupOrder` (`presentation.mjs`) states
  the group order; each classification has an in-group `rank` (from 0), and
  `attentionComparator` sorts by group position, then rank, then kind.
  `findingsAttention` and the `attentionGroups` table in `render.mjs` derive
  from the list. `endpointAnnotation` keeps only the facts; `unavailableTitle`
  in `render.mjs` makes the title text for the links pane and the
  neighborhood row. The renderer check now asserts the neighborhood text; the
  Node test no longer asserts the removed `message`.
- Node tests (123) and the renderer check pass. Doc counts unchanged.
- Design-status step still blocked: it requires a `design.md` edit; this pass
  has `design.md` as read-only context.

## 2026-11-18 — code-shaper review 28

- Added 2 steps to be addressed. The design-status step is still open.

## 2026-11-18 — review follow-up 63: code-shaper review 28

- Addressed 2 review steps. `bundleEligible(attention)` beside
  `attentionGroupOrder` (`group === 'other'`) replaces the `bundleEligible`
  field in the classification literals; `bundleRows` uses it. The
  neighborhood row appends the unavailable-title paragraph only when
  `annotation.cause` is set.
- Node tests (123), the renderer check, and the neighborhood check pass. Doc
  counts unchanged.
- Design-status step still blocked: it requires a `design.md` edit; this pass
  has `design.md` as read-only context.

## 2026-11-18 — code-shaper review 29

- Added 1 step to be addressed. The design-status step is still open.

## 2026-11-18 — review follow-up 64: code-shaper review 29

- Addressed 1 review step. `flaggedGroups` beside `attentionGroupOrder`
  (`presentation.mjs`) states the flagged groups; `bundleEligible`, the
  drawer groups of `findingsAttention`, `tally`, and `needsAttention` derive
  from it.
- Node tests (123), the renderer check, and the findings-freshness check
  pass. Doc counts unchanged.
- Design-status step still blocked: it requires a `design.md` edit; this pass
  has `design.md` as read-only context.

## 2026-11-18 — code-shaper review 30

- Added 1 step to be addressed. The design-status step is still open.

## 2026-11-18 — review follow-up 65: code-shaper review 30

- Addressed 1 review step. `flaggedNouns` (`presentation.mjs`) maps each
  flagged group to its count noun; `flaggedGroups` derives from its keys and
  is no longer exported. `attentionCounts` joins one part for each flagged
  group; the subject goes in the first part. Texts unchanged.
- Node tests (123), the renderer check, and the findings-freshness check
  pass. Doc counts unchanged.
- Design-status step still blocked: it requires a `design.md` edit; this pass
  has `design.md` as read-only context.
