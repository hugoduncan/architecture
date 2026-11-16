# Implementation plan

## Approach

Implement the read-only prototype defined by [design.md](design.md), including
[exploration rules](design/exploration-and-observations.md) and the
[HTTP policy](design/http-request-policy.md). Preserve the task/product distinction
in [task decisions](task-decisions.md) and [project decisions](project-decisions.md).
The existing implementation.md is the execution record; append decisions and test
results there. The adapter, service, exploration UI, refresh, and failure-state
implementation are complete, with real-process and Chromium verification. Remaining
work is acceptance: full offline inspection. Spoken screen-reader checks are outside
this task’s acceptance scope.
Decision records, model indexes, and current orientation are complete. Port-80
rules have parsed-header coverage only; live port-80 binding was not attempted.

### Structure and runtime

Use `scripts/systura_viewer.py` as the Python 3.10+ foreground entry point, with
viewer-owned supporting modules only where needed. Put packaged HTML/CSS/JavaScript
and usage documentation under `viewer/`; put Python tests under `tests/` and browser
checks under `viewer/tests/`. Keep production assets on an explicit allowlist that
excludes tests. No frontend build, runtime packages, private CLI imports, repository
parser, database, or persistent browser state.

Require `--root`; resolve it to a canonical Git worktree top level and reject invalid
roots. Locate `scripts/systura_review.py` relative to the viewer checkout, not the
target root or PATH. Use the current Python interpreter. Support `--port`, defaulting
to 0 for an OS-assigned port; print the actual `http://127.0.0.1:P` URL. Bind only to
127.0.0.1. Fail clearly on configuration or bind errors. Track child processes; on
Ctrl-C stop admission, terminate active children, reap them, and close the server.

### Read adapter and HTTP boundary

Expose GET `/api/graph` and `/api/node?id=ID`; reject extra/duplicate parameters and
invalid IDs. Accept one decoded ID using the public identity constraints, not an
invented numeric-ID grammar. Pass it as a literal positional argument with option
termination; never accept a command, path, or root from HTTP input.

Invoke only `graph --state working` and `node --content --state working` with explicit
`--root` before the command. Serialize viewer CLI execution to avoid contention
between its own reads; preserve external `writer-busy` errors without retry. Apply
a 30-second child deadline, terminate/reap on timeout, and report the failed read.

Validate success and error envelopes (including null scope on CLI errors), required
fields, types, operation scope, and
selected identity against the documented `systura/1` subset. Use the
[CLI contract](../../../systura/systura/revision-tooling.md) and
[result schemas](../012-systura-material-revision-tooling/plan/results.md) as contract
references; verify them through public process tests. Never treat diagnostics as
approval or turn malformed output into empty data.

Decode CLI JSON integers losslessly in Python. In the viewer JSON transport, encode
integer values as decimal strings, including nested diagnostic values, before browser
JSON parsing. Validate numeric fields as needed without converting revisions or pins
to JavaScript Number. Preserve nulls, booleans, committed references, and exact text.
Document this viewer transport conversion separately from the CLI contract.

Enforce the HTTP policy before dispatch, using all occurrences of Host, Origin, and
Sec-Fetch-Site. Reject authority/origin/fetch-metadata failures with 403 and no model
data. Reject unsupported methods/routes independently. Serve only fixed assets;
set API `Cache-Control: no-store`, send no CORS permissions, and use relative fetches.
No write routes, tokens, filesystem serving, or automatic repair.

### Browser observations

Use explicit `list-item` and `detail` inputs keyed by proposition ID. Graph results
own list data/counts; node results exclusively own detail, content, and relationships.
Keep provenance and diagnostics with each result, including node scope's restricted
diagnostic coverage. Render model content with text nodes, never HTML or active links.

Use separate graph/selection request generations to discard late results. Refresh
invalidates old detail and requests graph then selected node, even when that ID is
absent from the graph. Traversal and Back also read IDs directly. Keep list counts
unchanged when a detail-only endpoint loads. Only `unknown-id` establishes a missing
selection; other failures retain distinct errors and explicitly stale retained data.
Keep the requested ID available for retry on other errors; success restores current
detail, not permission to discard identity on failure. Provide manual retry, native
controls, visible focus, labelled regions, live status, and a narrow-layout route.

## Slice order

1. **Public read adapter:** contract fixtures, lossless transport, process execution,
   and real graph/node integration tests.
