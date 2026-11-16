# Implementation notes

## 2026-11-16 — Architecture review

- No architectural review feedback. Reviewed architectural fit within the fixed scope;
  did not review plan.md or steps.md.
- `ramora/META.md` and `doc/architecture.md` are absent. Architecture context is in
  `ramora/system-design/INDEX.md` and its principle catalog. Viewer-specific authority
  is in `systura/systura-viewer/INDEX.md`, its linked definitions, and the public CLI
  contract at `systura/systura/revision-tooling.md`.

## 2026-11-16 — Ambiguity review

- Ambiguity review added 2 new design steps. Scope unchanged; did not review
  plan.md or steps.md.

## 2026-11-16 — Inconsistency review

- No new inconsistency review feedback. Scope unchanged; the two ambiguity
  follow-ups remain open. Did not review plan.md or steps.md.

## 2026-11-16 — Design follow-up handoff

- `scripts/systura_graph.py` confirms that `neighbourhood` returns incoming/outgoing
  edges and `graph` returns all edges. Use this as contract evidence only, not as a
  viewer import. For observation ownership, preserve the provenance rules in
  `systura/systura-viewer/requirements/VIEW-R4-identify-model-state-and-evidence-scope.md`.
- For HTTP policy, distinguish preventing a request from executing from preventing
  another origin from reading its response; disabling CORS alone does not establish
  request rejection. Check the policy against
  `systura/systura-viewer/decisions/VIEW-D3-use-a-request-token-and-localhost-by-default.md`;
  its secret-token obligation applies to writes, not automatically to this read slice.

## 2026-11-16 — Relationship observation follow-up

- Public read envelopes use scope `complete` for graph and `node` for detail.
  Node diagnostics are filtered to the selected source ID, even though incoming
  edges are included (`scripts/systura_review.py`, `PROJECTIONS` and `run`). Do not
  treat detail diagnostics as a complete neighborhood validation report.
- Detailed exploration rules are linked from design.md to keep design sections
  below the Ramora size limit. No application code changed.

## 2026-11-16 — HTTP policy follow-up

- A standard-library header-parser check showed that `headers.get("Host")` returns
  only the first duplicate value. Use all field occurrences when enforcing the
  duplicate-header rules; the same applies to Origin and fetch metadata.
- The request-policy matrix is acceptance work, not browser test evidence from
  this design-only pass. Verify actual Chromium fetch headers during implementation.

## 2026-11-16 — Ambiguity review after follow-ups

- No new ambiguity review feedback. The two prior follow-ups are resolved in the
  linked design sections. Scope unchanged; did not review plan.md or steps.md.

## 2026-11-16 — Inconsistency review after follow-ups

- No new inconsistency review feedback. Checked the revised linked design sections
  against design.md, decision records, viewer requirements, and the CLI contract.
  Scope unchanged; did not review plan.md or steps.md.

## 2026-11-16 — Review evidence handoff

- This review checked document agreement, not executable behavior. No CLI or browser
  tests were run; do not use the review outcomes as implementation acceptance evidence.

## 2026-11-16 — Plan ambiguity review

- No new ambiguity review feedback on plan.md and steps.md. Steps remained read-only;
  no design steps added. No implementation tests ran.

## 2026-11-16 — Plan inconsistency review

- No new inconsistency review feedback across the task files, including plan.md and
  steps.md. Steps remained read-only; no design steps added. No implementation tests ran.

## 2026-11-16 — Plan review handoff

- Existing CLI test references: `tests/test_systura_graph.py` covers node adjacency,
  content, and pending-state projections; `tests/test_systura_decimal_limits.py`
  covers exact 100-digit values; `tests/test_systura_operation_lock.py` covers busy
  and unfinished-journal errors. Use these as contract references, not viewer
  acceptance evidence. Some test helpers import private CLI modules; do not copy
  those imports into the viewer adapter.

## 2026-11-16 — Slice 1a: public result contract

- Added `scripts/systura_viewer_contract.py`: pure graph/node envelope validation,
  strict JSON decoding, and recursive integer-to-decimal-string browser transport.
  No CLI implementation imports or runtime dependencies. Execution is not yet wired.
- Real public CLI reads revealed that `unknown-id` errors have null scope. Accept
  null scope only on errors; successful reads must have the expected operation scope.
- Temporary-Git tests cover six edge kinds, retired/isolated/new nodes, missing pins,
  staged-only pending changes, literal content, and exact 100-digit values. Tests
  compare repository bytes, Git index entries, and HEAD around successful reads.
- Verification: `python3 -m unittest tests.test_systura_viewer_contract
  tests.test_systura_graph tests.test_systura_decimal_limits` — 22 tests passed.
- Next: implement the same-checkout process adapter, root/ID validation, serialized
  reads, deadlines and child cleanup. Exercise early busy/recovery envelopes there;
  direct CLI contract tests do not establish service lifecycle or browser acceptance.
  No design change or blocker. Existing unrelated working-tree edits were preserved.


## 2026-11-16 — Slice 1b: bounded public process reads

- Added viewer-owned process runner and fixed read adapter. Root validation requires
  the canonical Git top level. Reads serialize; the default deadline is 30 seconds.
  Timeout kills and reaps the child. Shutdown closes admission before child cleanup.
- Real option-like ID testing found that the shared CLI intercepted `--help` after
  `--`. Its early help check now respects option termination. This is needed to read
  literal IDs; no model rule or output schema changed.
- Verification: `python3 -m unittest tests.test_systura_viewer_process
  tests.test_systura_viewer_contract tests.test_systura_operation_lock` — 17 passed.
  Tests cover literal hostile IDs, exact large revisions, unchanged repository/index/
  HEAD, invalid requests/roots, missing executable, closed admission, and timeout
  with an OS check that the child no longer exists. No dependencies added.
- Next: test active shutdown and serialized reads with deterministic barriers; wire
  busy/recovery and abnormal-output cases through the adapter. Full CLI regression
  remains pending. Existing contract fixtures still need full adapter coverage.
  The service and browser are not implemented. No human decision is required.


## 2026-11-16 — Slice 1c: adapter contract and coordination evidence

- Existing real-Git fixture reads now use ReadAdapter, including all six edge kinds,
  100-digit revisions/pins, retired/isolated nodes, and staged/new pending content.
  Assertions also cover node provenance, incoming ownership, and committed references.
- Real held locks and unfinished journals return `writer-busy` and
  `recovery-required` through adapter validation with null scope. Reads preserve
  model bytes, Git index entries, HEAD, and the unfinished journal; no repair occurs.
  CLI-private helpers are used only to establish test infrastructure, not in the viewer.
- Verification: `python3 -m unittest tests.test_systura_viewer_contract
  tests.test_systura_viewer_process tests.test_systura_operation_lock` — 19 passed.
- Next: adapter missing-CLI/abnormal-output coverage and deterministic active-shutdown
  and serialization tests remain. The combined adapter checklist item stays open
  because timeout/shutdown evidence currently covers the runner only. No API,
  dependency, or design-scope changes. No blocker.


## 2026-11-16 — Slice 1d: adapter failure boundary

- Real child-process fixtures now cover missing CLI, abnormal exit with retained
  stderr, malformed JSON/UTF-8, unsupported format, missing fields, wrong field
  types, boolean revisions, and exit/envelope disagreement. Failures remain distinct
  exceptions, not empty graph results. No production API or dependency changed.
- Verification: `python3 -m unittest tests.test_systura_viewer_process
  tests.test_systura_viewer_contract tests.test_systura_operation_lock` — 22 passed.
- Next: active-shutdown and serialized-read barriers, plus timeout through the
  adapter, still need evidence before service work. Process fixtures use temporary
  executable Python files; no mocks or production test-only paths were added.


## 2026-11-16 — Slice 1e: adapter lifecycle evidence

- Real socket barriers establish that a child is active before shutdown. Adapter
  shutdown reaps that child, returns `stopped` for active and queued reads, rejects
  later reads, and permits repeated close. Adapter timeout returns `timeout` and
  leaves no live child. No mocks, production changes, or dependencies were needed.
- Verification: `python3 -m unittest tests.test_systura_viewer_process
  tests.test_systura_viewer_contract tests.test_systura_operation_lock` — 24 passed.
- Next: add successful concurrent-read serialization evidence before service work.
  The shutdown test does not establish ordering of two successful reads. Service
  Ctrl-C acceptance remains separate from adapter close coverage. No blocker.


## 2026-11-16 — Slice 1f: successful serialized reads

- Added concurrent graph/node coverage with real children. Socket barriers control
  child release; a nonblocking OS lock rejects overlapping child execution. Each
  wrapper runs the public CLI and returns its actual output. Results match direct
  reads, children are reaped, and repository state is unchanged.
- Verification: `python3 -m unittest tests.test_systura_viewer_process
  tests.test_systura_viewer_contract tests.test_systura_operation_lock` — 25 passed.
- Slice 1 is complete. Next: foreground HTTP service, fixed routes/assets, and
  request-policy tests. The exclusion test uses Unix `fcntl`, consistent with the
  current CLI lock environment. No production API, dependency, or scope change.


## 2026-11-16 — Slice 2a: pure HTTP header admission

- Added viewer-owned `systura_viewer_http_policy`: checks all parsed occurrences
  of Host, Origin, and Sec-Fetch-Site against the actual listening port. It returns
  a rejection reason or None; the future handler must apply 403 before dispatch.
  Asset admission checks Host only. No runtime dependencies or scope changes.
- Tests use the real standard-library HTTP header parser, not mocks. They cover
  duplicate/case-insensitive fields, field-edge whitespace, rejected aliases and
  origins, missing/invalid fetch metadata, and default-port serialization. Port 80
  was not bound; no live HTTP, Chromium, or no-child claim follows from these tests.
- Verification: `python3 -m unittest tests.test_systura_viewer_http_policy
  tests.test_systura_viewer_process tests.test_systura_viewer_contract
  tests.test_systura_operation_lock` — 31 tests passed.
- Next: integrate the policy into the foreground HTTP service, with fixed routes
  and assets, no-store/no-CORS responses, and direct HTTP rejection tests before
  marking service checklist items complete. No blocker. No Clojure code changed.


## 2026-11-16 — Slice 2b: live HTTP read boundary

- Added `ViewerServer` and its fixed graph/node handler. It binds only to loopback;
  the caller owns adapter shutdown. Header admission precedes dispatch. Responses
  use lossless integer transport, no-store, no CORS, and distinct transport errors;
  valid CLI error envelopes remain intact with HTTP 200.
- Live socket tests use real CLI reads and a real sentinel executable with a positive
  control to establish no child starts on header rejection. They cover duplicates,
  cross-origin metadata, route/parameter rejection, literal hostile IDs, exact large
  revisions, and repository/HEAD preservation. No mocks or dependencies added.
- Verification: `python3 -m unittest tests.test_systura_viewer_http
  tests.test_systura_viewer_http_policy tests.test_systura_viewer_process
  tests.test_systura_viewer_contract tests.test_systura_operation_lock` — 34 passed.
- Next: launcher and packaged assets; asset requests need Host-only admission rather
  than the API policy used by the current API-only handler. Add process-level Ctrl-C
  and port-conflict tests. Live port-80 and Chromium checks remain unexecuted. No
  scope change or blocker; no Clojure code changed.


## 2026-11-16 — Slice 2c: packaged asset boundary

- Added exact asset routes `/` and `/viewer.css`, resolved only against the viewer
  checkout. Asset GETs use Host-only admission so initial browser navigation can
  load. Other requests retain API admission; no directory or repository serving.
- The static shell states its incomplete exploration status. No JavaScript, runtime
  dependency, model read, or browser acceptance claim was added.
- Live HTTP tests cover asset MIME types, initial-navigation headers, missing and
  duplicate Host, rejected methods, encoded/traversal/query paths, and repository
  preservation. A real sentinel child with a positive control verifies no CLI
  process starts for asset requests or rejected routes. No mocks were used.
- Verification: `python3 -m unittest tests.test_systura_viewer_http
  tests.test_systura_viewer_http_policy tests.test_systura_viewer_process
  tests.test_systura_viewer_contract tests.test_systura_operation_lock` — 35 passed.
- Next: foreground launcher and process-level shutdown/port-conflict tests. The
  complete service checklist remains open. No design-scope change or blocker;
  no Clojure code changed. Unrelated working-tree edits were preserved.


## 2026-11-16 — Slice 2d: foreground launcher

- Added direct `python3 scripts/systura_viewer.py --root PATH [--port PORT]`
  startup without installation. The launcher owns adapter cleanup and listener
  closure; it does not call blocking server shutdown from the serving thread.
