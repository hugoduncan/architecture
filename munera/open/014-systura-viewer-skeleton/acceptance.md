# Remaining acceptance

The application is implemented. Full offline inspection remains open.

## Accessibility scope

The user removed spoken screen-reader testing from task acceptance. Do not request
operator speech results or desktop automation permission for this task. Existing
keyboard, visible-focus, narrow-layout, named-control, and accessibility-tree status
checks provide the required bounded evidence. They do not prove spoken announcements
or full VIEW-R11 satisfaction. This is a scope change, not a passed speech test.

## Full offline operation

Perform this check in an approved environment with external networking disabled
while loopback remains available. Do not disconnect a remote session or change the
host network configuration without the operator's approval.

1. Record how external networking is disabled and the scope of network capture,
   including whether browser background traffic is visible.
2. From the repository root, run:
   `PYTHONDONTWRITEBYTECODE=1 PYTHONPATH=. python3 viewer/tests/repository_offline.py`.
3. Confirm selection, traversal, Back, and refresh pass and the script reports
   unchanged working-tree files, Git index, and HEAD.
4. Review captured activity for nonlocal requests. Record results and capture scope;
   do not substitute the script's page-level blocking for OS isolation.
5. Restore any operator-managed network configuration and record completion.

Existing evidence covers 13 local page requests and repository preservation in
both main and linked worktrees. It does not establish this full offline check.

## Process-isolation evidence (2026-11-16)

The repository check now accepts `CHROMIUM` as a browser executable override.
`viewer/tests/offline-macos.sb` denies network operations except loopback and Unix
sockets. Launching the entire Python harness under this policy also confines its
Node, browser, and CLI children. IPv4 and IPv6 documentation-address TCP probes
both returned OS `EPERM`, not a timeout. Loopback reads succeeded.

Chromium's inner sandbox cannot initialize under this outer macOS sandbox. For
this isolated acceptance run only, a temporary executable wrapper launched Chrome
with `--no-sandbox`. This is not a recommended normal viewer launch option. The
outer OS policy remained active; no host network settings changed. Command:

```sh
PYTHONDONTWRITEBYTECODE=1 PYTHONPATH=. CHROMIUM=/path/to/temporary-wrapper \
  sandbox-exec -f viewer/tests/offline-macos.sb python3 viewer/tests/repository_offline.py
```

The check passed: 13 local page requests, selection of VIEW-R1, traversal to
VIEW-R10, Back, refresh, and unchanged working-tree bytes, Git index, and HEAD.
The normal browser invocation also passed after the isolated run. Background
browser requests are not included in the page capture. Final acceptance must
review this capture limit; this pass does not claim background-traffic inspection.

## Browser-wide network evidence

The opt-in check accepts `CHROME_NET_LOG=/absolute/path/outside/repository.json`.
It closes Chromium through `Browser.close` and waits for process exit so NetLog
is complete. Use a fresh output path; logs can contain request metadata and must
not be committed without review. This captures Chromium network-service events,
including background requests, but is not an all-process packet capture.

The isolated run on 2026-11-16 passed exploration and preservation with 13 local
page requests. Browser-wide NetLog also recorded external request attempts to
Google time, accounts, updates, autofill, and other browser services despite
`--disable-background-networking`. Thus the stronger claim that all browser
requests are local is not established. No host networking was changed.

Next: correlate external request sources with their completion/error events and
separate viewer requests from browser services. Record whether the existing
acceptance wording is met; do not silently exclude background attempts or equate
an attempted request with a successful external connection. OS isolation remains
separate evidence. This follow-up can proceed without human intervention.

## Correlated offline outcomes (2026-11-16)

A fresh isolated run passed exploration and preservation with 13 local page
requests. `viewer/tests/netlog_summary.py` correlates URL_REQUEST_START_JOB begin
and end events by source type/ID, without printing paths, queries, or headers.
Run it with `python3 viewer/tests/netlog_summary.py /path/to/netlog.json`.
Job-start completion alone is not proof of response delivery; the browser harness
supplies the separate application success evidence.

The fresh capture contains 13 local job starts completed without a job error and
10 external job attempts, all ending with -10 (`ERR_ACCESS_DENIED`, as named by
the capture constants). External attempts comprise time (1), accounts (2), Google
async (1), gstatic keys (1), updates (2), and autofill (3). All have `not an origin`
as initiator. Autofill attempts use the local page's network-isolation key; do not
claim they are unrelated to page use. These results establish denied attempts,
not absence of external attempts. Raw logs remain outside Git.

The literal local-only-request acceptance is not met by this browser configuration.
Offline functionality and OS denial pass, but the acceptance item stays unchecked.
Next: test browser configuration that disables these background services and repeat
capture, without changing normal viewer behavior or weakening the acceptance rule.
If that cannot meet the rule, request a scope decision with the measured evidence.

