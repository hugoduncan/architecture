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
  - [x] Add integrated hostile diagnostic coverage through a real malformed-pin CLI error; retain separate full network acceptance.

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
- [ ] Inspect this repository offline through the viewer and capture network activity; verify only local requests during normal operation.
  - [x] Inspect this repository with non-service page requests blocked in Chromium; capture 13 local requests during selection, traversal, Back, and refresh. Page capture does not cover browser background traffic or establish OS-level network isolation.
- [x] Compare model files, Systura indexes, Git index, and HEAD before/after read/safety sessions, excluding deliberate fixture edits; allow only the documented Git-metadata lock creation.
  - Repository acceptance passes in both the main and a disposable linked worktree; Git resolves the correct index path. Earlier real HTTP safety tests cover rejected requests and fixture preservation.
- [x] Run viewer tests and `python3 -m unittest discover -s tests -p 'test_systura*.py'`; record commands, totals, failures, and unresolved checks.
  - 2026-11-16: 315 Python tests and 3 Node tests passed. Browser HTTP, accessibility, and offline acceptance remain separate unchecked items.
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

- [x] Document remaining acceptance procedures and verify desktop access limits; see
  [acceptance.md](acceptance.md). System Events access is not authorized (-1743).
- [x] Establish a process-isolated offline session without changing host networking,
  or obtain an approved full-offline test session; record evidence before completing
  the offline acceptance item above. No spoken screen-reader results are required.

- [x] Refine and verify local OS process isolation: the repository browser check
  passes under the outer macOS sandbox; IPv4/IPv6 external probes return EPERM.
  See acceptance.md for the inner-browser-sandbox exception and capture limits.
- [ ] Complete final offline evidence review, including background-traffic capture
  limits; do not equate page capture with all-process network inspection.

- [x] Add opt-in browser-wide NetLog and graceful browser exit; verify complete JSON
  after isolated repository exploration and unchanged repository/index/HEAD.
- [x] Correlate external background request attempts with NetLog outcomes and review
  the local-only acceptance claim. Page requests alone remain insufficient.

- [x] Test background-service suppression in the isolated browser and repeat NetLog
  review; denied external attempts do not meet literal local-only acceptance.

- [x] Investigate the five remaining browser-service attempts and repeat isolated
  capture with targeted suppression; three denied attempts remain, so acceptance
  is still open.
- [x] Investigate the remaining account-list and async requests and repeat isolated
  capture: account-list attempts are absent; two denied async attempts remain.
- [x] Investigate the remaining async trigger and repeat isolated capture: binary
  strings associate it with AIM eligibility; two feature-name trials still yield
  two denied external attempts. Ineffective flags were not retained.
- [x] Inspect the AIM eligibility feature gate and repeat isolated capture; startup/
  identity-change gate candidates still yield two denied external attempts.
- [x] Evaluate a current unbranded Chromium build and repeat isolated capture: snapshot
  1745788 (160.0.8167.0) timed out with both wrappers; no acceptance claimed.
- [x] Add command-stage/error reporting and repeat isolated unbranded exploration
  and browser-wide capture. The run passes; the earlier timeout did not recur.
- [x] Repeat unbranded capture with suppression flags and investigate timeout
  reproducibility: two runs pass without timeout; each has two denied external
  attempts. The original timeout cause remains unknown.
- [x] Inspect snapshot-specific AIM feature configuration and test whether the
  remaining external attempts can be suppressed without redirecting requests:
  combined prefixed/unprefixed AIM flags yield 13 local jobs and no external jobs.
- [x] Repeat the isolated AIM-suppression capture and review browser-wide capture
  limits: URL jobs are local, but external DNS/QUIC and denied UDP attempts remain.
- [x] Extend acceptance inspection beyond URL request jobs to connection/resolver
  events; retain source identities, phases, endpoints, and errors without inferring
  wire traffic from resolver results. State-based tests and prior-capture inspection pass.
- [x] Test suppression of speculative QUIC/DNS activity and repeat isolated capture:
  exploration/preservation pass, but denied external TCP and IPv6 UDP attempts remain.
- [ ] Trace remaining preconnect sources and resolver IPv6 probes to configuration
  gates; repeat isolated capture without changing normal viewer behavior.

- [x] Expose HTTP-stream preconnect markers, dependency links, and resolver probe
  cache/results in the acceptance report; verify with state-based tests and the
  retained capture. Browser-level trigger/gate identification remains open.

- [x] Test the additional `--disable-preconnect` switch in isolated snapshot
  1745788: exploration/preservation pass, but external preconnects and IPv6 probes
  remain. Do not retain the ineffective switch.
- [x] Trace `net.ipv6_reachability_override_enabled` registration and consumer
  before testing a disposable-profile setting; the binary string is not evidence
  of supported behavior. Keep the browser preconnect caller investigation open.

  - Upstream pinned source shows managed-only preference use and AAAA filtering,
    not probe suppression. No ordinary profile-setting trial is justified.
- [x] Identify the snapshot-matched resolver probe call gate; retain the separate
  browser preconnect caller investigation. Do not infer probe suppression from
  the IPv6 override name.

  - Official REVISIONS metadata identifies the exact source commit. LOCAL_ONLY
    still probes; network-handle, WiFi-option, and cache branches are confirmed.
- [x] Trace snapshot-matched resolver-option construction: the network service
  retains the true default and exposes no setting on this construction path.
- [ ] Trace the browser preconnect caller and assess supported ways to avoid
  remaining probes before another capture; do not infer a global absence of
  configuration from the bounded resolver-option trace.