- Real-process tests cover required arguments, invalid roots/ports, rejected host
  override, occupied ports, canonical symlink roots, printed URL, asset delivery,
  and idle Ctrl-C exit with a closed listener and unchanged repository/HEAD.
- Verification: `python3 -m unittest tests.test_systura_viewer_launcher
  tests.test_systura_viewer_http tests.test_systura_viewer_http_policy
  tests.test_systura_viewer_process tests.test_systura_viewer_contract
  tests.test_systura_operation_lock` — 38 passed. No mocks or dependencies added.
- Next: prove Ctrl-C cleanup during an active HTTP read at the service boundary;
  adapter cleanup tests and idle launcher exit do not establish that acceptance.
  Complete remaining service matrix checks before browser work. No scope change,
  blocker, or Clojure changes. Unrelated working-tree changes were preserved.


## 2026-11-16 — Slice 2e: active HTTP read shutdown

- Added a process-level Ctrl-C test using unchanged viewer modules in a disposable
  checkout. Its bundled child reports its PID over a socket and waits; this proves
  the HTTP read is active before the signal, without sleeps or mocks. This fixture
  tests lifecycle, not real CLI graph output (covered by separate adapter/HTTP tests).
- The service exits successfully, the child is reaped, and the listener closes.
  Model bytes, Git index entries, and HEAD remain unchanged. No production API,
  dependency, or design-scope change; no Clojure changes.
- Verification: `python3 -m unittest tests.test_systura_viewer_launcher
  tests.test_systura_viewer_http tests.test_systura_viewer_http_policy
  tests.test_systura_viewer_process tests.test_systura_viewer_contract
  tests.test_systura_operation_lock` — 39 passed.
- Next: audit remaining service matrix coverage before browser implementation.
  Browser/header/accessibility acceptance is still pending. Unrelated working-tree
  changes were preserved. No blocker.


## 2026-11-16 — Slice 2f: direct HTTP safety matrix

- Expanded live socket tests for authority aliases, field whitespace/case, duplicate
  fields, and absent/allowed/foreign Origin crossed with rejected fetch metadata.
  Route/parameter and mutation rejection now have no-child evidence with a real
  sentinel executable and positive control. Literal hostile IDs use the real CLI.
  Repository preservation checks pass; no mocks or production changes were needed.
- Verification: `python3 -m unittest tests.test_systura_viewer_http
  tests.test_systura_viewer_http_policy tests.test_systura_viewer_launcher
  tests.test_systura_viewer_process tests.test_systura_viewer_contract
  tests.test_systura_operation_lock` — 41 passed.
- Slice 2 is complete at the direct-client level. Port-80 rules were tested through
  parsed headers; live port-80 binding was not attempted. Chromium request behavior
  still requires Slice 5 evidence. Next: list/detail UI and browser tests. No API,
  dependency, scope, or Clojure changes; no blocker. Unrelated edits were preserved.


## 2026-11-16 — Slice 3a: presentation inputs

- Added `viewer/presentation.mjs`: pure list search/counts and node-only detail
  inputs, separate observation metadata, and directional relationship labels.
  Pins remain decimal strings; absent reviewable pins differ from non-reviewable
  kinds. Refines remains child-to-parent. No graph data enters detail construction.
- Verification: `node --test viewer/tests/*.test.mjs` — 3 passed on Node v26.12.0;
  `python3 -m unittest tests.test_systura_viewer_contract` — 7 passed. Tests use
  plain values and real functions, without mocks. Hostile strings are preserved;
  safe DOM display and network behavior are not yet established.
- Next: consume these inputs in literal DOM rendering, serve the consumed modules
  through the explicit asset allowlist, and add browser read/navigation coverage.
  The static shell is unchanged. Node is a test tool only, not a runtime dependency.
  No scope change, blocker, or Clojure changes. Unrelated edits were preserved.


## 2026-11-16 — Slice 3b: literal DOM boundary

- Added `viewer/render.mjs`: list, detail, and observation renderers accept the
  existing presentation inputs. Authored values use textContent only; endpoint
  buttons return literal IDs. No authored URLs or HTML become active elements.
- Real headless Chrome 157.0.8103.51 checks cover hostile text, exact 100-digit
  values, provenance, relationship meaning, native button identity, and removal
  of old controls. The narrow test serves only viewer files from a temporary
  local test server; it does not establish production HTTP policy or offline
  network acceptance. Set CHROMIUM to override the test browser executable.
- Verification: `python3 -m unittest tests.test_systura_viewer_render
  tests.test_systura_viewer_http` — 7 passed;
  `node --test viewer/tests/*.test.mjs` — 3 passed. No mocks or dependencies added.
- Next: wire renderers into the shell and explicit production asset allowlist,
  then add browser reads and navigation. The production shell remains unchanged;
  do not mark exploration or safety acceptance complete from renderer checks.
  No scope change, blocker, or Clojure changes. Unrelated edits were preserved.


## 2026-11-16 — Slice 3c: browser read boundary

- Added `reads.mjs` and its fixed asset route. Relative GETs disable caching and
  redirects; errors retain service codes and CLI envelopes, including diagnostics.
  Numeric strings pass through unchanged. No retries or dependencies added.
- Real Chromium uses the production service and CLI against a temporary repository.
  Graph/node reads, 100-digit revision, option-like and URL-delimiter IDs, and
  unknown-id diagnostics pass; model files, index, and HEAD remain unchanged.
  The test-only page reports completion over HTTP; DOM dumping did not wait for
  asynchronous reads. No mocks or Clojure changes.
- Verification: `python3 -m unittest tests.test_systura_viewer_browser_reads
  tests.test_systura_viewer_http` — 7 passed; `node --test viewer/tests/*.test.mjs`
  — 3 passed. Earlier test harness failures were corrected before completion.
- Next: connect reads and renderers to the shell with selection/navigation state.
  Disconnection and malformed HTTP response checks remain for failure coverage.
  Full header-matrix, accessibility, and offline acceptance remain pending.
  No blocker or scope change. Unrelated working-tree edits were preserved.


## 2026-11-16 — Slice 3d: connected exploration shell

- The shell now loads fixed modules and uses graph-only search/counts and node-only
  detail. Native endpoint controls and Back read IDs directly. Refresh reloads graph
  then the selected ID. Generation guards discard superseded responses; dedicated
  race/failure tests remain required before Slice 4 completion.
- Real Chromium through the production service/CLI verifies search, clear, counts,
  selection, hidden retired endpoint traversal, Back, separate provenance, exact
  100-digit revision, and selected-detail refresh. Repository/index/HEAD are unchanged.
- Verification: browser-app, browser-reads, HTTP, and renderer unittest modules —
  9 passed; Node presentation tests — 3 passed. Expanded traversal/Back browser
  test also passed separately. No mocks, dependencies, or Clojure changes.
- Next: graph-absent endpoints and removal, external edits, out-of-order responses,
  error diagnostics and stale-state coverage. Layout CSS and live regions exist,
  but keyboard, narrow-layout, and screen-reader acceptance are not established.
  No scope change or blocker. Unrelated working-tree edits were preserved.


## 2026-11-16 — Slice 3e/4a: external-change observations

- Added a real Chromium test with explicit fixture-edit barriers and public CLI
  reads. A committed endpoint/pin added after graph load appears only in node
  detail, with a new HEAD; graph provenance and counts remain unchanged. Traversal
  and Back both read the graph-absent endpoint directly.
- Removal before traversal returns `unknown-id` without old detail. Refresh reads
  that selected ID even when absent from its new graph; Back still restores R1.
  Repository/index/HEAD checks between deliberate fixture edits and after reads
  pass. No production change, mocks, dependency, or Clojure change was needed.
- Verification: browser-changes, browser-app, browser-reads, renderer, and HTTP
  unittest modules — 10 passed; `node --test viewer/tests/*.test.mjs` — 3 passed.
- Next: deterministic out-of-order responses and failure/stale recovery coverage.
  This test does not establish accessibility, full HTTP browser safety, or offline
  acceptance. No scope change or blocker. Unrelated working-tree edits preserved.


## 2026-11-16 — Slice 4b: unavailable-CLI refresh recovery

- Real Chromium now verifies failed refresh against the production service with a
  missing CLI path. The retained list keeps its provenance and stale/retry labels;
  old detail clears, and the selected ID survives for explicit retry. Restoring the
  adapter's CLI path alone does not recover the UI; successful Refresh does.
- Verification: browser-failures, browser-changes, browser-app, browser-reads, and
  HTTP unittest modules — 10 passed; `node --test viewer/tests/*.test.mjs` — 3 passed.
  No mocks, production changes, dependencies, or Clojure changes were needed.
- Next: service disconnection, other failure classes, and deterministic late-response
  checks remain. This test changes adapter configuration through test-only HTTP
  controls; production routes are unchanged. No scope change or blocker. Unrelated
  working-tree edits were preserved.


## 2026-11-16 — Slice 4c: incompatible-output refresh recovery

- The browser failure harness now covers unavailable CLI and malformed output with
  the same state assertions. A real temporary Python child emits invalid JSON;
  the production adapter and HTTP handler report `incompatible-output`. No mocks,
  production changes, dependencies, or Clojure changes were needed.
- Verification: browser-failures, browser-changes, browser-app, browser-reads, and
  HTTP unittest modules — 11 passed; Node presentation tests — 3 passed.
- Next: disconnection and delayed-response coverage remain. This check establishes
  malformed CLI output behavior, not malformed HTTP JSON or all compatibility
  failures. Scope is unchanged; no blocker. Unrelated edits were preserved.


## 2026-11-16 — Slice 4d: interrupted read connections

- The browser failure harness now closes real API sockets without an HTTP response.
  Chromium reports `disconnected`; retained list/provenance is stale, old detail
  clears, and selected identity remains available for explicit Refresh. Restoring
  connections alone does not refresh. The test-only control channel stays available;
  this is not evidence for a full service stop/restart.
- Verification: browser-failures, browser-changes, browser-app, browser-reads, and
  HTTP unittest modules — 12 passed; Node presentation tests — 3 passed. Repository,
  index, and HEAD preservation assertions pass. No mocks, production changes,
  dependencies, or Clojure changes.
- Next: deterministic late-response checks and remaining failure/acceptance cases.
  Scope is unchanged; no blocker. Unrelated working-tree edits were preserved.


## 2026-11-16 — Slice 4e: CLI coordination failures in Chromium

- Browser refresh tests now hold the real operation lock or create an unfinished
  journal. Only test controls release the lock/remove the journal; the viewer does
  not repair it. Both CLI error codes reach graph/detail status, retain stale list
  provenance and requested identity, and recover only with explicit Refresh.
- Verification: browser-failures — 5 passed; browser-changes, browser-app,
  browser-reads, and HTTP — 9 passed; `node --test viewer/tests/*.test.mjs` — 3 passed.
  Repository/index/HEAD checks pass, including unchanged journal bytes before
  fixture removal. No mocks, production changes, dependencies, or Clojure changes.
- Next: deterministic late-response checks and remaining failure/acceptance cases.
  No scope change or blocker. Unrelated working-tree changes were preserved.


## 2026-11-16 — Slice 4f: delayed selection responses

- Real Chromium now receives a delayed real node success or `unknown-id` response
  after newer detail has loaded. Neither response changes newer detail/status; Back
  still reads the earlier ID. Test-only HTTP barriers run after CLI completion, so
  they do not block the adapter's serialized reads. Resource completion and browser
  frame barriers replace sleeps. No production changes, mocks, or dependencies.
- Removing a definition alone leaves invalid fixture indexes; the error fixture now
  rewrites its model and indexes together. Preservation checks compare the resulting
  fixture state and unchanged HEAD after browser reads.
- Verification: ordering, failures, changes, app, reads, and HTTP unittest modules
  — 16 passed; Node presentation tests — 3 passed. No Clojure changes.
- Next: overlapping refresh and delayed Back responses still need coverage. Full
  accessibility, browser safety, offline, and handoff acceptance remain open. No
  scope change or blocker. Unrelated working-tree changes were preserved.


## 2026-11-16 — Slice 4g: delayed Back response

- Extended the real Chromium response barrier to arm only after initial navigation.
  A Back read now completes after a newer selection; newer detail/status remain
  unchanged, and subsequent Back still reads the earlier identity. Repository,
  index, and HEAD preservation checks pass. No production changes or mocks.
- Verification: browser-ordering — 3 passed; browser-failures, browser-changes,
  browser-app, browser-reads, and HTTP — 14 passed; Node presentation — 3 passed.