2. **Local service:** startup/shutdown, fixed assets/routes, request admission, and
   direct HTTP safety tests. Exit with a usable local read API and static shell.
3. **Exploration UI:** searchable list, literal detail, relationship traversal, Back,
   exact numbers, accessible controls, and per-result provenance.
4. **Refresh and failures:** external-edit behavior, missing endpoints, stale results,
   request ordering, and recovery through explicit reads only.
5. **Acceptance and handoff:** Chromium/accessibility/offline checks, CLI regression,
   preservation evidence, usage documentation, and project-decision reconciliation.

Tests accompany each slice; later acceptance combines them. Keep steps unchecked until
execution supplies evidence. Commit each completed implementation slice independently.

## Risks and review findings

- Tasks 012/013 await human acceptance. Test the bundled CLI; do not imply that this
  task accepts those tasks or makes their interfaces stable.
- Browser tooling may be unavailable. Record missing required browser checks as
  incomplete acceptance. Spoken screen-reader testing and desktop automation access
  are not required; keyboard, layout, and accessibility-tree checks bound this task.
- Port 80 may require privileges. Test its authority rules without binding that port;
  record whether a live port-80 check was possible. Do not require elevated startup.
- Separate reads can disagree; do not merge observations or promise atomic refresh.
  Timeout/shutdown tests must prove that children do not remain running.
- VIEW-D4–D10 and VIEW-D12 now record all eight project choices; navigation reflects those choices.
  Token lifecycle and publication expected-value binding remain deferred, not blockers.
- No blocking design ambiguity was found. Paths, API routes, default port, timeout,
  and numeric transport above are implementation choices within the stable design.
  Review checks document agreement only; they are not runtime acceptance evidence.

## Planning review

Reviewed plan/steps for ambiguity with steps.md read-only. The requested ID remains
available after a failed refresh; the success condition concerns current detail,
not removal of selection on an unrelated error. Reviewed design.md and its linked
sections against task/project decisions, viewer requirements and VIEW-D1–D3, and
the CLI contract/result schemas. No blocking ambiguity or inconsistency remains.
Partial read-only coverage and deferred write obligations are explicit. That planning review supplied no runtime evidence. Current completion and test
evidence are recorded in steps.md and implementation.md.

## Current implementation evidence

The public read adapter, local service, and list/detail UI are implemented.
Real-process and Chromium tests cover exact numeric transport, navigation,
refresh, external changes, retained stale data, read failures, response ordering,
and literal hostile text. Direct HTTP policy and process lifecycle tests pass.

Full regression on 2026-11-16: 315 Python tests passed; 3 Node presentation tests
passed. See implementation.md for commands and environment versions. Separate browser-policy verification covers same-origin and cross-origin GETs
and rejected cross-origin preflights and direct API navigation (14 targeted tests
passed). The browser-generated HTTP matrix is complete; forbidden header variants retain
direct-HTTP coverage. Keyboard and accessibility-tree checks pass. Spoken screen-reader checks are not
required for this task. Process-isolated offline operation passes; literal local-only browser traffic remains unverified. A repository smoke check now captures
Chromium page requests while blocking non-service page traffic; all 13 observed
requests used the local service. Working-tree bytes, Git index bytes/entries, and
HEAD remained unchanged. The preservation check also passes in a disposable
linked worktree, using Git to locate its per-worktree index. This does not capture
browser background traffic. A real Chromium check at
320 CSS pixels covers long identities, titles, definitions, exact revisions,
expanded provenance, traversal, and Back without horizontal page overflow.
Search counts and no-match status now use a persistent live region; real Chromium
DOM checks verify that search updates do not detach it. This does not establish
screen-reader announcements. Real Chromium keyboard input now verifies search, selection, relationship traversal,
Back, refresh, clear-search focus return, and visible focus without DOM clicks.
Chromium accessibility-tree checks expose named regions/controls and three polite,
atomic live statuses with current graph, detail, and count text. This is not spoken
screen-reader evidence. A real Chromium network disconnect also exposes stale-list and retry text in
polite, atomic accessibility-tree statuses. Keyboard Refresh restores the selected
node after reconnection; reconnection alone retains the error. Spoken announcements are outside task acceptance. A deterministic Chromium request barrier verifies
refresh loading and stale-list text in polite, atomic accessibility statuses,
with old detail absent until the real read completes. This does not verify speech. Usage
documentation is available in [viewer/README.md](../../../viewer/README.md).
Project decisions 1–8 are recorded as VIEW-D4–D10 and VIEW-D12;
VIEW-D12 replaces retired VIEW-D11. Their Addresses links remain
unassessed. Working catalog validation and relationship-index checks pass after
the final decision addition. Model navigation and project/task orientation now describe the implemented read-only
prototype and the remaining acceptance limits.
Port-80 rules have parsed-header coverage only. No full viewer conformance is claimed.