## Background-service suppression trial (2026-11-16)

`viewer/tests/offline-chromium-macos.sh` preserves the exact experimental browser
flags. Use its absolute path as CHROMIUM with the sandbox command above and a fresh
CHROME_NET_LOG outside the repository. This wrapper is for isolated acceptance
only: it disables the inner Chromium sandbox and must not replace normal startup.

The real repository check passed with 13 local page requests and unchanged files,
Git index, and HEAD. Browser-wide capture has 13 local job starts without errors
and five external attempts, all ERR_ACCESS_DENIED: time (1), accounts (2), Google
async (1), and gstatic keys (1). Update and autofill attempts from the prior capture
are absent in this run. These observations do not guarantee permanent suppression.
No host network settings or production browser defaults changed.

Next: inspect the remaining service triggers and test targeted configuration.
Literal local-only acceptance remains open; the five denied attempts are not local
requests. Raw NetLog remains outside Git. This trial needs no human decision yet.

## Targeted suppression trial (2026-11-16)

The acceptance wrapper now also uses `--test-type` and disables the network-time,
hash-prefix real-time lookup, and search preconnect/prewarm feature candidates.
The installed binary exposes `kNetworkTimeServiceQuerying`; both that spelling and
`NetworkTimeServiceQuerying` were supplied. This combined trial does not establish
which flags are effective individually. Production browser settings are unchanged.

The isolated repository check again passed with 13 local page requests and unchanged
files, Git index, and HEAD. NetLog shows three external attempts, all ending in
ERR_ACCESS_DENIED: accounts.google.com `/ListAccounts` twice and www.google.com
`/async/folae` once. Time and gstatic key requests are absent in this capture.
No query values or raw logs are stored in Git. These are denied attempts, not local
requests; full acceptance remains open. Next: inspect account-list and async
service configuration without redirecting their requests to the viewer or changing
host network settings. No human decision is required for that investigation.

## Account-list suppression trial (2026-11-16)

The installed Chromium binary exposes `SkipListAccountsWithoutGaiaCookies`. The
acceptance wrapper now enables it and disables additional zero-suggest and search
prefetch candidates. This combined trial does not establish individual flag effects.
The real isolated check passes with 13 local page requests and unchanged working-tree
bytes, Git index, and HEAD. Browser-wide NetLog contains two external attempts, both
www.google.com `/async/folae`, ending in ERR_ACCESS_DENIED. Account-list attempts
are absent in this capture. Raw request metadata remains outside Git.

The extra async attempt shows that attempt counts can vary; this is not proof of
stable suppression. Next: investigate the async service trigger. No requests were
redirected, no host network settings changed, and no production defaults changed.
Literal local-only acceptance remains open.


## AIM eligibility trial (2026-11-16)

Installed Chrome framework strings associate `/async/folae` with AIM eligibility
and expose `kAimServerEligibilityEnabled`. Two isolated captures tested disabling
that name, then both that name and `AimServerEligibilityEnabled`. Both passed
repository exploration and preservation with 13 local page requests, but each
still contained two external Google requests ending in ERR_ACCESS_DENIED. These
flags were removed because neither trial established suppression. Binary strings
identify a candidate service, not its effective runtime feature gate.

Next: inspect the feature gate or test a current unbranded Chromium build. No
production or host-network settings changed. Local-only acceptance remains open;
raw captures remain outside Git.


## AIM startup-gate trial (2026-11-16)

Inspected upstream `components/omnibox/browser/aim_eligibility_service.cc` from
Chromium main. Its constructor checks `kAimEnabled` and separately schedules
requests with `kAimServerRequestOnStartupEnabled`; identity changes have another
gate. This source is an investigation aid, not proof of the installed build's code.
The installed framework contains all three feature-name strings.

A combined isolated trial disabled `kAimEnabled`,
`kAimServerRequestOnStartupEnabled`, and `kAimServerRequestOnIdentityChangeEnabled`.
Exploration and preservation passed with 13 local page requests. NetLog still
contained two external Google attempts, both ERR_ACCESS_DENIED. The ineffective
trial flags were removed. No host settings or production defaults changed.
Next: evaluate current unbranded Chromium rather than infer effective gates from
strings. Full local-only acceptance remains open; raw capture stays outside Git.


## Unbranded Chromium evaluation (2026-11-16)

Downloaded the official Mac_Arm snapshot 1745788 from
`https://storage.googleapis.com/chromium-browser-snapshots/` into temporary storage.
The executable reports Chromium 160.0.8167.0. Neither isolated trial completed:
the existing suppression wrapper and a minimal `--no-sandbox` wrapper both reached
the harness timeout. The latter capture includes local asset requests and denied
external browser-service attempts; the former contains an unfinished external job.
These failed runs establish neither exploration nor repository-preservation acceptance.
Unbranded Chromium is not sufficient by itself to remove external attempts.