- Next: overlapping refresh responses still need deterministic coverage. Remaining
  accessibility, browser safety, offline, and handoff checks stay open. No scope,
  API, dependency, or Clojure changes; no blocker. Unrelated edits preserved.


## 2026-11-16 — Slice 4h: overlapping refresh success

- A real Chromium test now holds an older graph response after CLI completion,
  adds a fixture node, and completes a newer Refresh before releasing the old
  response. The newer list, graph provenance/status, and selected detail remain
  unchanged. Repository/index preservation checks exclude the deliberate edit;
  HEAD stays unchanged. No production changes, mocks, or dependencies.
- Verification: browser-ordering — 4 passed; browser-failures, browser-changes,
  browser-app, browser-reads, and HTTP — 14 passed; Node presentation — 3 passed.
- Next: delayed refresh errors still need coverage. Other acceptance and handoff
  checks remain open. No scope, API, or Clojure changes; no blocker. Unrelated
  working-tree changes were preserved.


## 2026-11-16 — Slice 4i: delayed refresh error

- Real Chromium now receives an older unavailable-CLI refresh error after a newer
  successful Refresh. The barrier captures the actual 503/error body before release;
  newer list, graph provenance/status, and selected detail remain unchanged. The
  fixture restores the bundled CLI before the newer read. No production changes,
  mocks, dependencies, or Clojure changes were needed.
- Verification: browser-ordering — 5 passed; browser-failures, browser-changes,
  browser-app, browser-reads, and HTTP — 14 passed; Node presentation — 3 passed.
  Repository/index/HEAD preservation checks pass apart from the deliberate fixture
  edit. Request-generation coverage is complete for the listed ordering cases.
- Next: finish remaining failure-state, hostile-text, accessibility, browser safety,
  offline, and handoff checks. No scope change or blocker. Unrelated edits preserved.


## 2026-11-16 — Slice 4j: browser timeout recovery

- Added real Chromium timeout coverage with a child blocked in `signal.pause()`.
  The existing production runner enforces a test-only 0.5-second deadline; the
  fixture restores 30 seconds before recovery. No mocks or production changes.
- Timeout retains stale list/provenance and requested identity, clears detail,
  and requires explicit Refresh after CLI restoration. Repository/index/HEAD
  preservation checks pass. Child cleanup remains covered by process tests.
- Verification: browser-failures, browser-ordering, browser-changes, browser-app,
  browser-reads, and HTTP unittest modules — 20 passed; Node presentation — 3 passed.
- Next: empty-model/loading, hostile-text, accessibility, browser safety, offline,
  and handoff checks remain open. No scope, dependency, API, or Clojure changes;
  no blocker. Unrelated working-tree edits were preserved.


## 2026-11-16 — Slice 4k: empty-model browser state

- Real Chromium now reads a committed empty temporary repository through the
  production service and CLI. Empty search stays distinct from no-match; clear
  returns focus to search. Refresh shows loading and restores empty-result
  provenance without invented detail or a retry error. Repository/index/HEAD
  preservation checks pass. No production changes, mocks, or dependencies.
- Verification: browser-empty and browser-app — 2 passed; browser-failures,
  browser-ordering, browser-changes, browser-reads, and HTTP — 19 passed;
  Node presentation tests — 3 passed.
- Next: initial loading still needs a deterministic barrier. Hostile-text,
  accessibility, browser safety, offline, and handoff checks remain open.
  No scope or API change; no Clojure changes or blocker. Unrelated edits preserved.


## 2026-11-16 — Slice 4l: initial-loading barrier

- The empty-model Chromium test now holds the first real graph response after CLI
  completion. Before release, loading has no list, detail, or provenance; Back is
  disabled and Refresh remains available. Release reaches the valid empty state.
  Test-only HTTP controls provide ordering without sleeps or mocks.
- Verification: browser-empty, browser-failures, browser-ordering, browser-changes,
  browser-app, browser-reads, and HTTP unittest modules — 21 passed;
  `node --test viewer/tests/*.test.mjs` — 3 passed. Repository/index/HEAD checks pass.
  An initial bytes-literal syntax error was corrected before verification.
- Next: hostile-text integration, accessibility, browser HTTP safety, offline, and
  handoff checks remain open. No production, API, dependency, scope, or Clojure
  changes; no blocker. Unrelated working-tree changes were preserved.


## 2026-11-16 — Slice 3f: integrated hostile text

- Added a real Chromium check with committed hostile titles and definitions, read
  through the production service and CLI. HTML and Markdown remain literal; no
  authored active elements or script effects appear. Application resource timing
  entries contain only the local origin. This is not full browser network capture.
- Verification: browser-hostile, renderer, browser-app, and HTTP unittest modules
  — 9 passed; Node presentation tests — 3 passed. Repository/index/HEAD preservation
  checks pass. No production changes, mocks, dependencies, or Clojure changes.
- Next: integrated hostile diagnostics remain unchecked; renderer-only diagnostic
  evidence does not establish that boundary. Accessibility, browser HTTP safety,
  offline inspection, and handoff remain open. No scope change or blocker.
  Unrelated working-tree edits were preserved.

## 2026-11-16 — Slice 3g: integrated hostile diagnostics

- Extended the real Chromium hostile-text test with an external malformed-pin edit.
  The public CLI includes authored SVG text in error diagnostics; graph failure and
  detail diagnostics remain literal, with no active SVG or script effect. Resource
  timing remains local; this is not full browser network capture.
- Relationship tokens cannot contain spaces: the initial HTML fixture produced a
  generic syntax error. A space-free SVG token exercises actual authored diagnostic
  content. Preservation checks run before the deliberate edit and after failed reads;
  HEAD remains unchanged. No mocks, production changes, or dependencies added.
- Verification: hostile, renderer, app, and HTTP unittest modules — 9 passed; Node
  presentation tests — 3 passed. Final hostile test after adding the pre-edit
  preservation check — 1 passed. No Clojure changes.
- Next: Slice 5 browser HTTP safety, accessibility, offline inspection, full regression,
  usage documentation, and decision handoff remain open. No scope change or blocker.
  Unrelated working-tree changes were preserved.


## 2026-11-16 — Slice 5a: full regression baseline

- Verification: `python3 -m unittest discover -s tests -p 'test_systura*.py'`
  — 315 tests passed in 326.263 seconds, with no skips reported.
  `node --test viewer/tests/*.test.mjs` — 3 passed, no skips or failures.
  The shell tool timed out at 200 seconds, but the test process remained active;
  waited for that same process to finish and checked its complete unittest summary.
- Environment: Python 3.14.6, Node v26.12.0, Google Chrome 157.0.8103.51,
  macOS 27.0.1 (26A434). Existing real-process/browser tests ran without mocks.
  No production code, dependencies, API, scope, or Clojure files changed.
- Replaced accumulated progress paragraphs in design.md and plan.md with current
  evidence and remaining checks. Detailed execution history stays here.
- Next: browser HTTP-policy acceptance, keyboard/screen-reader and narrow-layout
  checks, offline network inspection, usage documentation, decision reconciliation,
  and orientation handoff remain open. A passing regression suite does not establish
  these acceptance results. Unrelated working-tree edits were preserved. No blocker.


## 2026-11-16 — Slice 5b: usage documentation

- Added `viewer/README.md` with startup/stop, exploration, distinct errors and
  explicit retry, the two public operations, lossless numeric transport, local
  safety limits, and measured evidence. Open acceptance checks remain explicit;
  no full conformance or CLI-task acceptance is claimed.
- Verification: `python3 scripts/systura_viewer.py --help` matched the documented
  flags; `python3 -m unittest tests.test_systura_viewer_launcher
  tests.test_systura_viewer_http tests.test_systura_viewer_contract` — 17 passed.
  These real-process/HTTP tests cover documented launch, stop, route, and read
  contracts without mocks. No runtime dependencies or Clojure files changed.
- Next: browser HTTP-policy, keyboard/screen-reader, narrow-layout and offline
  checks, then decision reconciliation and orientation handoff. Documentation
  links to the task evidence so later acceptance can update its limits. Existing
  unrelated state/workflow edits were preserved. No blocker or design change.


## 2026-11-16 — Slice 5c: browser origin boundary

- Real Chromium now exercises same-origin, same-host different-port, and
  localhost-to-numeric-loopback GETs in CORS and no-CORS modes. Captured headers
  show absent Origin for normal reads and no-CORS reads, foreign Origin for CORS,
  and distinct same-origin/same-site/cross-site fetch metadata. Rejected responses
  contain only errors; the browser sees blocked CORS or opaque no-CORS results.
- A real sentinel child leaves no marker for rejected requests. Temporary model
  files, Git index, and HEAD remain unchanged. No mocks, production changes,
  dependencies, API changes, or Clojure changes.
- Verification: `python3 -m unittest tests.test_systura_viewer_browser_policy
  tests.test_systura_viewer_http tests.test_systura_viewer_http_policy` — 13 passed.
- Next: browser navigation/preflight checks remain; JavaScript cannot generate
  duplicate or forged forbidden headers, so those remain direct-HTTP evidence.
  The cross-site source is local localhost, not an external network site.
  Accessibility, offline inspection, and decision handoff remain open. No blocker
  or scope change. Unrelated working-tree changes were preserved.


## 2026-11-16 — Slice 5d: browser preflight rejection

- Extended the real Chromium origin test with a custom-header GET that requires
  preflight from both foreign origins. Captured OPTIONS requests carry the expected
  Origin, fetch metadata, requested method, and requested header. The service returns
  error-only 403 responses; Chromium rejects the fetch and sends no subsequent GET.
  The real sentinel child leaves no marker; model files, Git index, and HEAD stay
  unchanged. No mocks, production changes, dependencies, or Clojure changes.
- Verification: `python3 -m unittest tests.test_systura_viewer_browser_policy
  tests.test_systura_viewer_http tests.test_systura_viewer_http_policy` — 13 passed.
- Next: browser navigation remains unchecked. Accessibility, narrow layout, offline
  inspection, preservation acceptance, and decision handoff also remain open.
  No scope change or blocker. Unrelated working-tree changes were preserved.


## 2026-11-16 — Slice 5e: direct browser API navigation

- Real Chromium direct navigation to both graph and node APIs supplies fetch
  metadata `none`/`navigate`/`document` with no Origin. Both return error-only
  403 responses visible in the browser document. A real sentinel child leaves
  no marker; fixture files, Git index, and HEAD remain unchanged.
- Verification: `python3 -m unittest tests.test_systura_viewer_browser_policy
  tests.test_systura_viewer_http tests.test_systura_viewer_http_policy` — 14 passed
  in 8.626 seconds, no skips. No mocks, runtime changes, dependencies, or Clojure
  changes. The existing local Chromium executable was used.
- Next: accessibility, narrow-layout, offline network inspection, broader
  preservation acceptance, and decision/orientation handoff remain open. Header
  variants that browsers cannot generate retain direct-HTTP evidence only.
  No scope change or blocker. Unrelated state/workflow edits were preserved.

## 2026-11-16 — Slice 5f: narrow-layout regression

- A real Chromium test at 320 CSS pixels exposed horizontal overflow from long
  selected IDs. Headings and status paragraphs now wrap unbroken tokens. The test
  covers long titles/definitions, exact 100-digit revisions, expanded provenance,
  traversal, Back, page bounds, and control bounds through the production service
  and CLI. Model files, Git index entries, and HEAD remain unchanged.
- Verification: `python3 -m unittest tests.test_systura_viewer_browser_layout
  tests.test_systura_viewer_browser_app tests.test_systura_viewer_render
  tests.test_systura_viewer_http` — 9 passed; `node --test viewer/tests/*.test.mjs`
  — 3 passed. Chrome 157.0.8103.51, Python 3.14.6, macOS 27.0.1 (26A434).
- No mocks, dependencies, API changes, or Clojure changes. This is layout evidence,
  not keyboard or screen-reader acceptance. Those checks, offline network inspection,
  and decision/orientation handoff remain open. No scope change or blocker.

## 2026-11-16 — Slice 5g: search status live region

- Search counts and no-match text previously had no live-region semantics. The
  renderer now keeps one status paragraph mounted while replacing list controls;
  search updates change its text without detaching it. No API or dependencies changed.
- Real Chromium DOM checks verify status text, stable region identity, and no region
  removal during search. These checks do not prove spoken announcements or keyboard
  navigation; both acceptance checks remain open.