## Remaining acceptance access

See [acceptance.md](acceptance.md) for the remaining offline check. Spoken
screen-reader testing is excluded by the user's scope decision; desktop automation
permission and operator speech results are not prerequisites for this task.
The process-isolated environment is verified; browser-wide capture still shows
denied external attempts. Page-level evidence alone is not sufficient. No full VIEW-R11 satisfaction is claimed.

## Next offline verification slice

Try process-scoped OS network isolation before requesting a host network change.
The local macOS sandbox can start a process; loopback needs explicit bind/inbound
permissions. A loopback-only trial reached the browser harness but timed out.
Diagnose browser startup and sandbox requirements, and prove external connections
are denied with a negative control before claiming isolation. A running local
Podman machine is another possible route; browser/runtime compatibility still needs
verification. Neither route has established full offline acceptance. Do not change
host networking or treat a runtime timeout as a human blocker.

## Verified offline isolation route

The repository check passes under a loopback-only outer macOS sandbox, with
external IPv4/IPv6 probes denied by EPERM. Chromium requires its inner sandbox
to be disabled for this test only. See acceptance.md for reproducible invocation
and limits. Final offline evidence review remains open: page capture does not
inspect browser background traffic. No runtime delivery or scope change.

## Browser-wide capture finding

The isolated repository check now flushes Chromium NetLog as well as capturing
page requests. Exploration and preservation pass, but browser background services
attempt external requests. Correlation now shows 10 external attempts ending in ERR_ACCESS_DENIED and 13
local job starts without job errors. Offline operation passes, but literal local-only
request acceptance remains open. The latest combined browser-service trial has two denied Google async requests
and no account-list requests. All 13 page requests remain local and preservation
checks pass. This does not meet literal local-only acceptance. The installed binary associates `/async/folae` with AIM eligibility. Disabling
`kAimServerEligibilityEnabled` alone or with `AimServerEligibilityEnabled` did not
remove the two attempts. Next: inspect the actual feature gate or use a current
unbranded Chromium build; see acceptance.md. No scope change is inferred.


## Repeated capture and connection-event review (2026-11-16)

The isolated snapshot run again passes exploration and preservation: 13 local page
requests, 13 local URL request jobs, and unchanged working-tree bytes, Git index,
and HEAD. Raw NetLog remains outside Git at
`/tmp/systura-chromium-1745788/aim-repeat-final.json`.

Review beyond URL_REQUEST_START_JOB finds external DNS transactions and QUIC pool
jobs for Google, plus non-loopback UDP connection attempts. SOCKET_CONNECT events
for these attempts report -10 (ERR_ACCESS_DENIED). Thus zero external URL jobs does
not establish zero external network attempts. The summary now includes connection and resolver events with source identities,
phases, endpoints, and errors. It does not infer wire traffic from resolver results
or establish local-only acceptance. NetLog
also reports system resolver results, which do not establish fresh external DNS
traffic or its absence. It is not an all-process packet capture.

The QUIC/DNS suppression trial still produces denied external TCP attempts and
IPv6 UDP probes. Trial flags were not retained. Next: trace preconnect sources and
resolver probe configuration gates; see acceptance.md. Full offline acceptance
remains open. No production settings, host networking, or scope changed.


## Preconnect trace evidence (2026-11-16)

Inspection of the retained speculative-transport capture identifies an
`HTTP_STREAM_JOB_CONTROLLER` with `is_preconnect: true` for Google. Resolver
reachability events include both fresh and cached results; local reads also use
this resolver check. This does not identify the browser-level caller or prove
that a cached result causes a new probe.

The acceptance summary now retains HTTP stream events, source dependencies,
preconnect markers, and IPv6 cache/result fields, while excluding raw URLs.
Applied it to the existing capture; no new isolated run is claimed. Upstream
`net/dns/host_resolver_manager.cc` has network-bound and WiFi branches before
probing, not evidence of a usable command-line gate for this snapshot. Do not
change host interfaces to exercise those branches.