No browser was installed into Applications, no host network settings changed, and
no production flags changed. Next: diagnose the snapshot's stalled browser read
with command-stage/error reporting before further suppression trials. Keep offline
acceptance open; a runtime timeout is not a human blocker. Raw logs and the downloaded
browser remain outside Git under `/tmp/systura-chromium-1745788`.


## Diagnostic unbranded run (2026-11-16)

The acceptance harness now reports command stages, pending protocol methods on
timeout, navigation errors, page network failures, and browser stderr. Repeating
the isolated minimal-wrapper run with snapshot 1745788 passed all navigation and
preservation checks: 13 local page requests and unchanged files/index/HEAD. The
earlier timeout did not recur; this is not evidence that its cause is fixed.
Browser stderr reports denied sandbox extensions, display-link errors, and failed
Keychain access. Do not infer which message caused the earlier timeout.

NetLog contains 11 denied external attempts (all -10): clients2 (1), Google (2),
updates (4), and autofill (4). Raw capture is outside Git at
`/tmp/systura-chromium-1745788/diagnostic.json`. Next: repeat with the suppression
wrapper and check reproducibility. Literal local-only acceptance remains open.


## Repeated unbranded suppression runs (2026-11-16)

Two isolated runs of snapshot 1745788 with the existing suppression flags pass
selection, traversal, Back, refresh, and file/index/HEAD preservation. Each records
13 local page requests and two external www.google.com job attempts, both denied
with ERR_ACCESS_DENIED (-10). Neither run times out. This does not identify or fix
the earlier timeout cause, and it does not meet literal local-only acceptance.

Raw logs remain outside Git as `suppression-repeat.json` and
`suppression-repeat-2.json` under `/tmp/systura-chromium-1745788`. The wrapper
`run.sh` in that directory uses the committed suppression flags with only the
browser executable changed to the snapshot. No host network settings changed.
Next: inspect snapshot-specific AIM configuration rather than assume Chrome and
the snapshot use identical feature gates.


## Snapshot AIM suppression result (2026-11-16)

Snapshot 1745788 contains the AIM startup, identity-change, and eligibility feature
strings. A combined trial disables both k-prefixed and unprefixed forms of
AimEnabled, AimServerRequestOnStartupEnabled, AimServerRequestOnIdentityChangeEnabled,
and AimServerEligibilityEnabled, in addition to the existing suppression flags.
The acceptance-only wrapper now retains this combination. Individual flag effects
are not established; upstream main source is not proof of this snapshot's gates.

The isolated run passes exploration and preservation. Page capture contains 13
local requests; the complete NetLog summary contains 13 local request jobs, all
without job errors, and no external request jobs. No requests were redirected.
Raw evidence stays outside Git at `/tmp/systura-chromium-1745788/aim-trial.json`;
`aim-trial.sh` uses the snapshot executable with the committed flag combination.
No production defaults or host network settings changed. Repeat this result and
review capture limits before completing offline acceptance. NetLog request jobs
are not an all-process packet capture.


## Repeated capture and connection-event review (2026-11-16)

The isolated snapshot run again passes exploration and preservation: 13 local page
requests, 13 local URL request jobs, and unchanged working-tree bytes, Git index,
and HEAD. Raw NetLog remains outside Git at
`/tmp/systura-chromium-1745788/aim-repeat-final.json`.

Review beyond URL_REQUEST_START_JOB finds external DNS transactions and QUIC pool
jobs for Google, plus non-loopback UDP connection attempts. SOCKET_CONNECT events
for these attempts report -10 (ERR_ACCESS_DENIED). Thus zero external URL jobs does
not establish zero external network attempts. The existing summary deliberately
covers request jobs only; do not use it alone for local-only acceptance. NetLog
also reports system resolver results, which do not establish fresh external DNS
traffic or its absence. It is not an all-process packet capture.

Next: extend acceptance inspection to connection and resolver events, then test
suppression of speculative QUIC/DNS activity. Keep full offline acceptance open;
no production settings, host networking, or acceptance scope changed.


## Connection and resolver summary

The NetLog command now emits `request_jobs` and `network_events`. The latter
includes CONNECT, RESOLVER, DNS, and QUIC events with source identities, phases,
and selected endpoint/error fields. It omits headers, query fields, and resolver
aliases. Endpoint names can still be sensitive; keep output outside Git. Events
without endpoint fields remain visible for source-based inspection. This is not
a complete packet capture, and resolver results do not prove fresh DNS traffic.