- Verification: renderer, browser-app, browser-empty, and browser-layout unittest
  modules — 4 passed; `node --test viewer/tests/*.test.mjs` — 3 passed. No mocks or
  Clojure changes. Offline inspection and decision/orientation handoff also remain.
  No scope change or blocker. Unrelated working-tree edits were preserved.


## 2026-11-16 — Slice 5h: keyboard exploration

- Added a real Chromium keyboard check using its DevTools pipe and Node built-ins;
  no new dependencies, mocks, DOM clicks, or production changes. Tab/Enter and text
  input cover search, selection, traversal, Back, refresh, and clear-search. Checks
  verify keyboard-visible focus and focus return to search. Fixture files, Git index
  entries, and HEAD remain unchanged.
- Verification: `python3 -m unittest tests.test_systura_viewer_browser_keyboard
  tests.test_systura_viewer_browser_layout tests.test_systura_viewer_browser_app`
  — 3 passed; `node --test viewer/tests/*.test.mjs` — 3 passed. Chrome
  157.0.8103.51, Python 3.14.6, macOS 27.0.1 (26A434).
- Next: this is automated keyboard evidence, not spoken screen-reader evidence.
  Loading/error accessibility, offline network inspection, and decision/orientation
  handoff remain open. No design change, Clojure change, or blocker. Existing
  unrelated working-tree edits were preserved.

## 2026-11-16 — Slice 5i: Chromium accessibility tree

- The real keyboard session now inspects Chromium's accessibility tree. Named list/
  detail regions, search and navigation controls, and three polite, atomic status
  regions expose current graph, detail, and count text. This is browser accessibility
  evidence, not proof of spoken announcements. No mocks or production changes.
- Verification: browser-keyboard, browser-layout, and browser-app unittest modules
  — 3 passed; `node --test viewer/tests/*.test.mjs` — 3 passed. No dependencies,
  API, scope, or Clojure changes. The requested Clojure standards were read; no
  Clojure work was required.
- Next: loading/error accessibility and actual screen-reader announcements remain
  unchecked, along with offline network inspection and decision/orientation handoff.
  No blocker. Unrelated state/workflow edits were preserved.


## 2026-11-16 — Slice 5j: accessible disconnection and recovery

- Extended the real Chromium keyboard session with DevTools network disconnection.
  Error statuses expose stale-list, selected-ID, and retry text in polite, atomic
  accessibility nodes. Old detail is absent. Reconnection retains the error until
  keyboard Refresh restores R1. No mocks, dependencies, or production changes.
- Verification: `python3 -m unittest tests.test_systura_viewer_browser_keyboard
  tests.test_systura_viewer_browser_layout tests.test_systura_viewer_browser_app`
  — 3 passed; `node --test viewer/tests/*.test.mjs` — 3 passed.
- Next: this is accessibility-tree evidence, not spoken screen-reader evidence.
  Loading accessibility, spoken announcements, repository offline inspection, and
  decision/orientation handoff remain. No design change or blocker. Clojure standards
  were read; no Clojure changes were needed. Unrelated working-tree edits remain.


## 2026-11-16 — Slice 5k: accessible refresh loading

- The real Chromium keyboard session now pauses a graph request with DevTools,
  checks loading/stale-list and invalidated-detail text in polite, atomic
  accessibility statuses, then releases the same request. Old detail is absent
  during loading; the real CLI read restores R1. No mocks or production changes.
- Verification: browser-keyboard, browser-layout, and browser-app unittest modules
  — 3 passed; `node --test viewer/tests/*.test.mjs` — 3 passed. Repository/index/HEAD
  preservation assertions pass. No dependencies or Clojure changes.
- Next: accessibility-tree checks do not establish spoken announcements. Actual
  screen-reader acceptance, repository offline inspection, and decision/orientation
  handoff remain open. No scope change or blocker. Unrelated edits preserved.


## 2026-11-16 — Slice 5l: repository network and preservation check

- Added opt-in `viewer/tests/repository_offline.py` and its Chromium script. Run
  from the repository root with `PYTHONDONTWRITEBYTECODE=1 PYTHONPATH=. python3
  viewer/tests/repository_offline.py`. It uses the real service and public CLI,
  selects VIEW-R1, traverses to VIEW-R10, goes Back, and refreshes.
- DevTools blocks non-service page requests and captures page network activity.
  All 13 observed requests were local: six assets, favicon, two graph reads, and
  four node reads. No mocks, production changes, dependencies, or Clojure changes.
  This is page-level evidence, not OS network isolation or background-traffic capture.
- Working-tree file bytes (including model/index files), Git index bytes/entries,
  and HEAD remained unchanged. The existing Git-metadata lock is outside the file
  snapshot. The check passed twice; browser-app and browser-keyboard tests also
  passed (2 tests). Existing unrelated state/workflow changes were preserved.
- Next: full offline acceptance, spoken screen-reader evidence, decision handoff,
  and orientation remain open. No scope change or concrete blocker was found.


## 2026-11-16 — Slice 5m: linked-worktree preservation

- The repository acceptance script now resolves the index through public Git
  `rev-parse --git-path`, rather than assuming `.git` is a directory. This supports
  linked worktrees without changing the viewer or its read contract.
- Verification: ran the opt-in repository check in the main checkout and in a
  disposable detached linked worktree. Both passed: 13 local page requests,
  unchanged working-tree bytes, Git index bytes/entries, and HEAD. Removed the
  disposable worktree after verification. No mocks or dependencies were added.
- Marked repository preservation complete and corrected Munera orientation from
  design-only to implementation in progress. Screen-reader speech, full offline
  acceptance, and decision/model handoff remain open. Page capture still does not
  establish OS isolation. No Clojure changes; the requested standards were read.
  Existing state/workflow edits remain untouched.

## 2026-11-16 — Slice 5n: implementation checklist reconciliation

- Rechecked the UI, refresh/failure states, and HTTP acceptance against the design
  and passing real-process/Chromium tests. Marked four implemented checklist items
  complete. Requested identity remains available for retry after read failure;
  current detail requires a successful read. This corrects checklist wording to
  match the existing design, not a behavior or API change.
- Verification: `python3 -m unittest` with modules `tests.test_systura_viewer_`
  followed by `browser_app`, `browser_changes`, `browser_empty`, `browser_failures`,
  `browser_ordering`, `browser_keyboard`, `browser_layout`, `browser_policy`,
  `http`, and `http_policy` — 30 passed in 36.035 seconds, no skips.
  `node --test viewer/tests/*.test.mjs` — 3 passed. No mocks or Clojure changes.
- Browser-generated policy cases are complete; forbidden headers and port-80 rules
  retain direct-client/parsed-header evidence. Spoken screen-reader and full offline
  acceptance remain open. Next: project-decision reconciliation and model-index
  validation can proceed independently of those checks. Unrelated state/workflow
  edits were preserved. No runtime dependency, scope change, or blocker.

## 2026-11-16 — Slice 5o: stack decision handoff

- Recorded project decision 1 as VIEW-D4 revision 1 after active index and retained
  path-history discovery. VIEW-D1 leaves the stack open, so this is a new choice,
  not replacement of its delivery decision. Existing definitions/revisions remain
  unchanged. Addresses links to VIEW-R14/R20 are explicitly unassessed and unpinned.
- Reindex preview contained only the new decision row and three relationship rows.
  Applied that preview through the public maintenance CLI. Working validation and
  relationship-index check passed with incomplete-pin diagnostics retained.
  Launcher/HTTP verification: 10 tests passed, no mocks or Clojure changes.
- Next: reconcile decisions 2–8, then finish model/orientation handoff. Do not treat
  this partial handoff as complete index acceptance for later decisions. Spoken
  screen-reader and full offline acceptance remain open. No runtime or dependency
  change; unrelated state/workflow edits were preserved.

## 2026-11-16 — Slice 5p: transport decision handoff

- Recorded project decision 2 as VIEW-D5 revision 1 after active/archived index
  and retained-history discovery. This selects transport separately from VIEW-D1's
  delivery and VIEW-D3's write protection; neither existing choice was replaced.
  Addresses links remain unassessed and unpinned. No runtime or schema changed.
- Reindex preview contained only the new decision row and four relationship rows.
  Applied it through the public maintenance CLI; working validation and relationship
  index check passed with incomplete-pin diagnostics retained. This is authoring
  evidence, not viewer read-only preservation evidence.
- Verification: `python3 -m unittest tests.test_systura_viewer_http
  tests.test_systura_viewer_browser_reads` — 7 passed. Existing real HTTP/Chromium
  tests cover this unchanged transport; no new tests or mocks were needed.
- Next: decisions 3–8, final index/orientation handoff, spoken screen-reader checks,
  and full offline acceptance remain. No blocker or Clojure changes. Requested
  skills were read; unrelated state/workflow edits were preserved.


## 2026-11-16 — Slice 5q: service lifecycle decision handoff

- Recorded project decision 3 as VIEW-D6 revision 1 after active/archived index
  and retained-history discovery. It selects lifecycle and fixed worktree binding,
  without replacing VIEW-D1 delivery or VIEW-D3 write protection. Addresses links
  remain unassessed and unpinned; existing definitions and revisions are unchanged.
- Reindex preview contained only one decision row and four relationship rows.
  Applied through the public maintenance CLI; working validation and relationship
  index check passed with incomplete-pin diagnostics retained. This is model
  authoring evidence, not viewer read-only preservation evidence.
- Verification: `python3 -m unittest tests.test_systura_viewer_launcher
  tests.test_systura_viewer_process` — 16 passed. Existing real-process tests cover
  the unchanged lifecycle; no new tests, mocks, dependencies, or Clojure changes.
- Next: decisions 4–8, final index/orientation handoff, spoken screen-reader checks,
  and full offline acceptance remain. No blocker. Requested skills were read;
  unrelated state/workflow edits were preserved.


## 2026-11-16 — Slice 5r: CLI integration decision handoff

- Recorded project decision 4 as VIEW-D7 revision 1 after active/archived index
  and retained-history discovery. It selects invocation and compatibility rather
  than replacing delivery or CLI-provider obligations. Addresses links remain
  unassessed and unpinned; existing definitions/revisions are unchanged.
- Reindex preview contained one decision row and four relationship rows. Applied
  through the public maintenance CLI; working validation and relationship-index
  check passed with incomplete-pin diagnostics retained. This is model authoring
  evidence, not viewer read-only preservation evidence.
- Verification: `python3 -m unittest tests.test_systura_viewer_process
  tests.test_systura_viewer_contract` — 19 passed. Existing real-process tests cover
  the unchanged adapter; no new tests, mocks, dependencies, or Clojure changes.
- Next: decisions 5–8, final index/orientation handoff, spoken screen-reader checks,
  and full offline acceptance remain. No blocker. Requested skills were read;
  unrelated state/workflow edits were preserved.


## 2026-11-16 — Slice 5s: presentation decision handoff

- Recorded project decision 5 as VIEW-D8 revision 1 after active/archived index
  and retained-history discovery. VIEW-R9 permits direct inputs; the choice does
  not remove future context/fallback obligations. Addresses links remain unassessed
  and unpinned. Existing definitions/revisions and runtime behavior are unchanged.
- Reindex preview contained one decision row and three relationship rows. Applied
  through the public maintenance CLI; working validation and relationship-index
  check passed with incomplete-pin diagnostics retained. This is model authoring
  evidence, not viewer read-only preservation evidence.
- Verification: `node --test viewer/tests/*.test.mjs` — 3 passed;
  `python3 -m unittest tests.test_systura_viewer_render
  tests.test_systura_viewer_browser_layout` — 2 passed. Existing state-based and
  real Chromium tests cover the unchanged presentation; no new tests or mocks needed.
- Next: decisions 6–8, final index/orientation handoff, spoken screen-reader checks,
  and full offline acceptance remain. No blocker, dependencies, or Clojure changes.
  Requested skills were read; unrelated state/workflow edits were preserved.


## 2026-11-16 — Slice 5t: literal definition rendering handoff

- Recorded project decision 6 as VIEW-D9 revision 1 after active/archived index
  and retained-history discovery. Literal text and structured relationship navigation
  are the selected rendering boundary, not substitutes for service safety or offline
  verification. Addresses links remain unassessed and unpinned.
- Reindex preview contained one decision row and three relationship rows. Applied
  through the public maintenance CLI; working validation and relationship-index
  check passed with incomplete-pin diagnostics retained. This is model authoring
  evidence, not viewer read-only preservation evidence.
- Verification: `python3 -m unittest tests.test_systura_viewer_render
  tests.test_systura_viewer_browser_hostile` — 2 passed. Existing real Chromium
  tests cover unchanged rendering; no new tests, mocks, dependencies, or Clojure
  changes were needed. Requested skills were read.
