# Implementation checklist

Execute in order under [plan.md](plan.md). Acceptance numbers refer to
[design/acceptance.md](design/acceptance.md). Each slice ends with focused tests,
dated evidence in implementation.md, and a commit. All nine implementation slices are complete. Evidence limits remain explicit below.

## Slice 1 — Fixtures and contract evidence

- [x] Run the existing Python and Node suites; record baseline results and tool versions.
- [x] Add temporary-repository fixtures for staged-only changes, new/retired/isolated nodes, typed parallel edges, cycles, and overlapping facets; verify real graph/node outputs.
- [x] Add fixture transitions for all freshness statuses, unavailable pinned history, and malformed pins; verify real CLI outputs.
- [x] Add fixture transitions for known conflicts, same-revision occurrences, and large numbers; verify real CLI outputs.
- [x] Extend the entry barrier to report CLI arguments before the real CLI runs; verify ordered release and cleanup without a production route or option.

## Slice 2 — Service read boundary

- [x] Extend history/resolve contract validation; test real retained scopes, identity, revision, required fields, complete commit lists, exact transport, and catalog-error state.
- [x] Extend contract validation for validate and both status forms; test real success scopes and required fields.
- [x] Add negative contract tests for mismatched results and malformed payloads; verify error scope, requested/reported state differences, and exact integer conversion.
- [x] Extend ReadAdapter with the fixed read table and parameter checks; test invalid IDs, revisions, states, flags, and write operations start no process.
- [x] Add repeatable startup conflict-file options; test cwd-relative absolute paths, preserved order on every command, and startup success with invalid or missing files.
- [x] Add fixed GET read routes and browser request encoding; test permitted parameters, duplicate/unknown parameters, HTTP admission, and rejected methods before CLI execution.
- [x] Run launcher, adapter, contract, HTTP, and process-cleanup tests; record results and commit slice 2 with slice-1 evidence if not already committed.

## Slice 3 — Scheduling and semantic foundation

- [x] Implement regional result state with separate good result, failure, identity, generation, and provenance; test identity-scoped stale retention and service failures without invented observations.
  Pure transitions are tested; connect them to the queue and UI in the following items.
- [x] Implement pure queue transitions; test sequential admission, superseded unsent drops, obsolete response rejection, continuation after failure, removal, and conditional skips.
- [x] Add pure change-table request planning; test read order, fixed states, identities, history retention, and evidence removal with the real queue transitions.
- [x] Add send-time basis request resolution; test exact pins and rejection of missing, ambiguous, unpinned, or retained stale status.
- [x] Add the browser queue driver and verify change-table reads, conditional basis resolution, and failure continuation through real Chromium/service/CLI reads.
- [x] Verify driver Refresh/selection overlap with a real CLI entry barrier: sequential sends, superseded unsent detail drops, and remaining findings before new detail.
- [x] Verify an obsolete sent detail response is discarded at the driver boundary with a real CLI entry barrier; the replacement detail and status complete.
- [x] Connect the driver to app controls and regional rendering; verify selection, Back, Refresh, and state changes with real browser reads.
- [x] Verify control-driven overlap and obsolete sent responses with real entry barriers.
- [x] Add Working/HEAD selection and page-open scheduling; verify graph, validate, status-all open order and selected-state reads.
- [x] Verify fixed-state exclusion through app controls when history and evidence are connected.
- [x] Add pure representation selection, region defaults, nested overrides, fallback diagnostics, and independent priority mapping; test every supported pair and unchanged meaning under priority changes.
- [x] Connect proposition list rendering to semantic selection, priority, visible fallback, and styling hooks; verify identity fields and unchanged meaning in Chromium.
- [x] Connect existing detail proposition and relationship renderers to semantic inputs and hooks; verify literal identity, emphasis, fallback, and navigation in Chromium.
- [x] Connect new finding, occurrence, overview, and evidence renderers to semantic inputs as those features are added.
- [x] Verify neighborhood-center semantic overrides with real CLI inputs in Chromium: supported intents, independent priority, unchanged identity and siblings, visible HTML fallback, and restored defaults.
- [x] Add pure regional display inputs; test waiting without a block, separate requested/reported states, stale content provenance, and failure precedence.
- [x] Add regional observation DOM rendering; verify waiting/no-read blocks, load hooks, failure precedence, retained provenance, and requested/reported state labels in real Chromium.
- [x] Connect regional observations to graph, detail node/status, and findings parts; verify state labels through controls.
- [x] Verify catalog-state mismatch through app Refresh: requested HEAD, reported working, and separate stale HEAD results in all connected regions.
- [x] Connect history/evidence observation parts when added; verify their catalog-state mismatch.
- [x] Verify list/detail/overview identity, revision, lifecycle, and pending values through app controls in both selected states with unchanged repository inputs, including pending changes.
- [x] Run focused queue, presentation, and browser-state tests; record results and commit slice 3.