Applied this report to the retained `aim-repeat-final.json` capture; it exposes
the previously identified connection/resolver evidence. No new isolated browser
run is claimed. Next: test speculative QUIC/DNS suppression and capture again.


## Speculative transport suppression trial (2026-11-16)

Added `--disable-quic --dns-prefetch-disable` to a temporary copy of the snapshot
AIM wrapper, under the same outer sandbox. Exploration and preservation pass with
13 local page requests. NetLog still records non-loopback TCP attempts ending in
ERR_ACCESS_DENIED and IPv6 UDP probes ending in the same error. These flags do not
establish local-only traffic; they were not retained in the committed wrapper.
Raw capture and trial wrapper remain outside Git at
`/tmp/systura-chromium-1745788/speculation-trial.json` and `speculation-trial.sh`.
No host network settings or production behavior changed.

Next: trace the remaining preconnect sources and resolver IPv6 probes to their
configuration gates. Do not equate transport suppression with suppression of the
request trigger. Full offline acceptance remains open.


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

Next: identify the browser caller that schedules the preconnect and a supported
resolver configuration, then repeat isolated capture. Offline acceptance remains
open; no runtime or scope change.


## Preconnect switch trial (2026-11-16)

A temporary snapshot wrapper adds only `--disable-preconnect` to the AIM wrapper.
The isolated repository check passes with 13 local page requests and unchanged
working-tree bytes, Git index bytes/entries, and HEAD. NetLog still contains Google
preconnect controllers, denied external QUIC connections, and denied IPv6 UDP
reachability probes. This switch does not meet acceptance and was not retained.
Raw evidence and the wrapper remain outside Git at
`/tmp/systura-chromium-1745788/preconnect-trial.json` and `preconnect-trial.sh`.

Binary inspection also finds `net.ipv6_reachability_override_enabled`. This is a
configuration lead, not proof of its semantics or a safe supported setting. Trace
its registration and consumer, and the browser preconnect caller, before another
trial. No host interfaces, normal viewer behavior, or acceptance rules changed.


## IPv6 override source trace (2026-11-16)

Chromium upstream commit `b914f02d4e2482d125778c774d6788064c074e3b`
provides a bounded result, not proof of the installed snapshot's exact source:

- `chrome/browser/net/system_network_context_manager.cc` registers the boolean
  preference with default false. `UpdateIPv6ReachabilityOverrideEnabled` uses its
  value only when managed; otherwise it uses `kEnableIPv6ReachabilityOverride`.
  A disposable ordinary Local State preference is therefore not a supported gate
  in this source. No managed policy or host preference was changed.
- `services/network/network_service.cc` passes the value to the resolver manager.
  In `net/dns/host_resolver_manager.cc`, the override prevents removal of AAAA
  queries after a failed probe. It does not bypass `StartIPv6ReachabilityCheck`.
- `net/dns/host_resolver_manager_request_impl.cc` calls that probe from
  `DoIPv6Reachability`, before `DoGetParameters`. The traced override is not a
  probe-disable setting. No speculative preference trial or new isolation run
  is claimed.

Source files can be retrieved from
`https://raw.githubusercontent.com/chromium/chromium/b914f02d4e2482d125778c774d6788064c074e3b/`
plus the paths above. Next: identify the snapshot-matched probe call gate and the
browser preconnect caller. Offline acceptance remains open; normal viewer behavior
and task scope are unchanged.


## Snapshot-matched resolver trace (2026-11-16)

The official snapshot metadata at
`https://storage.googleapis.com/chromium-browser-snapshots/Mac_Arm/1745788/REVISIONS`
maps build 1745788 to commit `122d07be4a4546c1d26c8071680f50b914c814d9`.
Read `net/dns/host_resolver_manager_request_impl.cc` and
`net/dns/host_resolver_manager.cc` at that commit, rather than current main.
`DoIPv6Reachability` calls the probe for both LOCAL_ONLY and ordinary sources,
before parameter initialization and local resolution. LOCAL_ONLY is not a
probe-disable gate. `StartIPv6ReachabilityCheck` skips probing for a non-default
network handle or for WiFi when `check_ipv6_on_wifi` is false; otherwise it uses
an in-flight or cached result, or starts a probe. The constructor obtains the WiFi
setting from resolver options. These branches do not establish an exposed browser
switch. No host interface or profile was changed and no new capture is claimed.

Next: trace creation of those resolver options at this exact commit and identify
the separate browser preconnect caller. Do not try LOCAL_ONLY or the AAAA override
as probe suppression. Offline acceptance remains open.


## Snapshot resolver-option construction (2026-11-16)