- Next: decisions 7–8, final index/orientation handoff, spoken screen-reader checks,
  and full offline acceptance remain. No scope change or blocker. Unrelated
  state/workflow edits were preserved.


## 2026-11-16 — Slice 5u: HTTP boundary decision handoff

- Recorded project decision 7 as VIEW-D10 revision 1 after active/archived index
  and retained-history discovery. The browser request boundary supplements VIEW-D3;
  write-token and later read-token choices remain unresolved. The Addresses link
  remains unassessed and unpinned. No runtime or existing definition changed.
- Reindex preview contained one decision row and two relationship rows. Applied
  through the public maintenance CLI; working validation and relationship-index
  check passed with incomplete-pin diagnostics retained. This is model authoring
  evidence, not viewer read-only preservation evidence.
- Verification: `python3 -m unittest tests.test_systura_viewer_browser_policy
  tests.test_systura_viewer_http tests.test_systura_viewer_http_policy` — 14 passed.
  Existing real HTTP/Chromium tests cover unchanged behavior; no new tests, mocks,
  dependencies, or Clojure changes were needed. Requested skills were read.
- Next: decision 8, final index/orientation handoff, spoken screen-reader checks,
  and full offline acceptance remain. No scope change or blocker. Unrelated
  state/workflow edits were preserved.


## 2026-11-16 — Slice 5v: browser baseline decision handoff

- Recorded project decision 8 as VIEW-D11 revision 1 after active/archived index
  and retained-history discovery. It selects browser support separately from
  VIEW-D1 delivery; accessibility obligations remain. Addresses links are unassessed
  and unpinned. All eight task choices now have recorded decision IDs/paths.
- Reindex preview contained one decision row and two relationship rows. Applied
  through the public maintenance CLI; working validation and relationship-index
  check passed with incomplete-pin diagnostics retained. This is model authoring
  evidence, not viewer read-only preservation evidence.
- Verification: `python3 -m unittest tests.test_systura_viewer_browser_keyboard
  tests.test_systura_viewer_browser_layout tests.test_systura_viewer_browser_policy`
  — 4 passed. Existing real Chromium tests cover the unchanged baseline; no new
  tests, mocks, runtime dependencies, or Clojure changes were needed.
- Next: current model/project orientation still needs reconciliation with the
  recorded choices. Spoken screen-reader checks and full offline acceptance remain
  open. No scope change or blocker. Requested skills were read; unrelated
  state/workflow edits were preserved.

## 2026-11-16 — Slice 5w: current orientation handoff

- Updated product navigation, integration notes, usage evidence, and project/task
  orientation for the implemented read-only prototype and VIEW-D4–D11. Removed
  stale claims that transport, lifecycle, and browser choices remain open. No
  authoritative definitions, revisions, runtime APIs, or dependencies changed.
- Verification: launcher and browser-app unittest modules — 5 passed, without
  mocks. Public working validation passed; updated documentation links resolve.
  Clojure standards were read; no Clojure changes were needed.
- Next: spoken screen-reader checks and full offline acceptance remain open.
  Accessibility-tree/page-network evidence is not speech or OS-isolation evidence.
  Preserved the pre-existing state paragraph and untracked workflow; neither is
  included in this commit. No scope change or concrete blocker identified.

## 2026-11-16 — Slice 5x: acceptance access and handoff

- Only spoken screen-reader and full offline acceptance remain. Added acceptance.md
  with operator procedures and evidence limits; no runtime or scope changes.
- Read-only System Events probe (`osascript`) returned Apple-event authorization
  error -1743. Did not change permissions, enable VoiceOver, or disconnect networking.
  Human-run acceptance is the safe path; tree inspection cannot establish speech.
- Verification: `python3 -m unittest tests.test_systura_viewer_browser_keyboard
  tests.test_systura_viewer_browser_layout tests.test_systura_viewer_browser_app`
  — 3 passed in 5.957 seconds. No mocks, dependencies, or Clojure changes; requested
  standards were read. Existing unrelated state/workflow edits remain untouched.
- Next: obtain actual spoken-output results and full-offline evidence using
  acceptance.md. Keep both acceptance items unchecked until those results exist.

<!-- IMPLEMENTATION_BLOCKER: START -->
- blocker: Spoken screen-reader acceptance needs desktop access unavailable to this session (System Events authorization error -1743); full offline acceptance also lacks an approved isolated session.
- required-human-action: Run the remaining checks in acceptance.md and supply results, or provide approved desktop access and an isolated offline test environment.
<!-- IMPLEMENTATION_BLOCKER: END -->

## 2026-11-16 — User narrows accessibility acceptance

The user explicitly removed spoken screen-reader checks from task 014 acceptance.
Updated design, plan, task decisions, checklist, remaining acceptance instructions,
and orientation to remove speech verification and desktop authorization as blockers.
The bounded accessibility checklist is complete from existing keyboard, focus,
layout, and accessibility-tree evidence; no speech test is claimed as passed.
Historical blocker entries above are superseded on this point. Full offline
acceptance remains open and unchanged. No product requirement was revised and no
full VIEW-R11 satisfaction is claimed. No runtime code changed or tests rerun.

## 2026-11-16 — Basic accessibility becomes the product requirement

At the user's request, VIEW-R11 advances to revision 2 with basic keyboard, label,
status-text, non-spatial navigation, and narrow-layout obligations only. No screen-reader
or speech verification is required. The earlier task-only exclusion is now aligned
with the product requirement. Under Systura's material-decision replacement rule,
VIEW-D11 is retired at revision 2 and replaced by VIEW-D12 at revision 1. Its Chromium
baseline remains; its screen-reader acceptance obligation does not. Addresses links
remain unassessed and no satisfaction or new runtime test evidence is claimed.

## 2026-11-16 — Offline isolation feasibility

- Reconciled current design/plan references with VIEW-D12 replacing retired VIEW-D11.
  No requirement, runtime code, dependency, or acceptance scope changed.
- Found a working macOS `sandbox-exec` and a running local Podman machine. A
  process-scoped sandbox avoids host network changes. An initial deny-network
  policy rejected service binding; explicit loopback bind/inbound/outbound and
  Unix-socket permissions let the harness proceed, but its browser check timed out.
  Neither trial supplies offline acceptance evidence. No host network settings changed.
- Next: diagnose isolated Chromium startup and prove external denial with a negative
  control, or evaluate a disposable Podman network-none environment. Existing local
  images include Playwright v1.37.0, but compatibility with the current-browser
  baseline is unverified. These are autonomous follow-ups, not a new human blocker.
- Verification: `python3 -m unittest tests.test_systura_viewer_browser_app
  tests.test_systura_viewer_browser_keyboard` — 2 passed in 4.381 seconds after the
  sandbox trials. No mocks or Clojure changes; both requested skills were read.
  Full offline checklist items remain open. Earlier access blocker text is historical;
  this pass does not establish that isolated execution requires human intervention.

## 2026-11-16 — Offline isolation execution

- Diagnosed the prior timeout: Chromium child sandbox initialization fails under
  the outer macOS sandbox. A temporary `--no-sandbox` browser wrapper permits the
  check while the inherited outer network policy stays active. No host networking
  or normal viewer launch behavior changed.
- Added the tested macOS policy and a CHROMIUM override to the opt-in harness.
  Real IPv4/IPv6 documentation-address connections return EPERM. The isolated and
  normal repository checks both pass with 13 local page requests and unchanged
  working-tree bytes, Git index bytes/entries, and HEAD. No mocks or dependencies.
- Next: final offline evidence review must address background-traffic capture limits;
  page capture remains page-only. Do not infer full network inspection from denial
  probes. No human blocker or Clojure changes; both requested skills were read.

## 2026-11-16 — Browser-wide offline capture

- Added optional CHROME_NET_LOG to the repository browser harness. Graceful
  Browser.close plus process-exit wait flushes complete JSON; default runs need
  no log. No runtime API, dependencies, scope, or Clojure changes; skills read.
- Isolated run passed with 13 local page requests and unchanged files/index/HEAD.
  NetLog revealed external browser-service attempts despite disabled background
  networking. Do not infer successful external connections or local-only browser
  traffic. Next: correlate request sources with completion/error events.
- Verification: isolated and normal repository checks passed; browser-app and
  browser-keyboard tests: 2 passed; Node presentation tests: 3 passed. Real browser,
  service, and CLI only, without mocks. Raw NetLog stays outside Git because it
  contains request metadata; reproducible capture instructions are in acceptance.md.
  Isolation is established; full offline acceptance remains open. No human blocker.

## 2026-11-16 — Offline request outcome correlation

- Added a small NetLog summary with state-based tests, no mocks. It correlates job
  events by source and omits URL paths/queries/headers. Job-start completion is not
  treated as response success; unfinished jobs remain explicit.
- Fresh isolated repository check passed: 13 local page requests, unchanged files,
  index, and HEAD. NetLog contains 10 external attempts, all ERR_ACCESS_DENIED;
  acceptance.md records categories and limits. Literal local-only acceptance stays
  open. Next: test browser background-service suppression, then repeat capture.
- Verification: netlog, browser-app, and browser-keyboard unittest modules — 3
  passed. No runtime changes, dependencies, Clojure changes, or scope change.
  Both requested skills were read. Raw capture remains outside Git. No blocker.

## 2026-11-16 — Background-service suppression trial

- Preserved an acceptance-only macOS Chromium wrapper with the tested suppression
  flags. The outer sandbox remains required; normal viewer startup is unchanged.
- Isolated exploration and preservation pass: 13 local page requests, unchanged
  files/index/HEAD. Browser-wide external attempts fell from 10 to 5, all denied:
  time, accounts (2), async, and keys. Updates/autofill are absent in this capture.
- Verification: netlog, browser-app, and browser-keyboard tests — 3 passed;
  Node presentation tests — 3 passed. Real processes and state assertions only;
  no mocks, dependencies, or Clojure changes. Requested skills were read.
- Next: inspect remaining service triggers and test targeted suppression. Local-only
  acceptance remains open; no human blocker or scope change is established.

## 2026-11-16 — Targeted browser-service suppression

- Extended the acceptance-only wrapper with test mode and time, hash-prefix lookup,
  and search preconnect/prewarm feature candidates. Combined capture reduces five
  external attempts to three; individual flag effects are not established.
- Isolated repository exploration passes with 13 local page requests and unchanged
  files/index/HEAD. Remaining account-list (2) and async (1) attempts all end in
  ERR_ACCESS_DENIED. Next: investigate those triggers; local-only acceptance stays
  open. No host network or production behavior changed.
- Verification: netlog, browser-app, and browser-keyboard unittest modules — 3
  passed; Node presentation tests — 3 passed. Real browser/processes and state
  assertions, no mocks. No dependencies or Clojure changes; requested skills read.
  No scope change or human blocker. Raw capture remains outside Git.

## 2026-11-16 — Account-list suppression trial

- Added the installed binary's SkipListAccountsWithoutGaiaCookies feature and
  zero-suggest/search-prefetch suppression candidates to the acceptance-only wrapper.
  Combined isolated capture has no account-list requests but two denied async
  attempts; individual flag effects and stable suppression are not established.
- Real repository exploration passes with 13 local page requests and unchanged
  files/index/HEAD. Next: investigate the remaining `/async/folae` trigger. Literal
  local-only acceptance stays open; no scope change or human blocker.
- Verification: netlog, browser-app, and browser-keyboard unittest modules — 3
  passed; Node presentation tests — 3 passed. No mocks, runtime dependencies, or
  Clojure changes. Both requested skills were read. Raw NetLog remains outside Git.


## 2026-11-16 — AIM eligibility trigger investigation

- Installed framework strings associate the remaining async endpoint with AIM
  eligibility. Disabling the exposed k-prefixed feature name, then both prefixed
  and unprefixed names, did not suppress it. Removed ineffective trial flags.
- Both isolated real-browser runs passed exploration and preservation: 13 local
  page requests, two external attempts denied with -10. Next: inspect the actual
  feature gate or evaluate current unbranded Chromium; acceptance stays open.
- Verification: netlog, browser-app, and browser-keyboard unittest modules — 3
  passed; Node presentation tests — 3 passed. No mocks, production changes,
  dependencies, or Clojure changes. Requested skills were read. No human blocker.


## 2026-11-16 — AIM startup-gate investigation

- Upstream source separates eligibility use from startup/identity-change requests.
  Disabling the three corresponding installed feature-name candidates still leaves
  two denied external attempts. Removed ineffective trial flags; next evaluate a
  current unbranded Chromium build. No scope change or human blocker established.
