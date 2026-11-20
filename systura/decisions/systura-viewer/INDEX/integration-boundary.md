# Integration boundary and open design questions

[Current CLI result contract](../../systura-cli/result-contract.md) documents the versioned envelope and operation payloads.

VIEW-R15 and VIEW-R16 assign graph and model operations to public CLI interfaces.
The existing CLI exposes graph data, definitions/history, validation, direct freshness,
and pin operations with optional preview and direct `--apply`. Graph output alone has no freshness or definition
content. The viewer needs revision-matched review evidence, not just a graph visualization.
See [command documentation](../../systura-decisions-protocol/revision-tooling.md) and the independent protocol’s
[local review](../../../../systura-decisions-protocol/relation-aware-reviews.md) and
[publication rules](../../../../systura-decisions-protocol/revision-tooling.md) for context. This
model states its own viewer obligations rather than claiming CLI features satisfy them.
The CLI's invocation-local publication checks remain available. It does not
require a viewer diff display or a second user confirmation. CLI and protocol
requirements are not changed by this viewer-scope revision.

Authorization and confirmation are adopting policy under
[D39](../../systura-decisions-protocol/decisions/D39-leave-authorization-policy-to-adopting-workflows-and-tools.md).
VIEW-R7, VIEW-R8, and VIEW-D2 still select human confirmation and no viewer staging
or commits. CLI-D2 independently selects optional preview and direct apply for the CLI.
This does not change the viewer confirmation policy or implement deferred viewer writes.

Selected delivery: [VIEW-D1 — Use Browser-based Local Delivery](../decisions/VIEW-D1-use-browser-based-local-delivery.md)
places presentation in a browser and public CLI invocation in a service on the same
machine. Runtime assets stay local; hosted operation is outside scope.

Selected review mechanism: [VIEW-D2](../decisions/VIEW-D2-check-material-revisions-and-pins-before-confirmation.md)
checks repository/worktree, edge identity, stored pin, and endpoint material revisions
against those shown, and requires committed non-pending endpoints. Separate reads do
not need one exact shared snapshot. Committed same-revision edits can pass; the viewer
does not guarantee exact-text agreement throughout review. Manual refresh suffices.

CLI publication retains its exact-input rechecks and recovery rules. Binding the
expected revision/pin checks to the state used for publication must be verified through
public interfaces; direct apply alone is not evidence that this is supported.
The independent protocol now leaves concurrency behavior to implementations under
[D33](../../systura-decisions-protocol/decisions/D33-leave-concurrency-policy-to-implementations.md).
It no longer mandates exact-input rechecks across review. The CLI's operation-level
safeguards remain; expected revision/pin binding for the viewer is still separate work.

Selected request protection: [VIEW-D3](../decisions/VIEW-D3-use-a-request-token-and-localhost-by-default.md)
requires a secret request token for repository writes and localhost-only listening by
default. A future write service must reject missing or invalid write tokens. Token delivery must not
disclose the secret to unrelated websites. This token is separate from the removed CLI saved-preview
tokens; remote access remains outside scope.

## Implemented read boundary

Task 014 supplies the stack and service boundary in VIEW-D4–D10 and VIEW-D12.
Task 015 extends the read-only features. See the
[decision map](../INDEX.md#architecture-decisions) and
[usage guide](../../../../viewer/README.md). One foreground service binds to
127.0.0.1 for one canonical worktree and serves packaged assets and JSON on one
origin. Python 3.10+, Git, and current desktop Chromium are the selected baseline.

The same-checkout CLI supplies validated `systura/2` results through six fixed
commands: graph, node, validate, status, history, and resolve. Model reads use the
selected working or HEAD state. History and resolve use retained state. Evidence
uses working status, HEAD source and target nodes, and conditional retained resolve.
Known-conflict paths are startup-only inputs forwarded to each CLI call.

The browser sends reads through one queue. Each region retains its own observation,
including separate earlier content and failure provenance. Evidence compares shared
revision and pin values; it is not an atomic snapshot or a review judgment. Basis
and current target appear as labeled literal panes. Multiple retained occurrences
require explicit choice, preserved by complete commit list for an unchanged set.
Refresh rereads model regions and open evidence but only marks loaded history stale.
State selection leaves retained history and open evidence unchanged.

Read API admission checks Host, optional Origin, and same-origin fetch metadata;
it is not authentication of local programs. No write route, confirmation control,
or write token is implemented. The viewer does not parse repository model files.

The [task-015 acceptance evidence](../../../../munera/closed/015-systura-viewer-read-only-inspection/evidence-acceptance.md)
records real CLI/HTTP/Chromium checks and limitations. Keyboard, accessibility-tree,
and narrow-layout checks cover the added regions. Native-select activation and
basic accessibility reconciliation are complete. VIEW-D12 does not require spoken
screen-reader checks. Bounded OS-isolated offline exploration covers the new reads;
ordinary and linked-worktree checks preserve worktree bytes, index, and HEAD.
Neither browser background silence nor unchanged Git metadata beyond that oracle
is claimed. The eight task-015 project choices are recorded as VIEW-D13–VIEW-D20;
their reviewable links remain unassessed. This handoff does not establish approval
or completion of later review follow-ups; see the task checklist.

## Remaining decisions and integration work

- Public CLI support for binding expected edge/revision/pin values and non-pending
  endpoint checks to publication, without a general session interface. Preserve the
  CLI's existing write safeguards without claiming that an unrelated read is bound.
- Write-token generation, delivery, lifetime, renewal, request encoding, and whether
  later reads require a token. Verify protection against unrelated websites.
- How unresolved/adverse review prose is authored and saved without becoming a second
  authoritative review ledger; read access must preserve existing prose regardless.
- Optional imported snapshots, additional browser/device support, representative
  model sizes, latency targets, and user evaluation conditions. No performance or
  usability threshold is claimed yet.

The fixed Model map is implemented in task 016 under
[VIEW-D27](../decisions/VIEW-D27-provide-three-graph-modes-with-fixed-model-map-coordinates.md).
It groups propositions by model at fixed coordinates; it has no zoom, pan, or dragging
and no performance guarantee for large models. The task-015 evidence above does not
verify this later map. Review judgments and writes remain deferred. The read-only
implementation and recorded choices do not establish full viewer conformance or
accept CLI tasks 012/013.