At snapshot commit `122d07be4a4546c1d26c8071680f50b914c814d9`,
`net/dns/host_resolver.h` initializes `ManagerOptions::check_ipv6_on_wifi`
to true (line 368). Its constructor in `host_resolver.cc` is defaulted.
`services/network/network_service.cc` constructs these options and changes only
`insecure_dns_mode` before constructing the shared resolver manager (lines 510–514).
`host_resolver_manager.cc` copies the WiFi option directly (line 455); its
probe-skip branch requires false and a WiFi request (lines 1600–1603).
Thus this network-service construction path leaves WiFi probing enabled. It
provides no browser preference or command-line binding for that option. This is
a bounded source result, not proof that every possible browser path lacks a gate.

Sources are reproducible from the raw GitHub commit URL recorded above plus these
paths. No profile, host interface, or production setting changed; no new isolated
capture is claimed. Next: trace the browser preconnect caller and assess whether
a supported configuration can avoid the remaining probes without modifying the
browser. Full offline acceptance remains open.


## Predictor preference gate (2026-11-16)

At snapshot commit `122d07be4a4546c1d26c8071680f50b914c814d9`,
`chrome/browser/predictors/loading_predictor.cc` routes `IsPreconnectEnabled`
to `IsPreconnectAllowed`. In `loading_predictor_config.cc`, that function checks
`prefetch::IsSomePreloadingEnabled` against `kEligible`.
`chrome/browser/preloading/preloading_prefs.cc` maps the profile preference
`net.network_prediction_options` to preloading state; value 2 is `kDisabled`
in `preloading_prefs.h`. `chrome/browser/prefetch/pref_names.cc` supplies the
preference key. Unlike the IPv6 override, this is an ordinary user setting.
Sources use the pinned raw GitHub URL above.

This establishes a supported gate for LoadingPredictor, not the identity of the
observed Google preconnect caller or a global network-disable setting. A next
trial can set this value in the disposable browser profile before launch, then
repeat isolated capture. Do not change the user's browser profile. Resolver
reachability probes can still occur for local reads; this gate does not promise
to suppress them. No new capture or offline acceptance is claimed in this slice.


## Disabled prediction trial (2026-11-16)

Before starting snapshot 1745788, a temporary wrapper extracts `--user-data-dir`
from its arguments and creates `Default/Preferences` in that disposable directory:

```json
{"net":{"network_prediction_options":2}}
```

It then executes the existing snapshot AIM-suppression wrapper with unchanged
arguments. The harness creates and deletes this profile; no user profile changes.
Run with the documented outer sandbox and CHROMIUM override, with CHROME_NET_LOG
set to `/tmp/systura-chromium-1745788/prediction-trial.json`. The temporary wrapper
is `/tmp/systura-chromium-1745788/prediction-trial.sh`; raw logs stay outside Git.

Exploration and preservation pass with 13 local page requests and 13 local URL
jobs. Connection inspection finds no `is_preconnect` marker. Two UDP connections
to `[2001:4860:4860::8888]:443` end with -10 (ERR_ACCESS_DENIED), with matching
SOCKET_CONNECT evidence. This single run does not establish repeatability or
identify the original preconnect caller. Resolver probes remain external attempts;
full offline acceptance is not complete. Next: repeat the configuration and assess
probe avoidance separately. No host network or production setting changed.


## Disabled prediction repeat (2026-11-16)

Repeated the same disposable-profile configuration under `offline-macos.sb`, with
CHROMIUM set to the prediction wrapper above and CHROME_NET_LOG set to
`/tmp/systura-chromium-1745788/prediction-repeat.json`. Exploration and preservation
pass again: 13 local page requests and URL jobs, unchanged working-tree bytes,
Git index bytes/entries, and HEAD. All HTTP stream controller preconnect fields
are false. Two UDP probes to `[2001:4860:4860::8888]:443` still have matching
SOCKET_CONNECT errors -10. The report is reproducible with
`python3 viewer/tests/netlog_summary.py` followed by the capture path.

This confirms the prior result in a second run, not universal suppression or
all-process capture. Next: assess supported probe avoidance independently of
network prediction. Offline acceptance remains open; normal viewer behavior,
host networking, and the acceptance scope are unchanged.


## Resolver probe operation boundary (2026-11-16)

At snapshot commit `122d07be4a4546c1d26c8071680f50b914c814d9`,
`net/dns/host_resolver_manager.cc`, `StartGloballyReachableCheck`, creates a
DatagramClientSocket and calls ConnectAsync. `FinishGloballyReachableCheck`
checks the result and local address. These functions contain no datagram send.
This is a socket connection attempt, not evidence that a DNS query or UDP packet
was sent. The captured -10 failures remain external attempts under the current
acceptance rule; this finding does not make them local requests.