- Isolated repository check passed: 13 local page requests, unchanged files/index/
  HEAD. Netlog, browser-app, and browser-keyboard tests: 3 passed; Node presentation
  tests: 3 passed. No mocks, runtime changes, dependencies, or Clojure changes.
  Requested skills were read. Local-only acceptance remains open.


## 2026-11-16 — Unbranded Chromium evaluation

- Official Mac_Arm snapshot 1745788 reports Chromium 160.0.8167.0. Isolated
  suppression-wrapper and minimal-wrapper trials both timed out. NetLog still
  contains external attempts; unbranded delivery alone does not meet acceptance.
  Failed trials do not establish preservation. Downloads/logs stay outside Git.
- Next: add command-stage/error reporting to diagnose the stalled read before
  further flag trials. No host networking, runtime, dependency, or scope change;
  this runtime failure is not a human blocker. Offline items remain open.
- Verification: netlog, browser-app, and browser-keyboard tests — 3 passed;
  Node presentation tests — 3 passed. Real browser/processes and state assertions,
  no mocks. Requested skills read; no Clojure changes.


## 2026-11-16 — Unbranded browser diagnostic reporting

- Added acceptance-only stage, pending-command, navigation-error, page-failure,
  and browser-stderr output. The repeated isolated minimal-wrapper run passes
  exploration and preservation with 13 local page requests. The prior timeout
  did not recur; no cause or fix is claimed.
- NetLog has 11 denied external attempts. Next: repeat suppression-wrapper capture
  and investigate reproducibility. Local-only acceptance remains open; no blocker.
- Verification: netlog, browser-app, and browser-keyboard unittest modules — 3
  passed; Node presentation tests — 3 passed. Real processes and state assertions,
  no mocks. No runtime, dependencies, or Clojure changes; requested skills read.


## 2026-11-16 — Repeated unbranded suppression capture

- Two isolated suppression-wrapper runs pass exploration and preservation, each
  with 13 local page requests and two external attempts denied with -10. No timeout
  recurred; its cause remains unknown. Local-only acceptance stays open.
- Next: inspect snapshot-specific AIM configuration. No host network, runtime,
  dependency, or scope changes. Raw captures remain outside Git; no human blocker.
- Verification: netlog, browser-app, and browser-keyboard unittest modules — 3
  passed; Node presentation tests — 3 passed. Real processes and state assertions,
  no mocks. Requested skills read; no Clojure changes or new tests needed.


## 2026-11-16 — Snapshot AIM suppression result

- Combined prefixed/unprefixed AIM feature flags suppress the remaining external
  request jobs in one isolated snapshot run. Retained the combination only in the
  acceptance wrapper; individual flag effects remain unknown. No redirects or
  production changes. Next: repeat capture and finish the evidence-limit review.
- Exploration and preservation pass: 13 local page requests, 13 local NetLog jobs,
  no external jobs, unchanged files/index/HEAD. Raw logs remain outside Git.
- Verification: netlog, browser-app, and browser-keyboard tests — 3 passed; Node
  presentation tests — 3 passed. Real processes and state assertions, no mocks.
  Requested skills read; no Clojure changes, dependencies, or human blocker.
  Offline acceptance stays open pending repeat verification.


## 2026-11-16 — Connection-event evidence gap

- Repeated isolated snapshot exploration passes with 13 local page requests and
  local URL jobs; files/index/HEAD remain unchanged. Broader NetLog inspection finds
  external DNS/QUIC activity and denied UDP connects (-10). Zero external URL jobs
  is not zero external network attempts. Acceptance remains open.
- Next: extend inspection beyond request jobs and test speculative QUIC/DNS
  suppression. System resolver results do not prove fresh external DNS traffic;
  NetLog is not an all-process capture. Raw evidence stays outside Git.
- Verification: netlog, browser-app, and browser-keyboard tests — 3 passed; Node
  presentation tests — 3 passed. No mocks, runtime changes, dependencies, or Clojure
  changes. Requested skills read. No scope change or human blocker.


## 2026-11-16 — Connection and resolver reporting

- Extended the acceptance-only NetLog CLI output to an object with `request_jobs`
  and `network_events`. Source identities, phases, selected endpoints, and errors
  support inspection beyond URL jobs; no wire-traffic or resolver-success inference.
- Applied it to the retained isolated capture. Next: test speculative QUIC/DNS
  suppression and repeat capture. Offline acceptance stays open; no new isolation
  result, scope change, runtime dependency, or human blocker.
- Verification: netlog, browser-app, and browser-keyboard unittest modules — 4
  passed; Node presentation tests — 3 passed. State-based tests use event data,
  not mocks. Requested skills read; no Clojure changes.


## 2026-11-16 — Speculative transport suppression trial

- Temporary snapshot flags `--disable-quic --dns-prefetch-disable` do not remove
  external attempts: NetLog shows denied TCP connections and IPv6 UDP probes.
  Did not retain ineffective flags. Next: trace preconnect and resolver probe gates.
- Isolated exploration/preservation passes with 13 local page requests and unchanged
  files/index/HEAD. Full offline acceptance remains open; no scope or host changes.
- Verification: netlog, browser-app, and browser-keyboard unittest modules — 4 passed;
  Node presentation tests — 3 passed. Real processes and state assertions, no mocks.
  Requested skills read; no Clojure changes, dependencies, or human blocker.


## 2026-11-16 — Preconnect source reporting

- The prior capture confirms a Google preconnect controller. The summary now
  retains HTTP stream events, dependency identities, and resolver cache/results
  without raw URLs. Cached reachability results are not new-probe evidence.
- Next: identify the browser-level preconnect caller and usable resolver gate;
  upstream resolver branches alone do not establish snapshot configuration.
  No new isolation run, production change, scope change, or human blocker.
- Verification: netlog, browser-app, and browser-keyboard unittest modules — 5
  passed; Node presentation tests — 3 passed. Applied the report to retained
  speculation-trial.json; output stays outside Git. State-based tests and real
  browser tests use no mocks. Requested skills read; no Clojure changes.


## 2026-11-16 — Preconnect switch verification

- Isolated snapshot trial with `--disable-preconnect` passes repository exploration
  and preservation (13 local page requests), but external QUIC preconnects and
  IPv6 UDP probes remain denied with -10. Ineffective flag was not retained.
- Next: trace the browser caller and the installed IPv6 reachability preference;
  its string alone establishes neither semantics nor a usable configuration.
  Raw capture stays outside Git; full offline acceptance remains open.
- Verification: netlog, browser-app, and browser-keyboard unittest modules — 5
  passed; Node presentation tests — 3 passed. Existing real-process/state tests
  suffice for this configuration-only trial; no mocks or new tests. Both requested
  skills were read; no Clojure, runtime, dependency, scope, or host-network changes.
  No human blocker.


## 2026-11-16 — IPv6 override semantics

- Traced registration, network-service forwarding, resolver consumption, and probe
  ordering at pinned upstream commit b914f02d4e2482d125778c774d6788064c074e3b.
  Ordinary Local State values are ignored; the managed/feature override controls
  AAAA filtering, not probe execution. Avoid an unsupported profile-setting trial.
- Next: establish snapshot-matched probe gates and the browser preconnect caller.
  No new isolated capture, host policy change, runtime change, or acceptance claim.
- Verification: netlog, browser-app, and browser-keyboard unittest modules — 5
  passed; Node presentation tests — 3 passed. Existing real-process/state tests
  use no mocks; no new tests were needed for this source-trace slice. Requested
  skills read; no Clojure changes, dependencies, scope change, or human blocker.


## 2026-11-16 — Snapshot-matched resolver call gate

- Bound snapshot 1745788 to its official REVISIONS commit and verified probe
  ordering and branch conditions in matching source. LOCAL_ONLY still probes;
  the WiFi condition comes from resolver options, not the AAAA override.
- Next: trace option construction and the separate browser preconnect caller.
  No new capture, supported suppression switch, runtime change, or acceptance
  claim. Offline checks remain open; no human blocker or scope change.
- Verification: netlog, browser-app, and browser-keyboard tests — 5 passed;
  Node presentation tests — 3 passed. Existing state/real-process tests suffice
  for this source investigation; no mocks or new tests. Both requested skills
  were read; no Clojure changes or dependencies.


## 2026-11-16 — Resolver-option construction

- Snapshot-matched source shows the network service leaves the WiFi probe option
  at true; no preference/switch binding exists on the traced construction path.
  Avoid a speculative profile trial. Next: trace the preconnect caller and assess
  supported probe avoidance. No new capture or offline acceptance claim.
- Verification: netlog, browser-app, and browser-keyboard unittest modules — 5
  passed; Node presentation tests — 3 passed. Existing state and real-process
  tests suffice for this source-only slice; no mocks or new tests. Both requested
  skills were read; no Clojure, runtime, dependency, host-network, or scope change.
  Full offline acceptance remains open; no human blocker established.


## 2026-11-16 — Predictor preference gate

- Snapshot-matched LoadingPredictor checks the ordinary network-prediction profile
  preference; value 2 disables that path. Next: test only in the disposable profile.
  This does not identify the observed caller or promise resolver-probe suppression.
  No new capture, runtime change, host setting, scope change, or acceptance claim.
- Verification: netlog, browser-app, and browser-keyboard unittest modules — 5
  passed; Node presentation tests — 3 passed. Existing state/real-process tests
  suffice for this source-trace slice; no mocks or new tests. Requested skills
  read; no Clojure changes or dependencies. Offline acceptance remains open.


## 2026-11-16 — Disabled prediction capture

- Tested the supported network-prediction value 2 only in the disposable snapshot
  profile. Isolated exploration/preservation pass: 13 local page requests and URL
  jobs, no preconnect markers, but two denied external IPv6 UDP probes remain.
- Next: repeat this configuration and assess probe avoidance separately. One run
  does not identify the earlier caller or establish local-only traffic. No runtime,
  host setting, scope, dependency, or Clojure changes; no human blocker.
- Verification: netlog, browser-app, and browser-keyboard unittest modules — 5
  passed; Node presentation tests — 3 passed. Existing state and real-process tests
  suffice for this configuration trial; no mocks or new tests. Requested skills
  read. Raw logs and temporary wrapper stay outside Git; acceptance.md records
  the profile input and evidence limits. Offline checklist items remain open.


## 2026-11-16 — Disabled prediction repeat verification

- Repeated the isolated disposable-profile capture: exploration/preservation pass,
  13 local URL jobs, no true preconnect markers, and two denied IPv6 UDP probes.
  This confirms the prior observation, not local-only acceptance. Next: assess
  supported resolver-probe avoidance; raw logs remain outside Git.
- Verification: netlog, browser-app, and browser-keyboard unittest modules — 5
  passed; Node presentation tests — 3 passed. Existing state and real-process
  tests cover this configuration-only slice; no mocks or new tests needed. Both
  requested skills were read; no Clojure, runtime, dependency, host-network, or
  scope changes. No human blocker established; offline acceptance stays open.


## 2026-11-16 — Resolver operation boundary

- Snapshot-matched probe functions call UDP ConnectAsync and inspect the local
  address; they do not send a datagram. Lower-layer packet behavior remains
  unverified. The later NAT64 gate cannot suppress the initial IPv6 probe.
- Next: inspect the datagram socket implementation and remaining supported gates.
  No new capture or acceptance claim; external attempts still keep offline checks
  open. No runtime, host, scope, dependency, or Clojure changes; no human blocker.
- Verification: netlog, browser-app, and browser-keyboard unittest modules — 5
  passed; Node presentation tests — 3 passed. Existing state/real-process tests
  suffice for this source-only slice; no mocks or new tests. Requested skills read.


## 2026-11-16 — macOS datagram connection trace

- Snapshot-matched UDPClientSocket ConnectAsync reaches UDPSocketPosix and the
  OS connect call without entering the datagram-send path. This distinguishes
  connection events from send evidence, not external attempts from local requests.
- Next: assess supported probe avoidance. No new capture, acceptance claim,
  runtime change, dependency, host change, or human blocker. Offline checks stay open.
- Verification: netlog, browser-app, and browser-keyboard unittest modules — 5
  passed; Node presentation tests — 3 passed. Existing state and real-process
  tests suffice for this source-only slice; no mocks or new tests. Requested
  skills read; no Clojure changes.


## 2026-11-16 — Socket transfer evidence reporting

