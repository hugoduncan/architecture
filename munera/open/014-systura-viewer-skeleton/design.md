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
  selection, narrow layout, keyboard-only use, and screen-reader status announcements.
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

Execution records are in plan.md, steps.md, and implementation.md. The contract validation and fixed process adapter are implemented; real fixture reads and busy/recovery errors now pass through the adapter. Adapter failure cases now have real-process coverage. Adapter timeout and active-shutdown tests pass. Successful concurrent graph/node reads now have serialization and child-reaping coverage. The pure HTTP header admission rules now have parsed-header tests. The HTTP read handler now enforces admission before dispatch, with live socket tests. Fixed packaged assets load with Host-only admission; the shell supports read-only exploration. The foreground launcher now validates configuration, prints its loopback URL, and stops on Ctrl-C. Real-process tests cover startup, port conflicts, canonical root aliases, and idle shutdown. Active-read service shutdown now has real-process coverage with a barrier-controlled child in a disposable checkout. Direct HTTP safety checks now cover the service matrix and injection rejection. Port-80 rules have parsed-header coverage only, not live binding evidence. Browser behavior and Chromium safety acceptance remain pending.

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
