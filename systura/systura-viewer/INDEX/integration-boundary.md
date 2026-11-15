# Integration boundary and open design questions

VIEW-R15 and VIEW-R16 assign graph and model operations to public CLI interfaces.
The existing CLI exposes graph data, definitions/history, validation, direct freshness,
and preview/apply pin operations. Graph output alone has no freshness or definition
content. The viewer needs coherent review evidence, not just a graph visualization.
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

Unknown decisions, to resolve before implementation:

- Browser/service frameworks, local connection protocol, packaging, startup and shutdown;
  whether to offer imported snapshots as an additional read-only mode.
- Coherent capture across graph, status, definitions, and history. Existing separate
  command results do not by themselves establish one shared working snapshot.
- Local write-boundary implementation and repository selection, including protection
  against write requests from unrelated websites. This protection is required by the
  selected browser/service delivery. No separate user or role design is required.
- How unresolved/adverse review prose is authored and saved without becoming a second
  authoritative review ledger; read access must preserve existing prose regardless.
- Comparison layout and exact historical-occurrence selection when a revision has
  several retained states; no unique exact review basis is inferred from a pin alone.
- Supported CLI version or interface contract and local prerequisites.
- Supported browsers/devices, representative model sizes, latency targets, and user
  evaluation conditions. No performance or usability threshold is claimed yet.

Further decisions, qualities, and an implementation plan can follow. VIEW-D1 selects
delivery only; no Munera implementation task or runtime change is included.
