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
- Start and stop through documented commands. With external networking unavailable
  and loopback available, inspect this repository: select a proposition, read its
  definition, traverse a relationship, use Back, and refresh. The viewer must use
  packaged assets and local CLI reads, with no required external services. Record
  the tested browser/Python versions, isolation method, and operation results.
  Existing recorded isolation evidence may satisfy this check; a new environment
  or browser-wide capture is not required.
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
- Model files, Git index, and HEAD remain unchanged, except for the documented
  Git-metadata lock creation. Existing CLI tests pass. Usage documents prototype
  limits and test evidence.

Browser background traffic, resolver reachability probes, and proof of zero external
browser-process network attempts are outside this prototype's acceptance scope.
Do not require browser-service suppression, Chromium source investigation, packet
capture, or an alternative browser environment to eliminate those attempts.
The requirement that model text cannot execute scripts or cause external requests
remains unchanged. This task does not establish full product conformance.

## Current implementation evidence

The read-only application and its process/browser tests are implemented. Existing
OS-isolated repository exploration and preservation results are recorded in
[acceptance.md](acceptance.md). Review them against the bounded offline criterion;
do not restart browser-background investigation. See [steps.md](steps.md) and
[implementation.md](implementation.md) for other verification and remaining review.
Project decisions are recorded as VIEW-D4–D10 and VIEW-D12; their Addresses links
remain unassessed. No full viewer conformance is claimed.


## Current Linux browser preparation (2026-11-16)

Prepared a disposable Debian bookworm image with Chromium 156.0.8078.79,
Python 3.11.2, Node 18.20.4, and Git 2.39.5. Native arm64 headless rendering
of a data URL passes under `--network none`; no host directories were mounted.
This is browser readiness only, not repository exploration or network acceptance.
Next: copy the repository into disposable storage and run the preservation harness
with full-startup NetLog under network-none. Keep offline acceptance unchecked.