## Slice 4 — Exploration

- [x] Add pure facet/search inputs and whole-graph summary counts; test overlapping exclusions, absent selections, and dual-pending totals.

- [x] Add AND-combined facets/search and clear controls; verify overlapping hidden counts and retained absent-value filters after refresh.
- [x] Add whole-graph summary controls and non-interactive pending counts; verify filter independence, facet application, and not-pending totals in Chromium.
- [x] Verify dual-pending summary totals through real browser reads (acceptance 2), including filter independence and HEAD pending indicators.
- [x] Add relationship membership labels; verify visible, hidden, and absent endpoints, filter updates without node reads, and preserved node content/navigation.
- [x] Add pure node-only neighborhood layout inputs; verify deterministic ordering, typed parallel arrows, cycles, isolated nodes, exact pins, and uncapped rows.
- [x] Render the node-only neighborhood SVG; verify exact pins, overview center, text alternative, non-interactivity, and preserved list navigation in Chromium.
- [x] Extend diagram browser coverage to typed parallel arrows, Refines direction, cycles, isolated nodes, and narrow layouts.
- [x] Run exploration browser tests in both states, including pending/no-committed-reference cases; record results and commit slice 4.

## Slice 5 — Findings and detail freshness

- [x] Add pure findings inputs for category counts, filters, CLI totals, and stable priority; test absent severity, zero status, empty results, and unchanged meaning.

- [x] Render structural diagnostics with CLI totals, semantic hooks, endpoint navigation, empty text, and separate unavailable text; verify real validate data in Chromium.
- [x] Render freshness entries and stream diagnostics with status counts, literal CLI fields, semantic hooks, endpoint controls, and unavailable/empty states; verify real status data in Chromium.
- [x] Complete freshness Inspect evidence controls with slice 7; verify full stream failure diagnostics and retained observations in acceptance 4.
- [x] Add persistent per-stream category controls with existing priority, counts, and endpoint rendering; verify zero status, search independence, and retention through state changes, Refresh, and failed reads in Chromium.
- [x] Extend browser category coverage to absent structural severity and independent simultaneous stream filters (pure inputs already tested).
- [x] Add pure detail freshness inputs matched by the complete edge key; test exact pin disagreement, absent observations/entries, and incoming-source guidance.
- [x] Render detail freshness under its separate status observation; verify real status fields, retained/absent status content, and incoming-source navigation in Chromium.
- [x] Extend detail freshness browser coverage to real between-read pin disagreement and failed status with visible node relationships through app controls.
- [x] Verify all four freshness states, A–B–C direct-only freshness, Refines exclusion, and unavailable-history whole-stream failure with attributed errors and retained observations in Chromium.
- [x] Complete acceptance-4 catalog-failure transitions after history/evidence integration; record results and commit slice 5.

## Slice 6 — Retained history

- [x] Add pure history and historical-text inputs; test separate same-revision occurrences, exact references, complete metadata/commits, literal content, and empty results.

- [x] Render history occurrence metadata, full commit disclosures, pre-numbering counts, and exact revision controls; verify real retained data and provenance in Chromium.
- [x] Connect explicit history Load and occurrence rendering to the app-owned retained observation.
- [x] Render literal resolve occurrences with historical labels, exact identities, semantic hooks, and full commit disclosures; verify real retained data in Chromium.
- [x] Connect revision selection and literal resolve occurrences in a distinct app-owned historical part; test exact identities and numbers.
- [x] Verify loaded history lifecycle through app controls: Refresh stales results, state changes preserve them, different IDs remove them, and same-ID selection preserves history without a Back entry.
- [x] Verify Refresh stales queued and in-flight history results through app controls with real entry barriers.
- [x] Verify Refresh stales queued and in-flight historical text through app controls with real entry barriers.
- [x] Verify retained history and historical-text catalog failures, separate requested/reported states, retained content, and independent recovery through app controls.
- [x] Verify initial history failure without invented retained content, preserved detail, explicit retry, and recovery through app controls.
- [x] Complete unavailable-content browser coverage; record results and commit slice 6.
  Direct renderer input covers false availability; current successful CLI occurrences
  always have exact content. Real read failures are covered separately.

## Slice 7 — Link evidence

