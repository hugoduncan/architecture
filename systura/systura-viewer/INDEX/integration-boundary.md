# Integration boundary and open design questions

VIEW-R15 and VIEW-R16 assign graph and model operations to public CLI interfaces.
The existing CLI exposes graph data, definitions/history, validation, direct freshness,
and preview/apply pin operations. Graph output alone has no freshness or definition
content. The viewer needs revision-matched review evidence, not just a graph visualization.
See [command documentation](../../systura/revision-tooling.md) and the independent protocol’s
[local review](../../../systura-protocol/relation-aware-reviews.md) and
[publication rules](../../../systura-protocol/revision-tooling.md) for context. This
model states its own viewer obligations rather than claiming CLI features satisfy them.
The CLI's internal preview/apply safety mechanism remains available. It does not
require a viewer diff display or a second user confirmation. CLI and protocol
requirements are not changed by this viewer-scope revision.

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
public interfaces; existing preview/apply alone is not evidence that this is supported.
The independent protocol now leaves concurrency behavior to implementations under
[D33](../../systura/decisions/D33-leave-concurrency-policy-to-implementations.md).
It no longer mandates exact-input rechecks across review. The CLI's operation-level
safeguards remain; expected revision/pin binding for the viewer is still separate work.

Selected request protection: [VIEW-D3](../decisions/VIEW-D3-use-a-request-token-and-localhost-by-default.md)
requires a secret request token for repository writes and localhost-only listening by
default. The service rejects missing or invalid write tokens. Token delivery must not
disclose the secret to unrelated websites. This token is separate from CLI preview/apply
tokens; remote access remains outside scope.

## Implemented read boundary

Task 014 implements the stack, transport, lifecycle, CLI integration, presentation,
literal rendering, HTTP boundary, and browser baseline in VIEW-D4–D10 and VIEW-D12. See the
[decision map](../INDEX.md#architecture-decisions) and
[usage guide](../../../viewer/README.md). One foreground service binds to
127.0.0.1 for one canonical worktree, uses the same-checkout CLI through public
`systura/1` graph/node reads, and serves packaged assets and JSON on one origin.
Python 3.10+, Git, and current desktop Chromium are the selected baseline.
Read API admission checks Host, optional Origin, and same-origin fetch metadata;
it is not authentication of local programs. No write route or token is implemented.

Keyboard, narrow-layout, accessibility-tree, and browser HTTP checks pass. VIEW-D12
does not require spoken screen-reader checks. Bounded offline acceptance passes:
OS-isolated exploration uses packaged assets and local CLI reads with external
networking unavailable, and repository preservation checks pass. Browser background
requests and resolver probes are outside task scope, not passed silence checks.
See the [task acceptance evidence](../../../munera/closed/014-systura-viewer-skeleton/acceptance.md)
for tested versions and limits.

## Remaining decisions and integration work

- Public CLI support for binding expected edge/revision/pin values and non-pending
  endpoint checks to publication, without a general session interface. Preserve the
  CLI's existing write safeguards without claiming that an unrelated read is bound.
- Write-token generation, delivery, lifetime, renewal, request encoding, and whether
  later reads require a token. Verify protection against unrelated websites.
- How unresolved/adverse review prose is authored and saved without becoming a second
  authoritative review ledger; read access must preserve existing prose regardless.
- Comparison layout and exact historical-occurrence selection when a revision has
  several retained states; no unique exact review basis is inferred from a pin alone.
- Optional imported snapshots, additional browser/device support, representative
  model sizes, latency targets, and user evaluation conditions. No performance or
  usability threshold is claimed yet.

Spatial graph layout, review, and writes remain deferred. The read-only implementation
and recorded choices do not establish full viewer conformance or accept CLI tasks 012/013.
