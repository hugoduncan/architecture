# Implementation checklist

Follow [plan.md](plan.md) in order. Record commands, outcomes, decisions, and evidence
in implementation.md. Each test action requires passing results or a recorded blocker.
No item below is complete from document review alone.

## Slice 1 — Public read adapter

- [x] Add temporary Git fixtures for isolated/retired/new nodes, all six relationship kinds, distinct kinds between endpoints, missing reviewable pins, pending content, staged-only changes, and large revisions/pins.
- [x] Implement the fixed same-checkout CLI adapter with canonical root, literal validated IDs, argument arrays, operation allowlist, serialized execution, and no private imports or model parsing.
- [x] Implement `systura/1` success/error validation and lossless viewer transport; verify required envelope, node, edge, content, diagnostic, scope, and identity fields against the linked result schemas.
- [x] Implement the 30-second child timeout and child termination/reaping; verify no automatic retry and no surviving child after timeout.
- [x] Add real graph/node process tests over the fixtures; assert provenance, incoming/outgoing ownership, committed references, pending states, and exact values above 2^53 through the 100-digit CLI limit.
- [x] Add adapter tests for missing CLI, malformed/unsupported output, wrong field types, absent fields, and abnormal process exit; assert distinct errors rather than empty results.
- [x] Add real lock-contention and unfinished-journal tests; assert preserved `writer-busy`/`recovery-required` diagnostics with no repair or mutation.

- [x] Connect the validated read contract to the process adapter; test early busy/recovery error envelopes, missing CLI, timeout, and shutdown through that adapter.
- [x] Verify successful concurrent adapter reads serialize with a deterministic child barrier; shutdown coverage now verifies active and queued reads stop. Successful graph/node reads use socket release barriers and a nonblocking OS exclusion lock; each child is reaped.

## Slice 2 — Local service

- [x] Extract and test pure HTTP header admission, including duplicate fields and port-80 browser-origin serialization. This does not establish live HTTP or browser acceptance.
- [x] Wire header admission into the HTTP handler before CLI dispatch; verify rejection status, response headers, and no-child behavior through live requests.

- [x] Add packaged assets to the live handler; an explicit allowlist serves the static shell and CSS with Host-only admission. Live tests verify initial navigation, rejected paths/methods, and no CLI child.
- [x] Add the foreground launcher with required canonical `--root`, optional `--port`, 127.0.0.1 binding, printed actual URL, and clear configuration/port-conflict errors.
- [x] Add fixed packaged-asset delivery and graph/node GET routes; reject arbitrary paths, unknown/duplicate parameters, browser-supplied roots/commands, and unsupported methods/routes.
- [x] Implement the complete HTTP admission policy, including duplicate-header detection, actual-port Host comparison, optional matching Origin, required same-origin fetch metadata, no CORS, and API no-store responses.
- [x] Add direct HTTP tests for every policy-matrix row and header variant; assert 403, no model data, and no started CLI child on rejected API requests.
- [x] Test canonical port-80 authority/origin handling without requiring privileged binding; record live port-80 coverage separately. Parsed-header tests pass; live port-80 binding was not attempted. Chromium checks remain in Slice 5.
- [x] Add process tests for invalid roots/ports, port conflicts, loopback-only binding, and Ctrl-C during an active read; verify server and child processes stop. Active-read coverage uses an unchanged launcher in a disposable checkout with a real barrier-controlled child.
- [x] Test path traversal, encoded path/ID attacks, option-like IDs, shell metacharacters, and rejected mutation methods; verify no command/path injection or repository changes.

## Slice 3 — Exploration UI

- [x] Add pure list/detail presentation inputs and state-based tests for search/counts, observation ownership, exact numbers, and relationship meaning. No DOM or browser acceptance is implied.
- [x] Add literal DOM rendering for list/detail inputs, with real Chromium checks for hostile text, exact values, provenance, replacement, and native control identity. This is renderer evidence only.
- [x] Add fixed same-origin browser reads and verify real Chromium graph/node reads, exact revisions, literal missing IDs, and retained CLI errors through the service.
- [x] Connect the renderer to the static shell and browser reads; add consumed modules to the fixed asset allowlist.

