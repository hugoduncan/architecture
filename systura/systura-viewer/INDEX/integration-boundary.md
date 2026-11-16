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

Unknown decisions and integration work, to resolve before implementation acceptance:

- Local connection protocol, startup and shutdown;
  [VIEW-D4](../decisions/VIEW-D4-use-a-dependency-light-python-and-browser-stack.md)
  now selects the Python standard-library/plain-browser stack and local asset packaging;
  whether to offer imported snapshots as an additional read-only mode.
- Public CLI support for binding expected edge/revision/pin values and non-pending
  endpoint checks to publication, without a general session interface. Preserve the
  CLI's existing write safeguards without claiming that an unrelated read is bound.
- Local write-boundary implementation and repository selection, including token
  generation, delivery, lifetime, renewal, request encoding, and whether reads require
  the token. Verify protection against write requests from unrelated websites and
  default loopback-only binding. No separate user or role design is required.
- How unresolved/adverse review prose is authored and saved without becoming a second
  authoritative review ledger; read access must preserve existing prose regardless.
- Comparison layout and exact historical-occurrence selection when a revision has
  several retained states; no unique exact review basis is inferred from a pin alone.
- Supported CLI version or interface contract and local prerequisites.
- Supported browsers/devices, representative model sizes, latency targets, and user
  evaluation conditions. No performance or usability threshold is claimed yet.

Further decisions, qualities, and an implementation plan can follow. VIEW-D1 selects
delivery only; no Munera implementation task or runtime change is included.