The additional `--disable-preconnect` trial does not suppress Google preconnects
or IPv6 probes in snapshot 1745788. Exploration and preservation still pass.
Do not retain this ineffective flag. Next: trace the browser caller and investigate
the installed `net.ipv6_reachability_override_enabled` preference before another
configuration trial. The preference string alone does not establish its behavior
or a supported setting. Offline acceptance remains open; no runtime or scope change.


## IPv6 configuration finding

The upstream source trace in [acceptance.md](acceptance.md) rules out an ordinary
Local State override trial: only managed preference values override the feature,
and the traced feature controls AAAA filtering, not probe execution. No profile,
policy, runtime, or acceptance rule changed. Next: identify the snapshot-matched
probe gate and browser preconnect caller. Full offline acceptance remains open.


## Snapshot source identity

Official snapshot metadata now binds build 1745788 to commit
`122d07be4a4546c1d26c8071680f50b914c814d9`. Its resolver probes before local
resolution, including LOCAL_ONLY requests. The network-handle, WiFi-option,
and cache branches are verified in matching source, not inferred from main.
See acceptance.md. Next: trace resolver-option construction and the browser
preconnect caller; no supported suppression switch or new acceptance is claimed.


## Resolver-option construction result

Snapshot-matched network-service construction leaves `check_ipv6_on_wifi` at its
default true value; the traced path exposes no preference or switch for it. See
[acceptance.md](acceptance.md) for source paths and limits. No configuration trial
is justified by this option alone. Next: trace the browser preconnect caller and
assess supported ways to avoid remaining probes. Offline acceptance stays open;
no runtime, host-network, or scope change.


## Predictor gate follow-up

An isolated snapshot trial with `net.network_prediction_options = 2` in the
disposable profile passes exploration and preservation. All 13 URL jobs are local;
no preconnect marker appears, but two external IPv6 UDP probes are denied with -10.
See acceptance.md for reproduction and limits. A second isolated run confirms the same result: no true preconnect markers and
two denied external IPv6 UDP probes. Next: assess probe avoidance separately. No normal viewer or host setting changed;
full offline acceptance remains open.


## Resolver operation boundary

Snapshot-matched source identifies the remaining reachability operation as a
UDP ConnectAsync followed by a local-address check, with no send in those probe
functions. This does not establish packet transmission or its absence in lower
layers. The initial IPv6 probe precedes numeric-address/local resolution; the
later NAT64 gate does not suppress it. See acceptance.md. Next: inspect the socket
implementation and remaining supported gates. Offline acceptance stays open;
no runtime, host setting, or acceptance rule changed.

Offline evidence limit: the snapshot's macOS UDP probe reaches OS `connect`
without a datagram-send call. This does not establish zero external traffic or
change the local-only acceptance rule. Supported probe avoidance remains open;
see [acceptance.md](acceptance.md).


Socket evidence reporting groups connection and transfer events by source type and
ID, without payloads or inferred dependency destinations. It retains original event
times without numeric conversion; missing times remain null. Times support ordering
within a capture, not wall-clock or causal claims. Request jobs also retain exact
begin/end times; absent times are null, and unmatched end events cannot replace
a matched end time. Request-job summaries
omit initiators as well as URL paths and queries. In the retained capture,
all 37 transfer events share sources with loopback TCP connections; the two denied
external UDP sources have no transfer events. This is not all-process wire evidence.
Probe avoidance and final offline acceptance remain open.

The request-job evidence summary preserves the first matched end outcome; an
unmatched repeated end cannot turn a recorded error into completion. This is
defensive capture handling, not new offline evidence. Probe avoidance and final
offline acceptance remain open.

Request-job summaries now include `source_type` beside `source_id`, so manual
correlation with connection events retains the full source identity. This adds
evidence metadata only; offline acceptance and probe avoidance remain open.

Connection-summary source and dependency objects retain only type and ID.
Additional source metadata is excluded from the acceptance report. This preserves
correlation without copying arbitrary metadata; it supplies no new offline evidence.

Request-job summaries retain the explicit URL port (null when omitted), so
reviewers can distinguish different loopback services. Host/port evidence does
not by itself establish same-origin or local-only acceptance. No new capture
or acceptance result is claimed.