- [x] Add packaged list/detail HTML, CSS, and JavaScript with explicit representation inputs, native controls, visible focus, labelled regions, live status, and usable narrow layout.
- [x] Implement ID/title search, clear-search, visible/total counts, and isolated/retired entries using graph data only.
- [x] Implement literal node detail with all supplied identity/state fields, definition text, repository/HEAD/state/scope, last-loaded status, and separate diagnostics.
- [x] Implement incoming/outgoing relationships using node data only; show source, target, direction, kind, exact pin, missing-reviewable versus non-reviewable pins, and child-to-parent Refines.
- [x] Implement endpoint selection and Back by direct node reads, including search-hidden and graph-absent IDs; preserve list counts and label successful graph-absent detail.
- [x] Add browser checks for search, clear-search, counts, selection, traversal, Back, provenance, and exact large-number display.
- [x] Test hostile text in titles, definitions, and diagnostics; verify literal display without scripts, active authored links, or external requests.
  - [x] Verify hostile titles and definitions through real CLI/service/Chromium reads; assert literal HTML/Markdown, no authored active elements, same-origin application resource entries, and repository preservation.
  - [x] Add integrated hostile diagnostic coverage through a real malformed-pin CLI error; retain the separate bounded offline-operation check.

## Slice 4 — Refresh and failures

- [x] Implement manual refresh of graph and selected ID, invalidating prior detail and showing current detail only when the requested node read succeeds. Retain requested identity for retry on failures; only `unknown-id` establishes absence in that observation.
- [x] Implement distinct loading, empty-model, no-match, unavailable CLI, incompatible-output, CLI-error, and disconnection states with explicit retry and stale labels for retained data.
- [x] Test delayed node success and `unknown-id` responses after a newer selection in real Chromium; verify newer detail/status and subsequent direct Back reads.
- [x] Test a delayed Back response after a newer selection with deterministic barriers; verify newer detail/status and subsequent Back navigation.
- [x] Test an overlapping refresh success with deterministic barriers; verify the newer list, graph provenance/status, and selected detail remain unchanged.
- [x] Test a delayed refresh error after a newer successful refresh with deterministic barriers. A real unavailable-CLI response arrives after the newer graph/detail reads.
- [x] Implement request-generation guards for selection, Back, and refresh; verify delayed older successes/errors cannot overwrite newer observations.
- [x] Test an external edge/pin edit between graph and node reads; verify detail and its provenance come only from the node result.
- [x] Test an endpoint added after graph load; verify traversal and Back read it without changing list counts.
- [x] Test endpoint removal before traversal and selected-ID absence after refresh; verify direct reads, explicit `unknown-id`, no unrelated old detail, and available Back/Refresh.
- [x] Test unavailable-CLI refresh in real Chromium: retain list/provenance with stale and retry labels, clear old detail, preserve requested ID, and recover only on explicit Refresh.
- [x] Test incompatible-output refresh in real Chromium with a real malformed-output child; verify stale retained list/provenance, cleared detail, requested identity, and explicit recovery.
- [x] Test failed refresh and interrupted service read connections with retained data; verify explicit stale status and recovery only after a new successful read. Real sockets close without an HTTP response; full service stop/restart is not covered.

- [x] Test busy/recovery CLI failures in real Chromium using a held operation lock and unfinished journal; verify stale list/provenance, cleared detail, retained identity, explicit recovery, and unchanged journal.

- [x] Test timed-out refresh reads in real Chromium with a real waiting child and production deadline enforcement; verify stale list/provenance, cleared detail, retained identity, and explicit recovery.

- [x] Test valid empty-model display, search/clear, and refresh loading in real Chromium; preserve empty-result provenance and distinguish empty from no-match and failure.
- [x] Verify initial loading with a deterministic read barrier; distinguish it from empty/no-match and verify no invented detail or provenance before response release.

## Slice 5 — Acceptance and handoff

- [x] Execute the HTTP matrix in current desktop Chromium, including normal GET without Origin, unrelated-site fetches, and same-host different-port fetches; capture headers and no-child evidence for rejected reads.
  - [x] Real Chromium GETs cover same-origin without Origin, same-host different-port (`same-site`), and localhost-to-numeric-loopback (`cross-site`), using CORS and no-CORS modes. Captured request headers, 403 error-only bodies, opaque/blocked browser results, and a real child sentinel establish rejection before CLI execution.
  - [x] Verify Chromium cross-origin preflight rejection for same-host different-port and localhost sources; assert OPTIONS headers, error-only 403 responses, browser rejection, and no CLI child or repository change.
  - [x] Verify direct Chromium navigation to graph and node APIs: metadata `none`/`navigate`/`document`, absent Origin, error-only 403, and no CLI child or repository change. Forbidden header variants remain direct-HTTP evidence, not browser-generated cases.