`host_resolver_manager_request_impl.cc` also places the IPv6 check before
InitializeJobKeyAndIPAddress and local resolution. Selecting a numeric loopback
URL therefore does not bypass this request path's probe. Disabling NAT64 would
only affect the later, separate IPv4-literal check, not this initial IPv6 check.
Do not add an unverified NAT64 suppression flag on that basis.

No new capture or global configuration conclusion is claimed. Next: trace the
snapshot's DatagramClientSocket implementation to distinguish OS route checks
from packet transmission, and assess remaining supported probe gates. A change
to the literal acceptance rule requires a user decision, not a source inference.


## macOS datagram socket boundary (2026-11-16)

At snapshot commit `122d07be4a4546c1d26c8071680f50b914c814d9`,
`net/socket/udp_socket.h` selects UDPSocketPosix on POSIX systems, including macOS.
`udp_client_socket.cc` implements ConnectAsync by calling Connect synchronously.
Connect opens the socket and calls its Connect method; `udp_socket_posix.cc`
then calls InternalConnect, which invokes the OS `connect` system call and maps
its error. This path does not call Write, SendTo, or InternalSendTo. Datagram
transmission is a separate path through InternalSendTo and SendtoAndDetectBogusReturnValue.
Sources are available under the pinned raw GitHub URL used above.

This confirms that the observed UDP_CONNECT/SOCKET_CONNECT pair does not itself
prove a transmitted datagram. It does not prove the absence of lower-layer OS
traffic, establish a supported probe-disable setting, or satisfy the literal
local-only rule. The existing denied external attempts remain in the evidence.
No new isolated run is claimed. Next: assess supported resolver-probe avoidance;
if no safe configuration can meet the rule, obtain a user decision rather than
reclassifying these external attempts as local requests.


## Socket transfer reporting (2026-11-16)

The NetLog summary now includes BYTES_SENT and BYTES_RECEIVED events and
byte_count, with source identities but no payload bytes. Applied to the retained
`prediction-repeat.json`, it reports 13 SOCKET_BYTES_SENT and 24
SOCKET_BYTES_RECEIVED events. No UDP transfer event appears in that capture.
These counts alone do not identify destinations, prove wire delivery, or establish
absence of OS traffic. Next: correlate sources and continue supported probe
avoidance investigation. No new isolated run or acceptance result is claimed.


## Transfer-source correlation (2026-11-16)

The report now includes `transfer_sources`, grouped by exact source type and ID.
It retains connection-only and transfer-only sources. It does not follow dependency
links or infer socket destinations from a shared resolver. Payloads remain excluded.

Applied to retained `prediction-repeat.json`: all 13 send and 24 receive events
belong to 13 TCP sources with remote address `127.0.0.1:51895`. UDP sources
(type 24, IDs 22 and 84) each show the external IPv6 connection and -10 failure,
with no transfer events. No transfer source lacks connection evidence in this
capture. This narrows the NetLog evidence; it is not proof of absent OS traffic
or a new isolated run. Supported probe avoidance and final acceptance remain open.


## Host-mapping probe boundary (2026-11-16)

Inspected `net/dns/mapped_host_resolver.cc` at snapshot commit
`122d07be4a4546c1d26c8071680f50b914c814d9`, using the pinned raw GitHub
source. Both CreateRequest overloads forward rewritten numeric hosts and
unmatched hosts to the underlying resolver. Only invalid/`^NOTFOUND` mappings
return a failing request before that resolver. CreateServiceEndpointRequest has
the same forwarding/failure distinction.

Thus a host-mapping rule that preserves the usable loopback destination does not
bypass the previously traced reachability check. Mapping that destination to
`^NOTFOUND` would prevent viewer reads, not establish offline exploration. Do not
add a host-resolver mapping trial as a probe-suppression fix on this evidence.
This is a bounded source finding, not proof that all browser configuration gates
are exhausted. No new capture or acceptance result is claimed. Next: assess other
supported resolver entry paths or gates without changing the host network.


## Reproducible disposable profile (2026-11-16)

The harness accepts `CHROME_DISABLE_PREDICTION=1` to write prediction value 2
only inside its new temporary profile. It deletes that profile after the run.
The acceptance wrapper accepts `CHROME_BINARY`; the default remains installed
Google Chrome. Neither option changes a normal viewer launch or an existing profile.
The wrapper still requires the outer sandbox because it disables the inner sandbox.

```sh
PYTHONDONTWRITEBYTECODE=1 PYTHONPATH=. CHROME_DISABLE_PREDICTION=1 \
CHROME_BINARY=/tmp/systura-chromium-1745788/chrome-mac/Chromium.app/Contents/MacOS/Chromium \
CHROMIUM="$PWD/viewer/tests/offline-chromium-macos.sh" \
CHROME_NET_LOG=/tmp/systura-chromium-1745788/reproducible-profile.json \
sandbox-exec -f viewer/tests/offline-macos.sb python3 viewer/tests/repository_offline.py
```