- [x] Add optional Inspect controls to detail relationship and freshness renderers; verify exact edge identity, incoming direction, location hooks, kind eligibility, and no navigation in Chromium.
- [x] Connect app Inspect, evidence observations, agreement, comparison panes, occurrence choice, endpoint selection, and Close; verify ordinary fixed-state reads, state exclusion, and replacement-control focus in Chromium.
- [x] Verify app evidence for an absent pin: continued HEAD endpoint reads, skipped resolve, no invented basis frame, and removal of another edge's retained basis.
- [x] Verify absent status entry through app Inspect: successful empty status, continued HEAD endpoint reads, incomplete agreement, and skipped basis without an invented observation.
- [x] Verify failed working status through app Inspect: real revision-unavailable error, continued HEAD endpoint reads, incomplete agreement, and skipped basis without an invented observation.
- [x] Verify same-key Inspect after status failure keeps stale basis and status, continues HEAD reads, skips resolve, and recovers on explicit retry.
- [x] Verify same-key Inspect after pin removal keeps stale basis with the no-pin reason, continues HEAD reads, reports pin disagreement, and recovers after explicit repinning.
- [x] Verify duplicate-edge app behavior with real CLI reads: invalid-catalog, continued endpoint attempts, incomplete agreement, and skipped basis.
  Ambiguous successful status is unreachable through the current CLI; pure tests
  cover that defensive branch without substituting browser read responses.
- [x] Add pure four-row evidence agreement inputs and result precedence; test null pins, missing edge, unavailable endpoints, pending-pin disagreement, and unchanged-HEAD-independent agreement.
- [x] Add agreement renderer with four attributed value pairs and per-value provenance; verify real reads and unavailable-input displays in Chromium. App integration remains below.
- [x] Connect agreement inputs to evidence observations and rendering; verify a real target revision commit before read 3, per-value HEAD provenance, disagreement, and explicit retry in Chromium.
- [x] Verify a read-3 commit that changes text and HEAD but no compared value still agrees, with separate old/new provenance and retained basis text.
- [x] Add pure evidence detail inputs with separate working facts/pending flags and HEAD endpoint fields, literal source text, and informational review questions; test unavailable and ambiguous inputs without borrowed values.
- [x] Align evidence review questions with canonical CLI edge kinds; verify real depends-on input and unit coverage for addresses and unsupported kinds.
- [x] Add attributed evidence fact and HEAD endpoint renderers with informational review questions and literal source/current text; verify real reads and unavailable inputs in Chromium.
- [x] Verify evidence renderers with real working retirement and pending endpoints: distinct working/HEAD revisions, lifecycles, literal content, and status-owned pending flags.
- [x] Add comparison pane layout with separate observation/content containers; verify real retained/HEAD text placement and wide/narrow geometry in Chromium.
- [x] Connect attributed facts and source/basis/current panes to app observations and comparison layout; verify distinct pending and lifecycle values across states.
- [x] Add pure basis selection and retention by complete commit list; test changed occurrence sets, unavailable exact content, and no default among multiple occurrences.
- [x] Add retained-basis occurrence renderer and explicit commit-list controls; verify real same-revision choices, full commits, exact content, and single-occurrence display in Chromium.
- [x] Verify retained-basis renderer choice retention after reordering, choice reset for changed occurrence sets, and unavailable exact content in Chromium. Explicit display inputs cover unavailable content; no CLI response is replaced.
- [x] Verify completed same-key Inspect retains the explicit occurrence choice and exact text when the occurrence set is unchanged, using real CLI reads and an entry barrier.
- [x] Verify same-key app retry clears the explicit choice when a real commit adds a retained occurrence: keep text while held, show no default after completion, and allow a new choice.
- [x] Complete occurrence-control acceptance evidence for unavailable exact content: explicit unavailable choice removes earlier text, preserves identity/commits, and permits return to available text without changing observation state. Current successful CLI occurrences always have exact content; this branch has direct renderer evidence only, not app/CLI evidence.
- [x] Verify Close focus fallback after detail changes to an unrelated edge, hidden evidence, cleared content, and no Close reads through real app controls.
- [x] Verify findings Inspect without detail selection, replacement-control Close focus, category-hidden control fallback, retained evidence during filtering, and no filter/Close reads.
- [x] Verify Close during evidence status read 1 with a real entry barrier: immediate removal, restored focus, dropped unsent endpoint/basis reads, and discarded late status after subsequent detail reads complete.
- [x] Verify same-key Inspect during the first status read with a real CLI barrier: replacement evidence completes, older unsent reads drop, sequential sends hold, and Close restores focus.
- [x] Verify different-key Inspect during status with two real CLI entry barriers: immediate empty replacement, distinguishable late status rejection, dropped old endpoint/basis reads, completed replacement, and Close lookup after findings re-render.
- [x] Verify different-key Inspect during a repeated status read with loaded evidence: same-key retention, immediate source/basis removal for another key, late-response rejection, dropped reads, and findings Close focus.
- [x] Verify different-key overlap with an explicit real retained occurrence choice: same-key retention while held, immediate choice removal on key change, late-response rejection, and no inherited choice after replacement completes.
- [x] Complete same-key/different-key Inspect overlap verification with previously loaded evidence and occurrence choice: immediate removal for another key, dropped reads, discarded late responses, and focus lookup/fallback after re-render.
- [x] Verify an adverse committed source note beside a fresh edge through app Inspect in both selector states: literal markup, visible note, and no viewer judgment.
- [x] Verify full Refresh replaces disagreeing evidence after a between-read commit, with exact model/detail/evidence/findings CLI order and repository preservation.
- [x] Verify full Refresh keeps an explicit occurrence choice for an unchanged set: stale chosen text while evidence status is held, completed replacement reads, exact read order, and Close focus after detail replacement.
- [x] Verify evidence endpoint semantic overrides with real CLI inputs in Chromium: supported intents preserve fields and literal text, priority changes no meaning, unsupported intent shows a local fallback, and sibling parts stay unchanged.
- [x] Verify history-list and historical-text occurrence semantic overrides with real retained CLI inputs in Chromium: supported intents, unchanged meaning and exact revision controls, independent priority, local fallback, sibling/provenance isolation, and clean normal rerender.
- [x] Verify basis occurrence semantic overrides in Chromium: supported intents, independent priority, complete choice identity, local fallback, unchanged chosen text and sibling/provenance, and restored defaults.
- [x] Verify structural and freshness finding semantic overrides with real CLI inputs in Chromium: supported intents, independent priority, local fallback, unchanged literal fields, endpoint/Inspect identity, sibling isolation, and restored defaults.
- [x] Verify evidence-fact semantic overrides with real CLI inputs in Chromium: supported intents, separate priority signals, literal status fields and pending flags, local fallback, unchanged HEAD siblings, and restored defaults.
- [x] Verify stale Depends on and Addresses edges through real app Inspect in both selector states: distinct informational review questions, pinned basis versus advanced current text, agreement, and no viewer judgment.
- [x] Verify a pending source pin change through real app Inspect in both selector states: pending working status, committed old source pin, basis from the new working pin, and evidence disagreement.
- [x] Verify startup known-conflict evidence through real app/CLI reads: displayed error, continued HEAD endpoints, incomplete agreement, skipped basis without invented provenance, and repository/conflict-file preservation.
- [x] Verify full Refresh after working pin removal keeps exact earlier basis with stale retained provenance and the no-pin reason, completes new endpoint reads, and skips resolve through real app/CLI reads.
- [x] Run the combined evidence suite with read-3 commit barriers, kept-basis no-read states, adverse prose, and semantic overrides; record results in [evidence-acceptance.md](evidence-acceptance.md).
- [x] Complete acceptance 6–7 reconciliation: verify the no-write/no-confirmation boundary in slice 8 and overview/cross-representation semantic coverage in slice 3 before declaring slice 7 complete.

