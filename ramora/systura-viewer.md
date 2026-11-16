# Systura viewer

The Systura viewer is a read-only prototype for inspecting propositions and typed
relationships in a local Git worktree. A local Python service uses public Systura
CLI reads and serves packaged browser assets. It supports search, literal definition
text, relationship traversal, and manual refresh.

This is separate from the [EventStorming viewer](event-storming-viewer.md), which
opens board data in a browser without a local service.

## Usage and evidence

Use the [viewer usage guide](../viewer/README.md) for:

- [Startup and shutdown](../viewer/README.md#start-and-stop).
- [Exploration and manual refresh](../viewer/README.md#explore).
- [Errors and retry](../viewer/README.md#errors-and-retry).
- [Read boundaries and limits](../viewer/README.md#read-boundary-and-limits).
- [Test commands, evidence, and verification limits](../viewer/README.md#verification-evidence).

Graph and detail reads are separate observations. Retained results can be stale;
valid structure and current pins do not establish approval.

## Product scope

The [Systura viewer product model](../systura/systura-viewer/INDEX.md) links to the
authoritative requirements and decisions. The implemented prototype does not
establish full product conformance. Review judgments, pin reconciliation, and
repository writes are deferred. Editing, spatial graph layout, and persistent
browser state are not implemented. Git diffs, staging, and commits remain in
separate Git tools.