This run passes exploration and preservation: 13 local page requests and URL jobs,
no true preconnect markers, and two denied IPv6 UDP probes. It reproduces the
previous temporary-wrapper result, not local-only acceptance. The raw capture
stays outside Git. Next: supported probe avoidance and final evidence review.


## macOS network-handle gate (2026-11-16)

Inspected snapshot commit `122d07be4a4546c1d26c8071680f50b914c814d9`
through pinned raw Chromium source: `net/base/network_change_notifier.cc`,
`network_change_notifier.h`, and `network_change_notifier_apple.h`. The base
`AreNetworkHandlesCurrentlySupported()` returns false; the Apple notifier does
not override it. The public `AreNetworkHandlesSupported()` delegates to that
method. Thus the resolver's non-default target-network early return is not a
supported macOS network-selection configuration on this traced path. Do not
supply an invented numeric network handle to bypass the probe.

This excludes one candidate, not every resolver configuration. No new capture,
packet evidence, or acceptance result is claimed. Next: assess remaining supported
resolver paths; keep the literal local-only requirement and offline items open.


## Service-endpoint resolver entry (2026-11-16)

Inspected `net/dns/host_resolver_manager_service_endpoint_request_impl.cc`
at snapshot commit `122d07be4a4546c1d26c8071680f50b914c814d9` from
pinned raw Chromium source, alongside the previously retrieved RequestImpl.
Both Start methods enter the IPv6 reachability state before local resolution.
ServiceEndpointRequestImpl calls StartIPv6ReachabilityCheck for both LOCAL_ONLY
and other sources. Its numeric-address initialization and cache lookup follow
that check. A missing resolve context fails the request rather than bypassing
the check with usable results.

Thus switching between these two resolver request APIs, selecting LOCAL_ONLY,
or relying on a host-cache hit does not bypass the initial check on these paths.
This is not evidence that every browser configuration has been exhausted. No
configuration trial, new capture, or acceptance result is claimed. Next: assess
remaining supported resolver gates; retain the offline acceptance items.


## Retained capture inventory review (2026-11-16)

Reviewed `reproducible-profile.json` with the checked-in coverage inventory:
1,202 events, with no unmapped event types. The connection filter omits socket
lifecycle/pool events, proxy resolution, HTTP transactions, caches, cookies, and
request lifecycle events. A mapped type is not necessarily a retained network row.

All 13 resolved proxy lists report DIRECT. The two SOCKET_OPEN events share exact
source identities (type 49, IDs 21 and 83) with the already reported denied IPv6
SOCKET_CONNECT events to `[2001:4860:4860::8888]:443` (-10). They are not additional
unattributed sockets. No socket payloads, headers, or raw capture are published.

This inventory review does not establish all-process coverage or remove the two
external connection attempts. No new isolated run is claimed. Final offline
acceptance stays open; next assess supported resolver-probe avoidance rather than
adding more summary fields without an identified evidence need.


## Resolver probe-cache boundary (2026-11-16)

Inspected `net/dns/host_resolver_manager.h` and `.cc` at snapshot commit
`122d07be4a4546c1d26c8071680f50b914c814d9`. The reachability cache is
in-memory manager state, initially with a null probe time. StartIPv6ReachabilityCheck
probes when that time is null or older than the fixed 1,000 ms period. The result
setter updates the time; the public seed method is explicitly ForTesting. No
profile persistence or user-setting binding appears on this cache path.

Thus warming the cache cannot remove the initial probe from a complete startup
capture, and a short capture inside its lifetime would omit required evidence.
Do not use test-only injection or delay capture to manufacture local-only results.
This bounded trace does not exhaust other configurations. No new isolated run or
acceptance claim follows; supported probe avoidance remains open.


## Custom DNS resolver boundary (2026-11-16)

Inspected `services/network/network_context.cc` at snapshot commit
`122d07be4a4546c1d26c8071680f50b914c814d9`. Normal URL context construction
uses the network service resolver manager and factory. CreateHostResolver uses
that context resolver unless non-default DNS configuration overrides are supplied.
The override branch creates a standalone resolver with default ManagerOptions,
changes DNS mode/additional-type options, and disables caching. It does not set
`check_ipv6_on_wifi` or seed reachability state.

Thus this custom-DNS branch supplies no probe bypass on the traced construction
path; disabling its cache is not reachability-cache control. No browser setting
or new capture was tested. This does not exhaust other configurations. Next:
assess remaining supported gates and complete the offline evidence review.


## Network-service switch boundary (2026-11-16)