- [x] Trace the LoadingPredictor user-setting gate in snapshot-matched source;
  distinguish a supported profile preference from proof of the observed caller.
- [x] Test disabled network prediction in the disposable acceptance profile and
  repeat isolated capture: 13 local URL jobs, no preconnect markers, and two denied
  external IPv6 UDP probes. Exploration and preservation pass.
- [x] Repeat the disabled-prediction capture: exploration/preservation pass again;
  13 local URL jobs, no true preconnect markers, and two denied IPv6 UDP probes.
- [ ] Assess supported avoidance of the remaining resolver probes; absent
  preconnect markers do not establish all-process local-only traffic.

- [x] Trace the snapshot probe operation and NAT64 ordering: the initial IPv6
  probe uses ConnectAsync before local resolution; the later NAT64 gate cannot
  suppress it. No packet-transmission or acceptance claim follows.
- [x] Trace the snapshot datagram socket implementation and distinguish route
  checks from packet transmission; retain the literal local-only acceptance rule.

  - macOS ConnectAsync reaches OS connect without a datagram-send call; this is
    not wire-capture evidence or a supported suppression gate.

- [x] Retain socket send/receive event counts and source identities in the offline
  report without payloads; test event-data outputs and inspect the retained capture.
- [x] Correlate transfer events with connection sources before drawing traffic
  conclusions; absence of a send event is not all-process wire evidence.

- [x] Remove unused request initiators from the acceptance report; verify that
  initiator paths/query values cannot leak into request-job summaries.

- [x] Preserve matched request-job outcomes when a capture contains unmatched
  end events; verify a denied attempt cannot be overwritten as completed.

- [x] Retain source type with request-job source ID; verify interleaved equal IDs
  of different types preserve distinct outcomes in the acceptance report.

- [x] Limit connection-report source and dependency metadata to type and ID;
  verify extra metadata is excluded with a state-based regression.

- [x] Retain explicit request ports in acceptance summaries; test distinct
  loopback ports, IPv6, omitted ports, and exclusion of URL credentials.

- [x] Inspect snapshot host-mapping forwarding before a resolver-rule trial:
  usable loopback mappings still reach the resolver; early failure is not a
  working exploration route. No new capture or acceptance claim.

- [x] Preserve original connection/transfer event times for offline evidence ordering;
  test exact large values and missing timestamps without inferring causality.

- [x] Retain exact request-job begin/end times for comparison with connection
  evidence; verify missing times and unmatched repeated ends without mocks.

- [x] Make the disposable disabled-prediction profile and browser binary selection
  reproducible from checked-in acceptance tooling; verify isolated exploration,
  preservation, and NetLog outcomes without temporary wrapper scripts.

- [x] Check snapshot-matched Apple network-handle support before considering the
  resolver's non-default-network bypass: the Apple notifier inherits false
  support. Do not invent a target-network handle as a suppression setting.

- [x] Check the snapshot service-endpoint resolver entry path: both request APIs
  run reachability before local/cache resolution. Do not propose an API or
  host-cache switch as a bypass on this evidence; offline acceptance stays open.

- [x] Expose total capture event count and unknown event-type counts; verify empty
  captures and repeated unknown types with state-based tests without payload output.

- [x] Include observed known event names/counts in capture coverage so reviewers
  can inspect events omitted by the network filter; test without payload output.


- [x] Review the retained capture's known-event inventory beyond the connection
  filter: all 13 proxy results are DIRECT; both socket-open sources correlate
  with known denied IPv6 probes. Do not infer complete capture or acceptance.

- [x] Check snapshot reachability-cache initialization and lifetime before a
  cache-warming trial: initial probe and fixed 1,000 ms expiry prevent a complete
  startup bypass. Do not seed through test-only APIs or omit startup capture.


- [x] Inspect snapshot custom-DNS resolver construction: the standalone branch
  retains default reachability options; its cache switch does not seed probe state.
  Do not infer a supported probe bypass or new offline evidence from DNS overrides.

- [x] Handle captures without a URL request-job event type; verify empty request
  summaries retain separate connection/coverage evidence without acceptance claims.

- [x] Preserve request jobs with omitted URL parameters as unknown-authority
  evidence; verify matched errors remain visible without classifying them as local.

- [x] Preserve jobs with malformed URL ports or IPv6 authorities as unknown
  authority; verify matched errors and exclusion of private parser text with
  state-based tests. Offline acceptance remains unchecked.


- [x] Inspect snapshot public network-service switches and construction for a
  reachability-disable control: none appears in this bounded surface. Address-space
  classification is not probe suppression; no speculative flag retained.
- [x] Inspect browser/embedder resolver configuration consumers for supported probe
  controls before another isolated capture: no direct disable input on traced calls.
- [x] Trace ConfigureStubHostResolver consumption, including Happy Eyeballs: the
  setter does not alter probe state and the probe does not consult the boolean.
- [x] Inspect downstream Happy Eyeballs consumers for request-routing effects:
  both selected resolver APIs retain the reachability check; no trial justified
  by this routing choice alone.
- [ ] Assess remaining supported probe gates or an alternative isolated browser
  environment; retain the local-only acceptance rule.

- [x] Check disposable Linux network-none feasibility without host mounts: real
  loopback TCP passes and external IPv4/IPv6 fail with ENETUNREACH. Bundled
  Chromium 116 is too old for the current-browser acceptance baseline.
- [ ] Prepare a current compatible Linux Chromium in a disposable environment;
  then repeat isolated repository exploration and browser-wide startup capture.