## Slice 8 — Integrated acceptance

- [x] Verify acceptance-8 overlapping Refresh/selection order, Close during read 1, same-ID selection, and stale history responses with real barriers.
  The combined 15-test run is mapped in evidence-acceptance.md; failure-code and
  mutation-detection checks remain separate open obligations.
- [x] Update model-region failure tests for regional stale retention and explicit recovery; verify writer-busy, recovery-required, timeout, unavailable CLI, disconnection, and removed startup conflict input through real browser/service reads.
- [x] Verify initial graph and findings failures for writer-busy, recovery-required, invalid-conflict, unavailable CLI, timeout, and disconnection; check no invented retained content/provenance and explicit Refresh recovery.
- [x] Verify initial detail-node and detail-status failures for the six dependency failures: no invented retained content/provenance, unchanged model regions, and explicit Refresh recovery.
- [x] Verify initial and retained history-list failures for the six dependency failures: actual provenance only, unchanged model regions, stale retained occurrences, and explicit Load recovery.
- [x] Verify initial and retained historical-text failures for the six dependency failures: actual provenance only, unchanged model/history observations, stale retained text, and explicit revision-selection recovery.
- [x] Verify initial and retained evidence status/source/target failures for the six dependency failures: actual provenance only, unchanged model observations, stale retained evidence, skipped basis without invented reads, and explicit Inspect recovery.
- [x] Verify initial and retained conditional-basis disconnection: successful status/endpoints and agreement, actual failure provenance only, stale retained text, unchanged model observations, and explicit Inspect recovery.
- [x] Verify initial and retained conditional-basis writer-busy failures with a real operation lock acquired at resolve admission: successful evidence inputs, null CLI failure state, stale retained text, and explicit Inspect recovery.
- [x] Verify initial and retained conditional-basis recovery-required failures with an unfinished journal created at resolve admission: successful evidence inputs, null CLI failure state, preserved journal and stale text, and explicit Inspect recovery.
- [x] Verify initial and retained conditional-basis unavailable-CLI and timeout failures at resolve admission: successful evidence inputs, no invented CLI provenance, stale retained text, and explicit Inspect recovery.
- [x] Verify initial and retained conditional-basis invalid-conflict failures with a startup conflict file removed at resolve admission: successful evidence inputs, actual null-state failure provenance, stale retained text, and explicit Inspect recovery.
- [x] Verify incompatible error envelopes at the pure contract boundary for every read shape, using real invalid-conflict results: reject successful payload fields, wrong effect/format/scope, malformed error detail, and exit-status mismatch. This is not browser incompatible-output evidence.
- [x] Verify browser incompatible-output failures for initial and retained model, history, historical text, evidence, and conditional basis reads using real CLI help output; check provenance, stale retention, and explicit recovery. This exercises non-JSON rejection, not every malformed envelope shape.
- [x] Verify initial and retained conditional-basis catalog failures at resolve admission: requested retained/reported working, successful evidence inputs, stale earlier text, unchanged malformed catalog, and explicit Inspect recovery.
- [x] Verify initial and retained-result failures per region, including catalog-state mismatch, writer-busy, recovery-required, timeout, invalid-conflict, disconnection, and incompatible-output.
  Model and history failures and evidence status/source/target dependency failures are covered; conditional basis disconnection, writer-busy, recovery-required, unavailable CLI, timeout, and invalid-conflict are covered; incompatible-output now has browser coverage; conditional basis catalog mismatch is covered. Initial and retained catalog failures now cover model, detail, history, historical text, and evidence, including working-state failure provenance and explicit recovery.