- [x] Complete keyboard-only exploration, traversal, Back, refresh, accessibility-tree loading/error status, and narrow-layout checks; record tested environment versions. Spoken screen-reader testing is excluded by user direction, not counted as passed.
  - [x] Verify refresh loading and stale-list text in Chromium accessibility statuses with a deterministic real-request barrier; old detail is absent until completion. Speech testing is outside task scope.
  - [x] Verify disconnection errors expose stale-list and retry text in Chromium live-status accessibility nodes; keyboard Refresh recovers after network restoration without automatic retry. Speech testing is outside task scope.
  - [x] Verify Chromium exposes named regions/controls and three polite, atomic live statuses with current text in its accessibility tree. This does not establish spoken announcements.
  - [x] Verify keyboard-only search, selection, traversal, Back, refresh, clear-search focus return, and visible focus through real Chromium input. Speech testing is outside task scope; loading/error accessibility-tree checks pass.
  - [x] Add a persistent live region for search counts/no-match results; verify updates without detaching the region in real Chromium. This is DOM evidence, not screen-reader acceptance.
  - [x] Verify 320 CSS pixel layout in real Chromium with long identities/titles/definitions, exact revisions, expanded provenance, traversal, and Back; no horizontal page overflow or clipped controls. Keyboard checks pass separately; speech testing is outside task scope.
- [x] Review the recorded OS-isolated repository run against the bounded offline
  criterion in design.md: selection, definition inspection, traversal, Back, refresh,
  packaged assets/local CLI reads, and repository preservation with external
  networking unavailable. Record the evidence used and any specific gap.
  - Existing evidence: the loopback-only macOS sandbox run passed exploration and
    preservation; IPv4/IPv6 external controls returned EPERM. See acceptance.md.
    Browser background attempts are outside scope; no new capture is required
    merely to suppress them.
  - 2026-11-16: evidence review and repeated macOS-isolated run passed, including
    explicit definition heading/body assertions. All 13 page requests were local;
    files, Git index bytes/entries, and HEAD were unchanged. External IPv4/IPv6
    controls returned EPERM. See acceptance.md for versions and limits.
- [x] Compare model files, Systura indexes, Git index, and HEAD before/after read/safety sessions, excluding deliberate fixture edits; allow only the documented Git-metadata lock creation.
  - Repository acceptance passes in both the main and a disposable linked worktree; Git resolves the correct index path. Earlier real HTTP safety tests cover rejected requests and fixture preservation.
- [x] Run viewer tests and `python3 -m unittest discover -s tests -p 'test_systura*.py'`; record commands, totals, failures, and unresolved checks.
  - 2026-11-16 final pass: 335 Python tests and 3 Node tests passed. This regression result is separate from browser and offline acceptance evidence.
- [x] Write usage documentation for startup/stop, prerequisites, two-operation CLI compatibility, numeric transport, prototype limits, errors/retry, and measured test evidence. See `viewer/README.md`; launcher, HTTP, and contract verification passed (17 tests).
- [x] Reconcile all eight project decisions with implementation under their completion rules; discover existing Systura records before allocation and record each resulting ID/path without invented approval or pins.
  - [x] Reconcile decision 1 as VIEW-D4 after index/history discovery; retain unassessed Addresses links.
  - [x] Reconcile decision 2 as VIEW-D5 after index/history discovery; retain unassessed Addresses links. Working validation and relationship-index check pass.
  - [x] Reconcile decision 3 as VIEW-D6 after index/history discovery; retain unassessed Addresses links. Lifecycle tests and working index checks pass.
  - [x] Reconcile decision 4 as VIEW-D7 after index/history discovery; retain unassessed Addresses links. Adapter/contract tests and working index checks pass.
  - [x] Reconcile decision 5 as VIEW-D8 after index/history discovery; retain unassessed Addresses links. Presentation/render/layout tests and working index checks pass.
  - [x] Reconcile decision 6 as VIEW-D9 after index/history discovery; retain unassessed Addresses links. Literal rendering/hostile-content tests and working index checks pass.
  - [x] Reconcile decision 7 as VIEW-D10 after index/history discovery; retain the unassessed Addresses link. Direct HTTP/browser policy tests and working index checks pass.
  - [x] Reconcile decision 8 as VIEW-D11 after index/history discovery; retain unassessed Addresses links. Chromium keyboard/layout/policy tests pass.