- Extended the acceptance report with send/receive event names and byte counts;
  payloads stay excluded. Retained prediction-repeat capture has 13 socket sends
  and 24 receives, not proof of wire delivery. Next: correlate connection sources
  and assess probe avoidance. Offline acceptance remains open.
- Verification: netlog, browser-app, and browser-keyboard unittest modules — 6
  passed; Node presentation tests — 3 passed. Added state-based event-data tests,
  no mocks. Requested skills read; no Clojure, runtime, dependency, host-network,
  or scope changes. No new isolated run or human blocker.


## 2026-11-16 — Transfer-source correlation

- Added `transfer_sources` to the acceptance report. Exact type/ID grouping keeps
  unmatched sources visible and avoids assigning resolver dependencies as socket
  destinations. All retained transfer events correlate with loopback TCP sources;
  denied UDP sources have none. No wire-traffic or acceptance claim follows.
- Next: assess supported probe avoidance; the capture limitation still applies.
  No production, host-network, dependency, scope, or Clojure changes. Requested
  skills read; state-based tests use event values without mocks.
- Verification: `python3 -m unittest tests.test_systura_viewer_netlog` — 5 passed;
  report applied to retained prediction-repeat.json. No new browser run claimed.


## 2026-11-16 — Request summary privacy boundary

- Removed unused initiator values from request-job output: copying them unchanged
  could expose URL paths/queries despite the report's stated boundary. Added a
  state-based regression with a sensitive initiator; no mocks or runtime changes.
- Verification: netlog, browser-app, and browser-keyboard unittest modules — 7
  passed; Node presentation tests — 3 passed. Requested skills read; no Clojure
  changes or dependencies. Next: supported resolver-probe avoidance and final
  offline acceptance remain open. No new isolated capture or human blocker.


## 2026-11-16 — Request outcome preservation

- Fixed defensive NetLog correlation: repeated unmatched end events no longer
  overwrite the first matched outcome. A state-based test covers leading/trailing
  unmatched ends and a subsequent valid attempt. No mocks or production changes.
- Verification: netlog, browser-app, and browser-keyboard unittest modules — 8
  passed; Node presentation tests — 3 passed. Requested skills read; no Clojure
  changes, dependencies, or new isolated capture. Next: supported resolver-probe
  avoidance and final offline acceptance remain open. No human blocker.


## 2026-11-16 — Request source identity

- Added `source_type` beside the existing `source_id` in request-job summaries.
  Reviewers can now correlate full identities with connection evidence; existing
  report fields remain unchanged. A state-based test covers equal IDs with distinct
  types and interleaved outcomes, without mocks.
- Verification: netlog, browser-app, and browser-keyboard unittest modules — 9
  passed; Node presentation tests — 3 passed. Both requested skills were read;
  no Clojure, production, dependency, or scope changes. No new isolated capture
  or acceptance claim. Next: supported resolver-probe avoidance and final offline
  evidence review remain open. No human blocker.


## 2026-11-16 — Connection source metadata boundary

- Connection summaries now retain only type/ID in source and dependency objects,
  rather than copying arbitrary metadata. Existing correlation identities remain
  unchanged. Added a state-based privacy regression without mocks.
- Verification: netlog, browser-app, and browser-keyboard unittest modules — 10
  passed; Node presentation tests — 3 passed. Both requested skills were read;
  no Clojure, production, dependency, or scope changes.
- Next: supported resolver-probe avoidance and final offline evidence review remain
  open. No new isolated capture, acceptance claim, or human blocker.


## 2026-11-16 — Request authority evidence

- Added `port` to request-job summaries (null when omitted). This prevents host-only
  inspection from conflating separate loopback services; it is not an origin verdict.
  State-based tests cover IPv4/IPv6, distinct ports, and credential/path exclusion.
- Verification: netlog, browser-app, and browser-keyboard unittest modules — 11
  passed; Node presentation tests — 3 passed. No mocks, runtime changes, dependencies,
  or Clojure changes; both requested skills were read.
- Next: supported resolver-probe avoidance and final offline evidence review remain
  open. No new isolated capture, acceptance claim, scope change, or human blocker.


## 2026-11-16 — Host-mapping probe boundary

- Snapshot-matched MappedHostResolver forwards usable rewritten and unmatched
  destinations; only failing mappings bypass the underlying resolver. Avoid a
  mapping-only suppression trial that cannot preserve reads and skip this path.
- Next: assess other supported resolver paths/gates. No new isolated capture,
  acceptance claim, runtime change, dependency, host change, or human blocker.
- Verification: netlog, browser-app, and browser-keyboard unittest modules — 11
  passed; Node presentation tests — 3 passed. Existing state and real-process
  tests suffice for this source-only slice; no mocks or new tests. Requested
  skills read; no Clojure changes. Offline acceptance remains open.


## 2026-11-16 — Connection event ordering evidence

- Added `time` to network events and grouped connection/transfer evidence. Original
  values remain unchanged; absent times are null. This supports within-capture
  ordering without floating-point loss, wall-clock conversion, or causal claims.
- Verification: netlog, browser-app, and browser-keyboard unittest modules — 12
  passed; Node presentation tests — 3 passed. Added state-based tests for exact
  large times and missing times; no mocks. Requested skills read; no Clojure,
  runtime, dependency, or scope changes.
- Next: supported resolver-probe avoidance and final offline evidence review remain
  open. No new isolated capture, acceptance claim, or human blocker.


## 2026-11-16 — Request timing evidence

- Added begin_time/end_time to acceptance request-job summaries. Original values
  remain exact; missing times are null. Repeated unmatched ends cannot replace
  the matched timestamp. This permits comparison with connection event times,
  not wall-clock conversion or causal conclusions.
- Verification: netlog, browser-app, and browser-keyboard unittest modules — 13
  passed; Node presentation tests — 3 passed. State-based regression uses event
  data without mocks. Both requested skills were read; no Clojure changes.
- Next: supported resolver-probe avoidance and final offline evidence review
  remain open. No new isolated capture, runtime change, dependencies, scope
  change, acceptance claim, or human blocker.


## 2026-11-16 — Reproducible offline profile

- Replaced dependence on temporary wrapper scripts with opt-in acceptance inputs:
  CHROME_DISABLE_PREDICTION writes only the disposable profile; CHROME_BINARY
  selects the wrapper executable. Defaults and production behavior stay unchanged.
- Fresh isolated run passes exploration/preservation with 13 local URL jobs, no
  preconnect markers, and two denied IPv6 probes. Next: probe avoidance and final
  evidence review; acceptance remains open. No scope change or human blocker.
- Verification: netlog, browser-app, and browser-keyboard tests — 13 passed;
  Node presentation tests — 3 passed. Real browser/processes and state assertions,
  no mocks. Requested skills read; no Clojure changes or dependencies.


## 2026-11-16 — macOS network-handle boundary

- Snapshot-matched Apple notifier inherits unsupported network handles. The
  resolver's non-default target-network bypass is not a supported configuration
  on this path; avoid an invented-handle trial. Next: remaining supported resolver
  paths and final offline review. No new capture or acceptance claim.
- Verification: netlog, browser-app, and browser-keyboard unittest modules — 13
  passed; Node presentation tests — 3 passed. Existing state and real-process
  tests suffice for this source-only slice; no mocks or new tests. Requested
  skills read; no Clojure, runtime, dependency, host-network, or scope changes.
  Offline items remain open; no human blocker established.


## 2026-11-16 — Service-endpoint resolver boundary

- Snapshot-matched ServiceEndpointRequestImpl also checks IPv6 reachability
  before numeric-address and local/cache resolution. Switching request APIs or
  relying on a host-cache hit does not bypass that check on the traced paths.
- Next: assess remaining supported gates and final offline evidence. No new
  capture, acceptance claim, runtime, host-network, dependency, or scope change.
  Offline items remain open; no human blocker established.
- Verification: netlog, browser-app, and browser-keyboard unittest modules — 13
  passed; Node presentation tests — 3 passed. Existing state and real-process
  tests suffice for this source-only slice; no mocks or new tests. Both requested
  skills were read; no Clojure changes.


## 2026-11-16 — Capture coverage evidence

- Added `coverage` to the acceptance report with total event count and unknown
  event-type counts. This exposes unmapped types before reviewers rely on filtered
  connection evidence; it is not a complete-capture or offline acceptance verdict.
- Verification: netlog, browser-app, and browser-keyboard unittest modules — 14
  passed; Node presentation tests — 3 passed. New state-based tests cover repeated
  unknown types and empty captures without mocks or payload disclosure. Requested
  skills read; no Clojure, production, dependency, or scope changes.
- Next: supported resolver-probe avoidance and final offline review remain open.
  No new isolated capture or human blocker.


## 2026-11-16 — Known-event coverage inventory

- Added observed known event names/counts to coverage. Unknown-type counts alone
  hide known events excluded by the network filter. Zero-count types and event
  payloads are omitted. No offline acceptance claim or new isolated capture.
- Verification: netlog, browser-app, and browser-keyboard unittest modules — 15
  passed; Node presentation tests — 3 passed. Added a state-based regression for
  known events outside the filter, without mocks. Requested skills read; no
  Clojure, production, dependency, or scope changes.
- Next: use the inventory in final evidence review; supported resolver-probe
  avoidance remains open. No human blocker established.


## 2026-11-16 — Retained event inventory review

- Reviewed 1,202 mapped events in reproducible-profile.json. All 13 proxy results
  are DIRECT; both omitted socket-open sources match the known denied IPv6 probes.
  No new capture or local-only acceptance claim. Next: supported probe avoidance;
  further report fields need a concrete evidence gap. No human blocker.
- Verification: netlog, browser-app, and browser-keyboard unittest modules — 15
  passed; Node presentation tests — 3 passed. Existing state/real-process tests
  suffice for this evidence-review slice; no mocks or new tests. Requested skills
  read; no Clojure, runtime, dependency, host-network, or scope changes.


## 2026-11-16 — Resolver probe-cache boundary

- Snapshot-matched header/implementation show null initial probe time, fixed
  1,000 ms expiry, and a test-only public seed method. Cache warming cannot remove
  the initial attempt from full-startup evidence. No configuration trial warranted.
- Verification: netlog, browser-app, and browser-keyboard unittest modules — 15
  passed; Node presentation tests — 3 passed. Existing state/real-process tests
  suffice for this source-only slice; no mocks or new tests. Requested skills
  read; no Clojure, runtime, dependency, host-network, or scope changes.
- Next: remaining supported probe gates and final offline acceptance. No new
  isolated capture, acceptance claim, or human blocker.


## 2026-11-16 — Custom DNS resolver boundary

- Snapshot NetworkContext custom-DNS construction retains default reachability
  options. Its disabled resolver cache is not probe-cache control. Next: remaining
  supported gates and final offline review; no new capture or acceptance claim.
- Verification: netlog, browser-app, and browser-keyboard unittest modules — 15
  passed; Node presentation tests — 3 passed. Existing state/real-process tests
  suffice for this source-only slice; no mocks or new tests. Requested skills
  read; no Clojure, runtime, dependency, host-network, or scope changes.
  Offline acceptance remains open; no human blocker established.


## 2026-11-16 — Connection-only capture handling

- Request summaries now return an empty list when the capture has no request-job
  event type. Previously that case raised KeyError while inspecting events.
  Connection/coverage evidence remains separate; absence of jobs is not acceptance.
- Verification: netlog, browser-app, and browser-keyboard unittest modules — 16
  passed; Node presentation tests — 3 passed. Added state-based connection-only
  and empty-capture checks without mocks. Both requested skills were read; no
  Clojure, production, dependency, or scope changes.
- Next: supported resolver-probe avoidance and final offline review remain open.
  No new isolated capture, acceptance claim, or human blocker.


## 2026-11-16 — Missing request authority evidence

- Request jobs without URL parameters no longer abort the acceptance report.
  Host/port remain null and scheme empty; matched error evidence is retained.
  Unknown authority is not local traffic. Added a state-based test without mocks.
- Verification: netlog, browser-app, and browser-keyboard unittest modules — 17
  passed; Node presentation tests — 3 passed. Requested skills read; no Clojure,
  production, dependency, or scope changes.
- Next: supported resolver-probe avoidance and final offline review remain open.
  No new isolated capture, acceptance claim, or human blocker.


## 2026-11-16 — Malformed request authority handling

- Invalid ports and malformed IPv6 authorities no longer abort NetLog request
  summaries. Jobs retain matched errors with unknown authority; parser errors
  are not published because they can expose private URL text.
- Verification: netlog, browser-app, and browser-keyboard unittest modules — 18
  passed; Node presentation tests — 3 passed. State-based tests use no mocks.
  Requested skills read; no Clojure, production, dependency, or scope changes.