- [x] Verify hostile historical text and diagnostics through real CLI/HTTP/Chromium reads: literal markup, exact large historical revision, no active elements or external page requests, stale regional provenance, and explicit recovery.
- [x] Verify hostile source, current target, and retained basis text through real CLI/HTTP/Chromium evidence reads: inert markup, exact large revisions and pin, agreement, and no external page requests.
- [x] Verify new-read invalid ID, revision, state, and extra-parameter rejection before process admission; reject write-route attempts and run live HTTP/browser policy regression. Confirmation-control and complete provenance reconciliation remain below.
- [x] Verify loaded exploration/history/evidence has no judgment, write, or confirmation controls, and every observed API request uses GET on a fixed read route without a write payload.
- [x] Verify hostile historical content, injection rejection, exact large numbers, complete provenance, HTTP policy, and absence of write routes or confirmation controls.
  Complete disclosure checks use eight real read shapes; safety evidence and its
  limits are mapped in evidence-acceptance.md.
- [x] Reconcile existing keyboard exploration with regional status text, retained detail, explicit-state URLs, and real accessibility-tree failure/loading checks. New-control keyboard and narrow-layout coverage remains below.
- [x] Verify real keyboard history Load, revision selection, full commit disclosure, evidence Inspect, endpoint selection, and Close focus to the original and replacement detail controls.
- [x] Verify actual accessibility-tree names for state/facet selectors, clear filters, history Load/revision, Inspect, and evidence endpoint/Close buttons; verify visible keyboard focus for selectors and endpoint controls.
- [x] Verify keyboard findings Inspect, category activation, Close to the current opener and filtered findings fallback, and category reset with real Chromium/CLI reads.
- [x] Verify keyboard Clear all filters removes active search, restores the full list, and preserves model observations.
- [x] Complete native-select keyboard activation coverage through real Chromium key events: visible-label type-ahead selects Committed (HEAD), Working tree, and all three facets. Facet changes preserve observations; Clear all filters resets them. Earlier unsuccessful popup experiments are not acceptance evidence.
- [x] Verify 320 CSS pixel layout with long identities, exact large revisions, expanded history commit lists, historical text, and loaded source/current/basis evidence; fix observed text overflow.
- [x] Verify keyboard Select source activation from target detail: new source detail observation, retained open evidence, Close focus, and Back traversal, while keeping the target-detail Close check.
- [x] Verify keyboard choice between same-revision retained occurrences: accessible names, visible focus, exclusive pressed state, distinct literal content, full commit disclosure, unchanged basis observation, and Close focus.
- [x] Verify model-summary buttons by real keyboard activation: accessible names, visible focus, all three facet values, unchanged list totals and observations, and keyboard reset.
- [x] Verify multiple retained occurrence choices at 320 CSS pixels with real keyboard input: visible focus, accessible names, unclipped controls, expanded commit lists, and exact chosen text.
- [x] Verify narrow layout after detail freshness and both findings streams complete, with all model provenance disclosures expanded and the complete long finding identity and Inspect control present.
- [x] Verify freshness finding source/target buttons by keyboard: accessible names, visible focus, new detail observations, and unchanged findings provenance.
- [x] Verify structural finding severity/reset and source/target controls by real keyboard: names, visible focus, new detail observations, and unchanged structural provenance.
- [x] Verify structural severity/reset and endpoint controls at 320 CSS pixels, including keyboard expansion of structural provenance, visible focus, and unclipped controls.
- [x] Reconcile remaining labels/focus, text states, and narrow layouts for all new controls and panes (acceptance 10). See the clause-to-evidence map in evidence-acceptance.md.
- [x] Verify repository bytes, Git index, and HEAD preservation in ordinary and linked worktrees, allowing only the documented lock.
  Real HTTP/CLI coverage exercises all read shapes in both model states, retained
  history/resolve, and distinct staged, unstaged, and untracked local bytes.
  The oracle checks worktree bytes, index bytes/entries, and HEAD, not all Git metadata.
