# Systura viewer

The Systura viewer is a read-only prototype for inspecting propositions and typed
relationships in a local Git worktree. A local Python service uses public Systura
CLI reads and serves packaged browser assets. It supports Working/HEAD selection, search and facets, a model summary and
neighborhood diagram, separate structural and freshness findings, literal detail,
retained history, link evidence, and manual refresh.

This is separate from the [EventStorming viewer](event-storming-viewer.md), which
opens board data in a browser without a local service.

## Usage and evidence

Use the [viewer usage guide](../viewer/README.md) for:

- [Startup and shutdown](../viewer/README.md#start-and-stop).
- [Exploration, filter counts and resets, and manual refresh](../viewer/README.md#explore).
- [Errors and retry](../viewer/README.md#errors-and-retry).
- [Read boundaries and limits](../viewer/README.md#read-boundary-and-limits).
- [Test commands, evidence, and verification limits](../viewer/README.md#verification-evidence).

Each read is a separate observation with its own provenance. Evidence compares
working status, HEAD endpoints, and a retained pinned basis; agreement is not
approval. Multiple retained occurrences require explicit choice. Earlier results
can remain visibly stale after failure. Refresh marks loaded history stale; history
reload and failed-read retries require explicit action.

The [task-015 evidence map](../munera/closed/015-systura-viewer-read-only-inspection/evidence-acceptance.md)
records executed checks and their limits. Native-select keyboard activation and
basic accessibility reconciliation are complete. The eight project choices are
recorded as VIEW-D13–VIEW-D20. This evidence does not establish approval, full
conformance, or completion of later review follow-ups; see the task checklist.

## Product scope

The [Systura viewer product model](../systura/systura-viewer/INDEX.md) links to the
authoritative requirements and decisions. The implemented prototype does not
establish full product conformance. Review judgments, pin reconciliation, and
repository writes are deferred. Editing, whole-model spatial graph layout, and persistent
browser state are not implemented. Git diffs, staging, and commits remain in
separate Git tools.

### Read infrastructure

`ReadTransport` in `viewer/reads.mjs` owns Fetch access and response decoding.
`ReadDriver` accepts `{transport, clock}`; defaults use the real transport and Date.
A null transport disables network reads with `transport-disabled` errors and no
CLI provenance. A null clock disables wall-time sampling. A host can also inject
`new ReadTransport({fetch})`; null Fetch disables that transport. These are
production constructor options, not response substitution or test-only modes.
Browser startup uses enabled defaults. Narrow disabled-state tests supplement,
but do not replace, real transport and CLI entry-barrier checks. See
[VIEW-D22](../systura/systura-viewer/decisions/VIEW-D22-inject-nullable-read-infrastructure.md).
