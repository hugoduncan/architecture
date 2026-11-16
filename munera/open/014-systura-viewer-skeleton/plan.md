# Implementation plan

## Approach

Implement the read-only prototype defined by [design.md](design.md), including
[exploration rules](design/exploration-and-observations.md) and the
[HTTP policy](design/http-request-policy.md). Preserve the task/product distinction
in [task decisions](task-decisions.md) and [project decisions](project-decisions.md).
The existing implementation.md is the execution record; append decisions and test
results there. The first implementation pass adds the pure read-contract boundary and temporary-Git
contract tests. The fixed process adapter and timeout cleanup are now implemented. Real fixture reads and contention/recovery coverage now pass through the adapter.
Adapter failure coverage now passes through real child processes. Active-shutdown and adapter-level timeout coverage now pass. Successful concurrent graph/node serialization coverage now passes with real children, socket barriers, and an OS exclusion lock. The pure HTTP header policy now has parsed-header tests, including port-80 serialization. The HTTP read handler now integrates policy enforcement and fixed graph/node routes. Live socket tests cover rejection with no-child evidence and real CLI reads. Fixed packaged HTML/CSS now use an exact route allowlist and Host-only admission, with live safety tests. The foreground launcher and real-process startup/idle-stop tests now pass. Active-read Ctrl-C coverage now verifies child reaping and listener closure through the unchanged launcher in a disposable checkout. The direct HTTP safety matrix now covers header variants, Origin/metadata combinations, route rejection without child execution, and literal hostile IDs. Port-80 rules have parsed-header coverage only; no live port-80 binding was attempted. The exploration shell is now connected; remaining browser acceptance is listed below.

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
- Browser tooling or a screen reader may be unavailable. Record that as incomplete
  acceptance; do not replace real Chromium/header/accessibility evidence with unit tests.
- Port 80 may require privileges. Test its authority rules without binding that port;
  record whether a live port-80 check was possible. Do not require elevated startup.
- Separate reads can disagree; do not merge observations or promise atomic refresh.
  Timeout/shutdown tests must prove that children do not remain running.
- Product records still name stack/transport/browser choices as open. This is pending
  handoff, not a design conflict: reconcile all eight project decisions at completion.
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

Slice 3 now has pure list/detail presentation inputs with Node state-based tests.
Graph-only search/counts and node-only detail/provenance preserve exact transport
strings. A literal DOM renderer now consumes these inputs and has narrow real-Chromium
checks for text safety and native control identity. Both modules are now wired to
the application shell and production asset routes. Basic browser reads, navigation, and refresh have executable coverage;
full browser acceptance remains pending.

Slice 3 now also has a fixed same-origin browser read module and an explicit
asset route. Real Chromium reads pass through the production HTTP service and
CLI in a temporary Git repository. Exact revisions, literal endpoint IDs, and
retained CLI error diagnostics are verified. The shell now connects reads, search, detail, traversal, Back, and Refresh.
Real Chromium checks cover these basic paths; full failure, safety, and accessibility
acceptance remains pending.

Real Chromium now verifies external relationship/pin edits after graph load,
separate graph/node HEAD provenance, graph-absent endpoint traversal and Back,
and removal before traversal and refresh. Direct reads preserve list counts until
Refresh; `unknown-id` clears old detail and leaves Back available. Failure ordering,
stale-state recovery, and full accessibility/safety acceptance remain pending.

A real Chromium failure check now covers an unavailable CLI during refresh: the
retained list keeps its provenance and an explicit stale label, old detail is
cleared, and the requested ID survives for manual retry. Restoring CLI availability
does not refresh the UI automatically; an explicit successful Refresh restores
current graph and detail. Disconnection and response-ordering checks remain open.

Real Chromium also verifies malformed CLI output during refresh. A real child
emits invalid JSON; the UI reports `incompatible-output`, retains stale list
provenance, clears old detail, and recovers only after explicit Refresh.
Service disconnection and response-ordering checks remain open.

Real Chromium now verifies interrupted API connections during refresh. The test
server closes real read connections without an HTTP response, while retaining its
test-only control channel. The UI reports `disconnected`, retains stale list
provenance, clears old detail, and recovers only after explicit Refresh. This does
not test a full service stop/restart. Response-ordering checks remain open.

Real Chromium now verifies `writer-busy` and `recovery-required` during refresh
with an actual held CLI lock and an unfinished fixture journal. Errors retain stale
list provenance and requested identity, clear old detail, and require explicit
Refresh after the fixture removes the obstruction. Viewer reads leave the journal
unchanged. Response ordering and remaining acceptance checks are still open.

Real Chromium now verifies that delayed node successes and `unknown-id` errors
cannot replace a newer selection. A test-server barrier holds the real CLI response
until the newer detail loads. Back then reads the earlier identity directly.
Delayed Back responses also have real Chromium coverage: a newer selection
keeps its detail and status after the earlier Back read completes. An overlapping
refresh success now also preserves the newer list, graph provenance, graph status,
and selected detail. A delayed unavailable-CLI refresh error also preserves these
newer observations. Selection, Back, and refresh ordering checks now pass; remaining
failure-state and acceptance checks stay open.

Real Chromium now verifies read timeout during refresh using a real waiting child
and the production process deadline. The UI retains stale list/provenance, clears
old detail, keeps the requested identity, and recovers only on explicit Refresh.
The test shortens the deadline only during the failure; the production default
remains 30 seconds. Real Chromium also verifies a valid empty model, empty-model search and clear,
refresh loading, and successful empty refresh with provenance. Initial loading now has a deterministic real-response barrier check: before the
first graph response, the UI shows loading without invented data or provenance;
release produces the valid empty-model state. Remaining acceptance checks stay open.

Real Chromium now verifies hostile titles and definition HTML/Markdown through
the production service and CLI. Text remains literal, no authored active elements
appear, and observed application resources stay on the local origin. Integrated
hostile diagnostics now have real malformed-pin error coverage: authored SVG text
stays literal and does not execute. Full network/accessibility acceptance remains open.