Inspected `services/network/public/cpp/network_switches.cc` and `.h`, plus
`services/network/network_service.cc`, at snapshot commit
`122d07be4a4546c1d26c8071680f50b914c814d9` through pinned raw Chromium
source. The public network-service switch list has host-resolver mapping rules
but no IPv6 reachability-disable switch. Service construction sets only insecure
DNS mode on default ManagerOptions before constructing HostResolverManager.
IP-address-space overrides classify endpoints; they are not a probe-disable control.

This bounded inspection does not cover every browser/embedder switch or feature.
Do not invent a `--disable-ipv6` trial from an old switch name without a current
consumer. Next: inspect browser/embedder resolver configuration consumers before
another capture. No new isolated run or offline acceptance claim follows.


## Browser resolver configuration boundary (2026-11-16)

Inspected `chrome/browser/net/system_network_context_manager.cc`,
`chrome/browser/net/stub_resolver_config_reader.cc`, and
`content/browser/network_service_instance_impl.cc` at snapshot commit
`122d07be4a4546c1d26c8071680f50b914c814d9` through pinned raw Chromium
source. Browser initialization forwards the initial insecure DNS mode. Stub
configuration forwards insecure DNS mode, Happy Eyeballs, secure DNS mode, DoH
configuration, additional query types, and fallback nameservers. Neither traced
call supplies a reachability-probe-disable option. The IPv6 override consumer
still selects managed policy or the feature value, not an ordinary profile value.
The out-of-process system DNS resolver wiring is Linux/Android-only here.

This bounded trace does not establish that all browser features are exhausted.
Next inspect ConfigureStubHostResolver consumption, especially Happy Eyeballs,
before deciding whether a configuration trial is justified. No new capture,
host setting, or offline acceptance claim follows.


## Stub resolver consumption boundary (2026-11-16)

Inspected `services/network/network_service.cc` and
`net/dns/host_resolver_manager.cc` at snapshot commit
`122d07be4a4546c1d26c8071680f50b914c814d9`. ConfigureStubHostResolver
sets insecure DNS mode, DNS configuration overrides, and the Happy Eyeballs V3
boolean. A change to that boolean closes existing network-context connections.
Its manager setter only assigns the boolean; it does not change reachability
options or seed probe state. StartIPv6ReachabilityCheck does not consult it.

Thus this configuration call supplies no direct probe bypass. This bounded trace
does not establish every downstream use of Happy Eyeballs or justify a suppression
trial. Next inspect its downstream consumers to determine whether request routing
can avoid the already traced probe paths. No new isolated capture, host change,
or offline acceptance claim follows.


## Happy Eyeballs request-routing boundary (2026-11-16)

Inspected pinned Chromium commit
`122d07be4a4546c1d26c8071680f50b914c814d9` through raw upstream source.
`net/dns/context_host_resolver.cc` forwards the V3 setting to the manager.
`net/http/http_stream_factory_job_controller.cc` selects HttpStreamPool for
V3-enabled direct, non-WebSocket requests with the default socket tag.
`net/http/http_stream_pool_attempt_manager.cc` creates a service-endpoint request.
On the other route, `net/socket/transport_connect_job.cc` creates a regular
resolver request, or selects TcpConnectJob when V2 is enabled;
`net/socket/tcp_connect_job.cc` creates a service-endpoint request.

Both resolver request entry paths have already been traced to the reachability
check before local resolution. Thus switching these Happy Eyeballs routes does
not supply a probe bypass on the inspected paths. No configuration trial is
justified by this routing choice alone. This is not an exhaustive browser-switch
search or a new capture. Next: assess remaining supported gates or an alternative
isolated browser environment; local-only acceptance remains open.


## Disposable Linux isolation feasibility (2026-11-16)

Ran the locally available `mcr.microsoft.com/playwright:v1.37.0-jammy` image
with `podman run --rm --network none --pull never`. No repository or host
profile was mounted, no image was downloaded, and containers were removed on exit.
The aarch64 environment has Python 3.10.12, Node 18.17.1, and Git 2.34.1.
Its route table is empty and its IPv6 interface list contains only loopback.
A real loopback TCP exchange passed; connections to documentation addresses
192.0.2.1 and 2001:db8::1 returned ENETUNREACH (101).

The bundled executable `/ms-playwright/chromium-1076/chrome-linux/chrome`
reports Chromium 116.0.5845.82. This is not the current desktop Chromium baseline.
Do not use this browser to complete acceptance. The checks establish a disposable
Linux isolation route, not viewer operation, preservation, or absence of attempted
external browser connections. Next: obtain a current compatible Linux Chromium in
a disposable image, then run the repository harness and full-startup NetLog capture
with network disabled. Keep browser acquisition separate from offline execution;
do not mount the working repository writable merely to test environment feasibility.