- Next: supported resolver-probe avoidance and final offline review remain open.
  No new isolated capture, acceptance claim, or human blocker.


## 2026-11-16 — Network-service switch boundary

- Snapshot public network-service switches expose no probe-disable control;
  address-space overrides only classify endpoints. Next inspect browser/embedder
  consumers rather than trial an unverified historical flag. No new capture or
  acceptance claim; offline checks remain open.
- Verification: netlog, browser-app, and browser-keyboard unittest modules — 18
  passed; Node presentation tests — 3 passed. Existing state/real-process tests
  suffice for this source-only slice; no mocks or new tests. Requested skills
  read; no Clojure, runtime, dependency, scope, or host-network changes. No human
  blocker established.


## 2026-11-16 — Browser resolver configuration boundary

- Snapshot browser/embedder calls forward DNS modes and Happy Eyeballs, not a
  direct reachability-disable input. Next trace ConfigureStubHostResolver consumers
  before a trial. No new capture or acceptance claim; offline items remain open.
- Verification: netlog, browser-app, and browser-keyboard unittest modules — 18
  passed; Node presentation tests — 3 passed. Existing state/real-process tests
  suffice for this source-only slice; no mocks or new tests. Requested skills
  read; no Clojure, runtime, dependency, scope, or host-network changes. No human
  blocker established.


## 2026-11-16 — Stub resolver consumption boundary

- Snapshot ConfigureStubHostResolver changes DNS overrides and a Happy Eyeballs
  boolean, not probe state. The reachability function does not consult that boolean.
  Next: inspect downstream consumers before a trial; no new capture or acceptance
  claim. Offline items remain open; no human blocker established.
- Verification: netlog, browser-app, and browser-keyboard unittest modules — 18
  passed; Node presentation tests — 3 passed. Existing state/real-process tests
  suffice for this source-only slice; no mocks or new tests. Requested skills
  read; no Clojure, runtime, dependency, scope, or host-network changes.


## 2026-11-16 — Happy Eyeballs routing boundary

- Snapshot V3 routes direct HTTP through service-endpoint resolution; legacy/V2
  routes use regular or service-endpoint resolution. Both APIs retain the initial
  reachability check. No suppression trial is justified by this routing choice.
- Next: remaining supported gates or an alternative isolated browser environment.
  No new capture, acceptance claim, scope change, or human blocker. Offline items
  remain open; no runtime, host-network, dependency, or Clojure changes.
- Verification: netlog, browser-app, and browser-keyboard unittest modules — 18
  passed; Node presentation tests — 3 passed. Existing state and real-process
  tests suffice for this source-only slice; no mocks or new tests. Both requested
  skills were read.


## 2026-11-16 — Disposable Linux isolation feasibility

- Podman network-none permits real loopback TCP and rejects external IPv4/IPv6
  with ENETUNREACH. Existing Playwright image has Chromium 116, not the required
  current baseline. Next: prepare a current Linux browser before repository capture.
- No mounts, downloads, host changes, runtime changes, or acceptance claim. Offline
  checks remain open; no human blocker. Requested skills read; no Clojure changes.
- Verification: netlog, browser-app, and browser-keyboard unittest modules — 18
  passed; Node presentation tests — 3 passed. Real process/socket checks use no
  mocks; no new tests needed for this environment-feasibility slice.


## 2026-11-16 — User-directed prototype acceptance boundary

- Replaced browser-wide local-only traffic acceptance with functional offline
  operation using packaged assets and local CLI reads. Repository preservation
  and hostile-content safety remain required.
- Removed background-request/probe suppression and related source/environment
  investigations from the active checklist. Earlier next-action notes for that
  investigation are no longer obligations; removed checks are not marked passed.
- Consolidated design, plan, and acceptance guidance around the bounded criterion.
  Existing OS-isolated evidence can be reused; its review remains unchecked.
- Documentation-only change; no new runtime test or acceptance result is claimed.


## 2026-11-16 — Current native Linux browser readiness

- Built an acceptance-only arm64 Debian image; Chromium 156 renders a local data
  URL under network-none. amd64 emulation failed the browser SSE3 check; use native
  arm64. Versions, image ID, and reproduction are in acceptance.md.
- Next: repository copy, preservation harness, and full-startup NetLog in this image.
  No repository capture or offline acceptance claim. No host mounts, runtime,
  scope, or dependency changes; no human blocker.
- Verification: netlog, browser-app, and browser-keyboard unittest modules — 18
  passed; Node presentation tests — 3 passed. Real browser smoke uses no mocks.
  Both requested skills read; no Clojure changes or new tests needed for this
  environment-preparation slice.


## 2026-11-16 — Bounded offline acceptance complete

- Reviewed existing isolation evidence against the user-bounded criterion. Added
  explicit definition heading/body assertions to close the only identified gap;
  repeated macOS-isolated exploration passed with 13 local page requests and
  unchanged files, Git index bytes/entries, and HEAD. IPv4/IPv6 controls returned
  EPERM. Versions and limits are in acceptance.md.
- Removed stale Linux-preparation next actions from current design/plan/acceptance:
  no new environment is needed. Browser background suppression remains excluded.
  All task checklist items are complete; hand back for implementation review,
  not further probe investigation or full-product approval.
- Verification: Python Systura discovery — 335 passed in 371.681 seconds; Node
  presentation tests — 3 passed; browser-app/keyboard checks — 2 passed. The shell
  wait timed out while discovery continued; its final log confirms successful
  completion. Tests use real processes/state assertions, no mocks. Requested
  skills were read; no Clojure, production, API, or dependency changes.
- Preserved pre-existing workflow, state, task-decisions, global plan, and README
  edits outside this commit. No blocker remains under the current task scope.


## 2026-11-16 — Implementation review

- Added 3 steps to be addressed.

## 2026-11-16 — Review follow-up 1

- Addressed failed-read diagnostics and provenance. Null scope makes no coverage claim; failed graph evidence is separate from the retained list observation.
- Real CLI/Chromium hostile-content check passes for initial failure, stale refresh, node failure, and explicit recovery. Six browser failure tests and three Node tests pass.

## 2026-11-16 — Review follow-up 2

- Addressed process-tree cleanup with isolated POSIX process groups and bounded waits. Real descendants with inherited or redirected pipes stop on timeout and shutdown; the next read succeeds after timeout. Orphan reaping belongs to the OS.
- Process, launcher, and browser-failure tests: 23 passed.

## 2026-11-16 — Review follow-up 3

- Addressed current acceptance and decision documentation; historical evidence and design.md are unchanged. VIEW-D4 retains revision 1: this corrects evidence status, not the stack choice, scope, or applicability. Reviewed its three outgoing relationships; they are unchanged. Addresses bases remain unresolved and unpinned; bounded task evidence does not establish full VIEW-R20 satisfaction.
- Public working validation and non-material revision preview pass; the preview requires no marker change. Index fields and relationship rows are unchanged.
- Final viewer regression: 73 Python tests and 3 Node tests passed. Addressed all 3 review steps; no blockers remain.

## 2026-11-16 — Implementation re-review

- No new actionable findings. Viewer regression: 73 Python tests and 3 Node tests passed.

## 2026-11-16 — Test review

- Added 3 steps to be addressed.

## 2026-11-16 — Test review follow-up 1

- Addressed refresh ordering with explicit, checked scenario slots. Both delayed graph outcomes now check list, provenance, and status after response consumption. All 5 ordering tests pass in real Chromium.

## 2026-11-16 — Test review follow-up 2

- Addressed successful refresh of a graph-absent selection with a real graph-response barrier and repository commits between reads. Chromium verifies current content, separate provenance, counts, label, selection, and preservation; external-change test passes.

## 2026-11-16 — Test review follow-up 3

- Addressed scripted CLI substitutes. Malformed bytes/status use direct validator inputs; timeout/shutdown barriers continue into the bundled CLI. Real Git trace files replace child sentinels, with admitted-read controls. Generic runner programs remain real process workloads, not CLI behavior substitutes. No production paths or options added.
- Removed canned abnormal-exit and malformed-output integration cases; real interpreter failure checks exit/stderr transport. Real blocked CLI timeout still reaps its child and admits a subsequent successful read.
- Final viewer regression: 72 Python tests and 3 Node tests passed. Corrected a case-sensitive interpreter-error assertion before the final run. Addressed all 3 review steps; no blockers.

## 2026-11-16 — Test re-review

- Added 1 step to be addressed.

## 2026-11-16 — Test re-review follow-up

- Addressed 1 review step. Chromium page request events now cover initial rendering, failed refresh, reload, and recovery, including failed requests. Literal-text and inactive-element checks remain. No browser-background claim.
- Verification: 72 viewer Python tests and 3 Node tests passed. A temporary external-image request before reload failed the new assertion as expected; removed the probe before the passing regression run. No blockers.

## 2026-11-16 — Test review after request-capture follow-up

- No further steps added. Verified the full-scenario request capture; 72 viewer Python tests and 3 Node tests passed.

## 2026-11-16 — Test review of removed-selection refresh

- Added 1 step to be addressed.

## 2026-11-16 — Removed-selection refresh follow-up

- Addressed 1 review step. A real graph-response barrier and a new fixture commit
  require fresh graph provenance and fresh R3 unknown-id provenance before Back.
  Repository preservation checks include the new commit.
- Both temporary mutations fail: ignoring Refresh misses the graph barrier;
  omitting its selected-node read misses the new error observation. Production
  code is unchanged. Verification: 72 viewer Python tests and 3 Node tests passed.

## 2026-11-16 — Test-shaper review after removed-selection follow-up

- No new actionable findings. Foreground verification: 72 viewer Python tests and
  3 Node tests passed. An initial background run inherited ignored SIGINT and
  caused two launcher timeouts; the foreground run resolved that test-run error.

## 2026-11-16 — Documentation review

- Added 1 step to be addressed.

## 2026-11-16 — Documentation review follow-up

- Addressed 1 review step: added Ramora navigation and a concise Systura viewer
  guide with usage/evidence and product-model links, distinct from EventStorming.
  Read-only scope and deferred review/write operations are explicit.
- Verified all 12 local links and heading anchors in the guide and Ramora index;
  `git diff --check` passed. Documentation only; runtime tests were not rerun.
  No blockers; design.md and the implementation approach are unchanged.

## 2026-11-16 — Documentation re-review after Ramora follow-up

- No new actionable findings. Documentation links and anchors pass; 17 launcher,
  contract, and HTTP-policy tests and 3 Node presentation tests passed.

## 2026-11-16 — Code-shaper review

- Added 2 steps to be addressed.

## 2026-11-16 — Code-shaper follow-up 1

- Addressed 1 review step. ReadError.cliResult now carries only CLI envelopes; service failures render no observation or diagnostic panel. Nullable CLI evidence and retained graph provenance remain intact.
- Verification: 7 real-browser failure, read, and hostile-content tests passed. Corrected the new test to match the existing diagnostic panel structure. No blockers.

## 2026-11-16 — Code-shaper follow-up 2

- Addressed 1 review step. Shared test-only DevTools transport buffers bytes through NUL framing before UTF-8 decoding; scenario assertions remain separate. Deterministic checks cover multibyte splits, split messages, and combined messages.
- Verification: 72 viewer Python tests and 6 Node tests passed. Keyboard, hostile-content, and repository browser scenarios passed; repository files, Git index, and HEAD were unchanged (`PYTHONPATH=. python3 viewer/tests/repository_offline.py`).
- Additional OS-isolated rerun failed at Chromium sandbox initialization (Operation not permitted); no new OS-isolated acceptance is claimed. The initial repository command also needed `PYTHONPATH=.`. Neither limits the required transport/scenario checks. No remaining review-step blockers.

## 2026-11-16 — Code-shaper re-review

- Added 1 step to be addressed.

## 2026-11-16 — Transport lifecycle review follow-up

- Addressed 1 review step. Terminal process/pipe events and write failures now
  reject and clear pending commands; later commands fail immediately. Browser
  cleanup has bounded graceful and forced waits and preserves scenario errors.
- Verification: 11 Node tests passed, including real-process exit, closed-pipe,
  write-failure, and failed-shutdown checks. Keyboard, hostile-content, and
  repository Chromium scenarios passed; repository files, Git index, and HEAD
  were unchanged. No new OS-isolated acceptance is claimed. No blockers.

## 2026-11-16 — Code-shaper review after transport lifecycle follow-up

- No new actionable findings. Verification: 72 viewer Python tests and 11 Node
  tests passed.
