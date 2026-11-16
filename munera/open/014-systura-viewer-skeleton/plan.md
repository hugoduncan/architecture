# Implementation plan

## Approach

Implement the read-only prototype defined by [design.md](design.md), including
[exploration rules](design/exploration-and-observations.md) and the
[HTTP policy](design/http-request-policy.md). Preserve the task/product distinction
in [task decisions](task-decisions.md) and [project decisions](project-decisions.md).
The existing implementation.md is the execution record; append decisions and test
results there. The adapter, service, exploration UI, refresh, and failure-state
implementation are complete, with real-process and Chromium verification. Remaining
work is a bounded review of existing offline-operation evidence. Spoken screen-reader checks are outside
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

## Offline acceptance and stopping boundary

Review the existing OS-isolated repository run in [acceptance.md](acceptance.md)
against design.md: selection, definition inspection, traversal, Back, refresh,
packaged assets/local CLI reads, and repository preservation with external
networking unavailable. Reuse sufficient recorded evidence. Record any specific
missing evidence rather than claiming an unexecuted check passed.

Browser background requests and resolver probes are not acceptance failures for
this prototype. Do not add suppression trials, Chromium source investigations,
NetLog-analysis enhancements, or alternative browser environments for that purpose.
Once the bounded evidence review is complete, hand back for implementation review;
do not create further work merely because another investigation is possible.


## Current Linux browser preparation (2026-11-16)

Prepared a disposable Debian bookworm image with Chromium 156.0.8078.79,
Python 3.11.2, Node 18.20.4, and Git 2.39.5. Native arm64 headless rendering
of a data URL passes under `--network none`; no host directories were mounted.
This is browser readiness only, not repository exploration or network acceptance.
Next: copy the repository into disposable storage and run the preservation harness
with full-startup NetLog under network-none. Keep offline acceptance unchecked.