- [x] Validate/rebuild affected Systura indexes under protocol rules after the decision handoff; keep this authoring evidence separate from viewer read-only preservation evidence.
- [x] Update current project/task orientation for the implemented feature and document deferred work and incomplete acceptance without claiming full viewer conformance.

## Excluded acceptance work

Browser-wide local-only traffic verification, background-service/probe suppression,
Chromium source tracing, and alternative-environment work solely for suppressing
browser attempts are removed from this task. They are not passed checks. Prior
investigation evidence remains in implementation.md and Git history. Keep the
hostile-content external-request safety checks above.


## Implementation review follow-ups — 2026-11-16

- [x] Preserve and display failed graph-read diagnostics in `viewer/app.mjs`.
  `refresh()` currently displays only the error code/message and discards
  `error.result`; on an initial `invalid-catalog` failure, no selection is possible
  and the supplied locations and diagnostic details are inaccessible. Keep failed
  read diagnostics and available provenance separate from any retained successful
  graph observation. Apply the same provenance rule to failed node reads, which
  currently render only the diagnostic array. Add real CLI/browser checks for an
  initial graph failure without a selection and a failed refresh with retained data;
  verify literal diagnostics, honest scope, stale labels, and explicit recovery.
- [x] Bound cleanup of the complete CLI process tree in
  `scripts/systura_viewer_process.py`, not only the direct Python child. The bundled
  CLI starts Git subprocesses (`scripts/systura_catalog.py:git`). `child.kill()`
  leaves descendants running; the timeout path also calls `communicate()` without
  a deadline, so inherited output pipes can delay the timeout response indefinitely.
  Review reproduction: a real child started a two-second descendant with inherited
  pipes; `ProcessRunner(timeout=0.1)` returned `timeout` only after 2.05 seconds.
  Add real descendant-process tests for timeout and shutdown, including descendants
  with inherited pipes and redirected output. Verify bounded return, no surviving
  operations, and successful admission of the next read after timeout.
- [x] Reconcile current acceptance and decision documentation with the completed
  bounded offline check and VIEW-D12. `systura/systura-viewer/INDEX.md` and
  `INDEX/integration-boundary.md` still say spoken screen-reader and full offline
  acceptance remain open; VIEW-D4 also says those checks remain incomplete.
  `viewer/README.md` and the integration boundary still name VIEW-D4–D11 as the
  current choices rather than VIEW-D4–D10 and VIEW-D12. Update current statements
  under the Systura rules, without rewriting historical implementation evidence,
  reinstating excluded checks, or claiming full product conformance.

## Test review follow-ups — 2026-11-16

- [x] Repair the refresh-ordering checks in
  `tests/test_systura_viewer_browser_ordering.py`. The final `page.replace()`
  searches for `includes('Loaded R1')`, but the generated page contains
  `includes('Loaded R1.')`. The replacement therefore does nothing: both refresh
  cases run the Back check instead of asserting that the newer list, graph
  provenance, and graph status survive the released old response. Build the
  scenario without this silent string replacement and execute those assertions
  for delayed success and delayed error. Keep the real response barrier and
  assert after the browser consumes the released response.
- [x] Add a real CLI/browser check for a successful selected-node read when that
  ID is absent from the replacement graph. The current external-change test
  covers graph-absent traversal and a refresh that returns `unknown-id`, but not
  the successful refresh case required by design.md. Hold a graph response that
  omits the selected ID, add the ID in the fixture before the following node read,
  then release the response. Verify current detail, its own provenance, the
  not-in-loaded-list label, unchanged graph counts, and preserved selection.
- [x] Remove scripted CLI substitutes from viewer adapter/HTTP/browser failure
  tests under this review's no-stub rule. For example,
  `test_process_output_must_satisfy_read_contract` writes a program that returns
  canned bytes/status, and `check_failed_refresh` replaces `adapter.cli` with
  programs that print invalid JSON or wait indefinitely. Executing these programs
  as real processes does not remove their role as behavior stubs. Keep malformed
  contract cases as direct data inputs to the validator; use real dependency
  state and barriers around the bundled CLI for integrated failures and timing.
  Review the child-sentinel and replacement-CLI fixtures in the HTTP, policy,
  process, and launcher tests on the same basis. Preserve their observable safety
  and cleanup assertions without adding test-only production options or paths.

## Test re-review follow-up — 2026-11-16

