# VIEW-D1 Use Browser-based Local Delivery

Revision: 1

## Subject

The delivery form and local execution boundary of the Systura viewer.

## Alternatives

- A browser UI connected to a service on the same machine.
- A desktop application with local CLI access.
- A standalone browser page with imported snapshots only. This can support
  inspection, but does not provide the required local CLI operations and pin updates.

A hosted service is outside the existing local and offline operating scope.

## Chosen alternative

Use a browser UI connected to a local service. The user selected browser-based
delivery. The local service provides the execution boundary needed by the existing
CLI and repository-update requirements; the browser does not invoke the CLI directly.

Serve required UI assets locally and keep normal operation on the same machine.
The local service invokes public Systura CLI interfaces for graph data, model reads,
checks, and supported pin updates. It does not replace the CLI with a second model
rules engine or become a second authoritative store.

Remote access and shared multi-user operation remain outside scope. No viewer login,
roles, or separate repository access grants are introduced.

## Rationale

The user chose browser-based delivery during viewer architecture discussion.
A local service connects that choice to the required CLI operations while preserving
local repository authority and offline operation. A standalone snapshot page alone
cannot meet the supported write workflow.

This is a delivery decision, not a measured usability or deployment benefit.

## Consequences

- The architecture has two execution locations: the browser for presentation and
  interaction, and the local service for CLI invocation and repository-bound operations.
- Required scripts, fonts, styles, and other runtime assets must be available locally.
  Normal operation must not send repository content to hosted services.
- The service must enforce allowed operations, input and path checks, and repository
  selection independently of UI controls. It must reject write requests from unrelated
  websites. Loopback-only reachability alone does not establish that protection.
- CLI availability, service failure, and connection failure need explicit UI states.
- The service adds a local startup and shutdown responsibility. Packaging and lifecycle
  management are not yet selected.
- Existing evidence-coherence, stale-input, recoverable-publication, and pending-state
  requirements still apply. This decision does not supply their implementation.
- The UI framework, service language/framework, connection protocol, request-protection
  mechanism, supported browsers, and CLI compatibility contract remain Unknown.
  Snapshot import as an additional read-only mode also remains undecided.

No viewer implementation, requirement satisfaction, or measured quality is claimed.

## Relationships

- Related to: [VIEW-R13 — Keep Local Repository Operations Safe](../requirements/VIEW-R13-keep-local-repository-operations-safe.md)
- Related to: [VIEW-R16 — Use the Systura CLI for Model Operations](../requirements/VIEW-R16-use-the-systura-cli-for-model-operations.md)
- Related to: [VIEW-R20 — Operate Locally Without Hosted Dependencies](../requirements/VIEW-R20-operate-locally-without-hosted-dependencies.md)