- [x] Run bounded OS-isolated offline exploration through every new read; record packaged-asset/local-read evidence without browser-wide silence claims.
- [x] Apply and revert targeted test mutations for ignored Refresh, omitted reads, and obsolete-response handling; record detection.
  All three faults were detected and restored; see implementation.md. Slice 8
  is complete; Systura handoff remains in slice 9.

## Slice 9 — Handoff

- [x] Update task-014 browser observation assertions for the regional UI (empty: initial graph hold; changes: node provenance; keyboard status assertions are reconciled in slice 8).
- [x] Run both complete regression suites; record versions, results, acceptance-1–12 coverage, and remaining evidence gaps. See evidence-acceptance.md: 412 Python tests and 69 Node tests pass; later focused runs complete accessibility and handoff.
- [x] Reconcile all eight project decisions with implementation and Systura indexes; record new/existing IDs and paths, including a new decision dependent on VIEW-D8, without inventing reviewed pins.
- [x] Update viewer/README.md with operations, startup options, limits, prototype status, and actual verification evidence.
- [x] Update ramora/systura-viewer.md, viewer-model INDEX status, integration-boundary read/remaining-work sections, and the concise mementum/state.md snapshot.
- [x] Validate Systura records, indexes, and documentation links; record deferred work and final evidence in task artifacts, then commit slice 9 without claiming full conformance.

## Implementation review follow-ups — 2026-11-17

- [x] Preserve keyboard focus and open disclosures when unrelated regions update.
  `viewer/app.mjs` calls `show()` for every queue notification and category change;
  it rebuilds all observation blocks, both findings streams, and most evidence
  content even when their inputs have not changed. In real Chromium, focusing and
  activating a freshness category button moves focus to `document.body`. Opening
  graph provenance and selecting a proposition closes that unrelated disclosure.
  This also repeats full findings rendering for every read transition. Update only
  changed regions, preserve disclosure state, and retain or restore focus when an
  active control must be replaced. Use the existing graph/detail/history identity
  checks as the local pattern. Add a focused regression for category activation and
  unrelated selection/read completion, including evidence commit disclosures.

- [x] Show the required pending-state and absent-committed-reference information.
  `renderList` in `viewer/render.mjs` shows only the Boolean `pending`, not the
  `index`/`working` values supplied by `pending_states`. `renderDetail` prints
  `committed_reference: null` rather than “No committed reference”. The design's
  state-selection section requires those visible distinctions. Render the actual
  pending states in list items and an explicit absent-reference label in detail.
  Keep raw CLI values unchanged. Extend the existing pending/facet checks: the
  current facet test explicitly accepts the raw string `null` and does not catch
  this omission.

- [x] Connect the priority rules to actual detail freshness, agreement, and read
  displays, not only to the pure priority function. `renderDetailFreshness` applies
  relationship semantics to the node edge and appends status fields without a
  Finding representation. A real between-read pin disagreement therefore has
  `data-role="relationship"` and `data-priority="low"`. The design requires status
  entries to be Findings and disagreement to have high priority. Observation and
  agreement renderers also omit priority hooks, so failed reads, retained stale
  data, and evidence disagreement do not receive their specified emphasis. Apply
  the existing priority function at these rendering boundaries and add focused DOM
  assertions for high/medium priority, while preserving status, reason, identity,
  provenance, and controls.