- [x] Retain page-request evidence across the full hostile-content scenario in
  `tests/test_systura_viewer_browser_hostile.py`. The only resource-entry check
  runs after `frame.contentWindow.location.reload()`, which discards the earlier
  document's performance timeline. Thus it does not check requests caused by the
  first title/definition rendering or the failed-refresh diagnostics. Capture
  page requests before loading authored content and retain them across reload
  (for example, with Chromium's page network events). Assert that none of these
  phases requests an authored external URL, including failed requests. Keep the
  literal-text and inactive-element assertions. This is page-level hostile-content
  safety coverage, not the excluded browser-background traffic investigation.

## Test review follow-up — removed-selection refresh

- [x] Make the removed-selection refresh check in
  `tests/test_systura_viewer_browser_changes.py` require a new graph read and a new
  selected-node read. After the preceding traversal returns `unknown-id`, the test
  clicks Refresh and waits for the same error text; its `1 / 1` count and empty
  detail assertions also already hold before the click. A temporary mutation that
  ignores Refresh when detail status contains `unknown-id` still passes this test.
  Use observable request completion or real response barriers to distinguish the
  new reads from the previous observation. Assert the new graph observation and
  the selected ID's new `unknown-id` result before Back. Verify that ignoring this
  refresh, or omitting its selected-node read, makes the test fail. The review
  mutation was removed; production code is unchanged.

## Documentation review follow-up — 2026-11-16

- [x] Add Systura viewer navigation to `ramora/INDEX.md` and a concise subject
  guide under `ramora/`. The current index lists only system design, EventStorming,
  and KAOS; no Ramora page describes or links to the implemented Systura viewer.
  Distinguish it from EventStorming and link to `viewer/README.md` for startup,
  exploration, refresh, error handling, and test evidence, and to
  `systura/systura-viewer/INDEX.md` for the product model. State the read-only
  prototype boundary and deferred review/write operations. Use links rather than
  duplicating the detailed usage guide or authoritative model.

## Code-shaper review follow-ups — 2026-11-16

- [x] Distinguish service failures from CLI observations in `viewer/reads.mjs`
  and `viewer/app.mjs`. `read()` puts every error body in `ReadError.result`,
  including service-only `{error: {code, message}}` responses. Both UI error paths
  then pass that body to `observation()` and `renderObservation()`, which expect
  repository, HEAD, state, scope, pending IDs, and diagnostics. An unavailable CLI
  therefore produces an observation with undefined fields and a new load time,
  rather than only the service failure. Make the error data shapes explicit and
  render provenance only when a CLI envelope supplies it. Preserve nullable CLI
  provenance and retained successful graph observations. Extend failure checks to
  assert that service-only failures create no observation or diagnostic panel,
  while CLI failures still display their supplied evidence.
- [x] Make the Chrome DevTools pipe reader UTF-8 safe and share its transport
  implementation across `viewer/tests/keyboard.mjs`, `hostile-network.mjs`, and
  `repository-offline.mjs`. Each currently calls `chunk.toString()` before joining
  pipe chunks. Pipe boundaries can split a UTF-8 character; splitting the bytes of
  `λ` this way produces `��` in an otherwise valid JSON result. Buffer bytes until
  a complete NUL-delimited message is available, or use a streaming UTF-8 decoder.
  Keep scenario assertions separate from the shared framing/request transport.
  Add deterministic checks for split multibyte characters, split messages, and
  multiple messages in one chunk, then rerun the three real-browser scenarios.

## Code-shaper re-review follow-up — 2026-11-16

- [ ] Give `viewer/tests/devtools-pipe.mjs` an explicit closed/failed state.
  It handles response messages only: child exit, pipe closure, and write failures
  do not reject pending commands or prevent new ones. A review check with a real
  child that exited before replying left `Target.createTarget` unresolved and in
  `pendingMethods()` after exit. This prevents callers from reaching reliable
  cleanup and reporting the transport failure. Reject and clear pending commands
  on terminal transport events, reject later commands immediately, and handle
  write errors. In `hostile-network.mjs` and `repository-offline.mjs`, keep cleanup
  bounded: they currently clear the watchdog before awaiting `Browser.close` and
  child exit. Preserve the original scenario error if cleanup also fails. Add
  real-process checks for exit before response, closed pipes, and failed shutdown;
  retain the framing tests and rerun the three Chromium scenarios. This is test
  transport lifecycle work, not browser-background or offline-scope expansion.
