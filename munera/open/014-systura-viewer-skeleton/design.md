# Systura viewer skeleton

## Intent

The Systura viewer has a product model but no executable application. Provide a
small, read-only application that lets a developer inspect real model data through
the public CLI. Success means local startup, proposition selection, definition
inspection, relationship traversal, and refresh work without changing model data.
This is a prototype foundation, not the complete viewer.

## Context and constraints

Enclosing purposes and qualities from the
[viewer model](../../../systura/systura-viewer/INDEX.md):

1. VIEW-R1–R3: proposition and relationship exploration.
2. VIEW-R4/R5/R12: provenance and honest observation/error reporting.
3. VIEW-R9/R11: stable identity and accessibility.
4. VIEW-R13/R14/R20: safe, offline, local prototype use.
5. VIEW-R15–R19: public CLI integration, repository authority, refresh, compatibility.
6. VIEW-D1: browser/local-service delivery. VIEW-D2/D3 constrain deferred writes.

Coverage is partial, not complete satisfaction.
The [CLI contract](../../../systura/systura/revision-tooling.md) supplies reads;
tasks 012/013 await human acceptance. EventStorming is a separate product.

## Selected scope and design

### Delivery and ownership

Use a Python 3.10+ standard-library HTTP service and plain HTML, CSS, and JavaScript.
Serve assets and a small JSON read API from one loopback origin. Require no frontend
build, hosted assets, database, or runtime package installation. Git and the local
CLI are prerequisites. Initially support current desktop Chromium; record the exact
browser and Python versions used for acceptance. Narrow layouts remain usable.

One foreground process serves one explicitly selected, canonical worktree root.
Startup accepts the root and an optional loopback port, prints the URL, and fails
clearly on invalid configuration or port conflict. Bind only to 127.0.0.1; provide
no remote-binding option. Stop with Ctrl-C and terminate active child operations.
Changing repositories requires restart; the browser cannot supply a root or command.

The browser owns disposable selection, search, and loaded results. The service owns
request validation and bounded CLI execution. The CLI owns model interpretation;
the repository and Git remain authoritative. Do not parse model files or indexes,
import private CLI modules, or persist viewer state.

### Public read boundary

Support only `graph --state working` and `node ID --content --state working`, invoked
through `scripts/systura_review.py` with explicit `--root`. Use the CLI bundled with
the same checkout as the viewer; target its documented `systura/1` output contract.
Do not promise compatibility based on the format marker alone: validate the required
fields and cover this command/output subset with contract tests. Preserve revision
and pin values exactly, including numbers beyond JavaScript's safe integer range.

Use argument arrays, never shell interpolation. Validate IDs and allow only fixed
read operations. Bound child execution time and report timeout without automatic
retry. Preserve CLI diagnostics, including `writer-busy` and recovery-required errors;
do not recover or repair automatically. CLI reads may create their documented
Git-metadata lock file, but must not change model files, staging, or commits.

### Exploration and observations

[Exploration and observations](design/exploration-and-observations.md) defines the
list/detail interface, relationship ownership, endpoint traversal, refresh, and
failure states. It is part of this design.

### Local safety

Serve only packaged assets and fixed read routes, never arbitrary repository paths.
Apply the [HTTP request policy](design/http-request-policy.md), part of this design,
before API dispatch. It defines Host/port checks, Origin handling, and the required
browser fetch metadata. Enable no cross-origin access. Reject mutation methods/routes
independently of UI controls. Model text must not execute scripts or cause external
requests. No request-token mechanism is needed
for this read-only slice; VIEW-D3 token delivery and enforcement remain prerequisites
for a later write task, not satisfied obligations.

## Alternatives and exclusions

[Task decisions](task-decisions.md) enumerate scope, sequence, and acceptance choices.
[Project decisions](project-decisions.md) enumerate product choices for Systura handoff.
Task limits are not permanent product decisions.

Defer spatial graph layout, entity/type/lifecycle filters, snapshot import, history,
freshness reports, review judgments, pin writes, editing, Git operations, automatic
watching, persistent preferences, and performance guarantees. Expected-value binding
for publication and write-token lifecycle are separate follow-up work. Do not change
protocol requirements or claim that these deferred product obligations are complete.

## Acceptance

- Reconcile [project decisions](project-decisions.md) with implementation and record
  their Systura IDs/paths under its completion handoff rules.
- Start and stop through documented commands; inspect this repository offline.
- Real CLI/process tests cover graph and detail reads in a temporary Git repository,
  including isolated/retired nodes, distinct edge kinds, pins, and pending content.
- Browser checks cover search, traversal, Back, refresh after external edits, removed
  selection, narrow layout, keyboard-only use, and accessibility-tree status checks.
  Change an edge or pin between graph and node reads: detail uses only node data
  and provenance. Add an endpoint after graph load: traversal and Back can read it
  without changing list counts. Remove it before traversal: show `unknown-id`, not
  unrelated content. Refresh also reads a selected ID absent from the new graph.
- Tests cover empty/no-match states, missing CLI, incompatible output, busy/recovery
  errors, timeout, disconnection, stale retained data, and out-of-order responses.
- Safety checks cover hostile text, path/command injection, cross-origin requests,
  loopback binding, rejected writes, and exact large revision/pin display. Execute
  the HTTP request-policy matrix, including normal Chromium GET reads without
  Origin, and verify rejected requests do not start a CLI operation.
- Model files, index, and HEAD remain unchanged; network inspection shows only local
  requests. Existing CLI tests pass. Usage documents prototype limits and test evidence.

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