- [x] Correct the stale completion statements in `ramora/systura-viewer.md` and
  `systura/systura-viewer/INDEX/integration-boundary.md`. Both still say native-select
  activation, final accessibility reconciliation, and the Systura decision handoff
  remain open. The task evidence and VIEW-D13–VIEW-D20 mapping record those steps
  as complete. Reconcile these descriptions with the recorded evidence and retain
  its limits; do not imply approval or completion of the new review follow-ups.

## Implementation re-review follow-up — 2026-11-17

- [x] Label detail freshness entries with their read state when node and status
  observations show different states. `viewer/app.mjs` passes the retained status
  result to `renderDetailFreshness`, but `viewer/render.mjs` never compares its
  state with the node observation or renders the required per-entry state label.
  After a working-state detail load, switching to HEAD can show a new HEAD node
  beside retained working-state freshness entries while the status read waits or
  loads. Those entries currently show no working-state label. This violates
  `design/semantic-presentation/representation-selection.md` (Read-state label).
  Compare the states of the actual supplying observations, not the selector, and
  label each freshness entry when they differ. Preserve separate provenance and
  stale labels. Add a focused regression for this mixed-state transition, including
  retained status after failure. A real Chromium probe using the existing
  `test_systura_viewer_detail_freshness.py` fixture confirmed the missing label;
  the existing 69 Node and 28 focused Python checks passed without detecting it.

## Test review follow-ups — 2026-11-17

- [x] Remove standalone tests of task-015 fixture helpers from viewer acceptance
  coverage. `tests/test_systura_viewer_fixtures.py` tests
  `exploration_model`, `stage_freshness_changes`, and
  `commit_retained_occurrences` by calling the unchanged CLI directly. None of
  these tests exercises viewer production code. Keep the fixture helpers, but
  move any unique viewer-relevant assertions into the existing adapter, contract,
  presentation, or browser tests that consume their state. Remove redundant
  fixture-only tests rather than adding another test layer. Preserve necessary
  public CLI contract checks in tests of the viewer's contract boundary.

- [x] Replace exact neighborhood geometry assertions with design invariants in
  `viewer/tests/presentation.test.mjs`. The neighborhood tests require x values
  `80`, `400`, and `720`, an isolated height of `160`, and an exact endpoint
  property set. The design requires left/center/right ordering, deterministic
  layout, ID-only endpoint labels, and no edge cap, not these coordinates or this
  object shape. Assert relative positions, bounds, edge identity/order, and no
  borrowed proposition fields instead. A spacing change or harmless layout
  metadata addition must not fail the tests while those requirements still hold.

- [x] Make the new `ReadDriver` infrastructure dependencies injectable and nullable
  without mocks, substituted behavior, or test-only production options.
  `viewer/driver.mjs` directly imports `readRequest` and reads `new Date()`;
  `viewer/reads.mjs` directly calls global `fetch`. Thus driver tests such as
  `tests/test_systura_viewer_driver_ordering.py` require a live browser, HTTP
  service, CLI, and Git repository even to check scheduling transitions. Provide
  a production-supported boundary whose disabled infrastructure is controlled
  by explicit state, and use that state for narrow driver checks. Keep real
  transport integration and the design-required entry-barrier acceptance checks;
  do not replace them with stubs or relax their ordering assertions. Record any
  new component decision under the project rules.

## Test-shaper review follow-ups — 2026-11-17

- [x] Replace source-text rewriting in the browser failure scenarios with explicit
  scenario functions and data parameters. In
  `tests/test_systura_viewer_browser_failures.py`, `check_failed_refresh` combines
  seven Boolean options and repeatedly uses `page.index`, byte slices, and
  `replace` to turn the retained-model scenario into initial, detail, history,
  historical-text, evidence, and basis scenarios. Historical text rewrites the
  history scenario, and basis rewrites the evidence scenario. A reader cannot
  inspect the executed scenario locally; an unrelated source-string edit can
  break its construction or silently omit a replacement. Keep common browser and
  real-service setup, but give each scenario an explicit entry point and pass
  error code and retention state as data. Preserve current assertions, real
  failure mechanisms, and repository-preservation checks; do not add more cases.

