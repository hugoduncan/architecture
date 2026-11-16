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

## Current implementation evidence

The public read adapter, local service, and list/detail UI are implemented.
Real-process and Chromium tests cover exact numeric transport, navigation,
refresh, external changes, retained stale data, read failures, response ordering,
and literal hostile text. Direct HTTP policy and process lifecycle tests pass.

Full regression on 2026-11-16: 315 Python tests passed; 3 Node presentation tests
passed. See implementation.md for commands and environment versions. Separate browser-policy verification covers same-origin and cross-origin GETs
and rejected cross-origin preflights and direct API navigation (14 targeted tests
passed). It does not complete keyboard/screen-reader checks,
or operating-system-level offline inspection. A repository smoke check now captures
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
node after reconnection; reconnection alone retains the error. Spoken screen-reader
announcements remain open. A deterministic Chromium request barrier verifies
refresh loading and stale-list text in polite, atomic accessibility statuses,
with old detail absent until the real read completes. This does not verify speech. Usage
documentation is available in [viewer/README.md](../../../viewer/README.md).
Project-decision reconciliation and orientation updates remain.
Port-80 rules have parsed-header coverage only. No full viewer conformance is claimed.