Host-mapping source review rules out a mapping-only probe fix: usable rewritten
and unmatched destinations still reach the underlying resolver; early failure
would also prevent viewer reads. See acceptance.md. No configuration or scope
changed. Other supported resolver paths/gates and final offline review remain open.


The disabled-prediction acceptance profile is now reproducible with checked-in
tooling (`CHROME_DISABLE_PREDICTION=1` and `CHROME_BINARY`); see acceptance.md.
A fresh isolated run preserves files/index/HEAD and has 13 local URL jobs, no
preconnect markers, and two denied external IPv6 probes. Probe avoidance and
final offline acceptance remain open; normal viewer behavior is unchanged.


Snapshot-matched Apple network-notifier source does not support network handles,
so the resolver's non-default target-network bypass is not a supported macOS
configuration on the traced path. See acceptance.md. No new capture or scope
change; remaining supported resolver paths and final offline review stay open.


Snapshot-matched service-endpoint requests also run the IPv6 reachability check
before numeric-address initialization and local/cache resolution. Switching to
that request API does not supply a probe bypass. See acceptance.md for the bounded
source finding. No new capture or acceptance claim; supported probe avoidance
and final offline review remain open.


The acceptance report includes total event count, observed known event names/counts,
and unknown event-type counts. Review the inventory before relying on filtered
connection evidence: known types can also be excluded by that filter. Empty unknown
types do not establish complete network capture. Offline acceptance remains open.


Retained-capture inventory review accounts for 1,202 mapped events. The omitted
proxy results are DIRECT; the two socket-open events correlate with the known
denied IPv6 probes, not additional sockets. See acceptance.md. This supplies no
new isolation or all-process capture evidence. Supported probe avoidance and
final offline acceptance remain open; no design or runtime change is required.


Snapshot probe-cache review excludes cache warming as full-startup evidence:
the initial null timestamp requires a probe, and cached results expire after
1,000 ms. The exposed seed method is test-only, not a supported profile setting.
See acceptance.md. No runtime or scope change; offline acceptance stays open.


Snapshot custom-DNS resolver construction retains the default reachability options;
its disabled cache is not a reachability-probe bypass. See acceptance.md for the
bounded source trace. No new capture, runtime change, or acceptance claim follows.
Supported probe avoidance and final offline review remain open.


Connection-only captures now produce an empty request-job list rather than a
missing-event-type error. Connection evidence and coverage remain available; an
empty request list is not a local-only acceptance verdict. Offline acceptance
and supported probe avoidance remain open.


Request jobs with omitted URL parameters remain in acceptance summaries with
unknown host/port and an empty scheme. Their matched outcomes remain visible;
unknown authority must not be counted as local traffic. No offline acceptance
claim follows from this report handling.


Malformed request URL authorities now remain as unknown-authority jobs rather
than aborting the evidence summary. Matched errors remain visible; parser error
text is excluded because it can contain private URL data. This is defensive
report handling, not new capture evidence or offline acceptance.


The snapshot public network-service switch list has no IPv6 probe-disable control;
address-space overrides classify endpoints rather than disable probes. See
[acceptance.md](acceptance.md). Next inspect browser/embedder configuration consumers;
this bounded finding does not exclude all browser switches. No new capture or
acceptance claim; offline items remain open.


Browser/embedder resolver configuration inspection found DNS-mode and Happy
Eyeballs inputs, but no direct probe-disable input on the traced calls. See
[acceptance.md](acceptance.md). Network-service consumption sets DNS overrides and the Happy Eyeballs boolean;
its setter does not change probe state, and the probe does not consult it. Downstream inspection shows V3 uses service-endpoint requests; the legacy/V2
routes use regular or service-endpoint requests. Both entry paths perform the
reachability check before local resolution, so this routing choice supplies no
probe bypass on the inspected paths. See acceptance.md. Next assess remaining
supported gates or an alternative isolated browser environment. No new capture
or acceptance claim; offline acceptance remains open.


A disposable Podman network-none feasibility check now passes loopback TCP and
rejects external IPv4/IPv6 connections with ENETUNREACH. The available Playwright
image contains Chromium 116, so it cannot meet the current-browser baseline.
See [acceptance.md](acceptance.md). Next: prepare a current compatible Linux browser
before isolated repository exploration. No viewer capture or acceptance is claimed;
normal runtime, host networking, and the local-only rule remain unchanged.