- [x] Make failed browser waits identify the unmet condition. The `until` helper
  in `tests/test_systura_viewer_browser_failures.py` has no deadline or description.
  If a required ready/failed state never appears, the JavaScript catch block never
  reports the failure; Python eventually reports only “Browser did not report a
  result” after 20 seconds. Add named, bounded waits that reject with the expected
  region/state and current observation text, and disconnect their observers on
  success or failure. Keep an outer process watchdog. Check that an intentionally
  unmet state produces the specific diagnostic instead of only the watchdog
  message, then restore the scenario and run representative initial, retained,
  and conditional-basis cases. Do not replace state-based waits with sleeps.

## Documentation review follow-ups — 2026-11-17

- [x] Explain filter counts and retained filter state in `viewer/README.md`.
  The Explore section says filters combine, but does not explain that each
  “Hidden by” count uses the whole graph independently, so counts can overlap
  and their sum can exceed the total hidden count. It also omits that selected
  facet values remain active when absent after Refresh, and that findings
  category filters persist across Refresh and state changes independently of
  proposition search/facets. Document these rules and the separate reset
  controls so users can interpret an empty filtered result after a new read.
  Keep the Ramora usage link aligned. Evidence: `listItems` and `findingList`
  in `viewer/presentation.mjs`, filter/category state in `viewer/app.mjs`,
  `renderFilters` in `viewer/render.mjs`, and the absent-value scenario in
  `tests/test_systura_viewer_browser_facets.py`.

- [x] Add VIEW-D22 to the architecture decision map in
  `systura/systura-viewer/INDEX.md`. The map lists VIEW-D13–VIEW-D20 for task 015
  and VIEW-D21 for later tasks, but omits the implemented task-015 follow-up
  decision for ReadTransport and nullable ReadDriver infrastructure. Link the
  existing `decisions/VIEW-D22-inject-nullable-read-infrastructure.md` record
  and distinguish it from the original eight-choice handoff. The record,
  `systura/decisions-index.tsv`, task project-decisions.md, and
  `ramora/systura-viewer.md` already identify this choice; do not allocate a new
  decision or imply approval.

## Code-shaper review follow-ups — 2026-11-17

- [x] Give exact edge matching one pure implementation. `basisRequest` in
  `viewer/basis.mjs`, `detailFreshness` and `evidenceAgreement` in
  `viewer/presentation.mjs` each implement the source/kind/target predicate;
  evidence agreement repeats it for the source node's outgoing edges. These
  copies govern the same identity invariant but can change independently.
  Reuse a small exact-edge predicate and a status-entry lookup where useful.
  Keep caller-specific rules explicit: evidence and basis require exactly one
  status entry, detail preserves all matching entries, and a missing committed
  edge makes the agreement's edge row disagree and its pin row unavailable.
  Preserve these distinctions with the existing basis, detail-freshness, and
  agreement tests. Do not introduce a general graph abstraction or change the
  CLI contract.

- [x] Separate basis-display decisions from DOM orchestration in
  `viewer/app.mjs` `showEvidence`. Its nested conditional for
  `evidence-basis-message` computes presentation rules while the same function
  coordinates observations, agreement, endpoint rendering, and occurrence state.
  It also calls `evidenceAgreement` with two null endpoints merely to obtain the
  retained status entry, computing unused comparison rows. Use the exact-entry
  lookup directly and move the basis-message decision into a small pure
  presentation function with explicit region/current-status inputs. Preserve
  waiting/loading behavior, failed basis reads, first-open no-pin/no-entry text,
  and distinct stale retained-basis explanations after a skipped read. Add
  table-driven checks for these decisions and retain existing real-browser
  evidence. Keep current and retained status inputs separate; this is a
  behavior-preserving change, not a new evidence-state framework.

## Code-shaper re-review follow-up — 2026-11-17

- [ ] Replace chained source-text edits in
  `tests/test_systura_viewer_evidence_ordering.py` `check_status_overlap` with
  explicit browser scenarios and data parameters. The helper uses `page.index`,
  slices, and repeated `replace` calls to derive same-key, different-key, loaded,
  chosen-occurrence, changed-set, and Refresh scenarios from the Close scenario.
  Later edits depend on text inserted by earlier edits; some replacements affect
  multiple locations. Thus the executed scenario cannot be understood locally,
  and a harmless source edit can remove an action or assertion without a clear
  construction error. Apply the explicit-scenario approach already used for the
  browser failure tests to this separate ordering module. Keep common real
  service setup and CLI entry barriers. Preserve all eight cases, exact HTTP/CLI
  order checks, late-response consumption, occurrence-choice assertions, Close
  focus, and repository-preservation checks. Do not add cases or replace real
  responses. Run the existing eight tests after the change.
