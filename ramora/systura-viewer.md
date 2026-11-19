# Systura viewer

The Systura viewer is a read-only prototype for inspecting propositions and typed
relationships in a local Git worktree. A local Python service uses public Systura
CLI reads and serves packaged browser assets. It supports Working/HEAD selection, search and facets with multi-select type
filters, a model summary, three graph modes (selectable neighborhood, top-level
cards, and a fixed model map), separate structural and freshness findings in a
findings drawer, literal detail, retained history, link evidence, and manual
refresh.

This is separate from the [EventStorming viewer](event-storming-viewer.md), which
opens board data in a browser without a local service.

## CLI result migration

All non-help CLI results now use `systura/2`; grouping metadata uses only
`model`. Bundled consumers reject old results. This is a breaking output change,
not a stored-data migration: optional legacy Entity source declarations remain
supported, stored paths and index values are unchanged, and publication requests
remain version 1. See the [current result contract](../systura/systura-cli/result-contract.md)
for compatibility and input boundaries.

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
basic accessibility reconciliation are complete. The eight task-015 choices are
recorded as VIEW-D13–VIEW-D20. VIEW-D24 replaces retired VIEW-D18, and
VIEW-D23–VIEW-D29 record the task-016 choices. This evidence does not establish approval, full
conformance, or completion of later review follow-ups; see the task checklist.

## Product scope

The [Systura viewer product model](../systura/systura-viewer/INDEX.md) links to the
authoritative requirements and decisions. The implemented prototype does not
establish full product conformance. Review judgments, pin reconciliation, and
repository writes are deferred. Editing and persistent browser state are not
implemented. Task 016 adds selectable neighborhoods, top-level cards, and a fixed
whole-model spatial map, with type filters, a findings drawer, and width rails.
Its implementation handoff, automated keyboard review, and 142-proposition layout
measurements are complete. Narrow pages still require long scrolling. The later
review follow-ups corrected long-ID map overlap and stale documentation. Test
review follow-ups then removed test-only product code and changed many tests.
Code-shaper review follow-ups then simplified product code and added tests.
Now 123 Node tests pass. The last full viewer run followed implementation
review 10 and ran in the foreground: all 146 viewer Python tests passed,
including the 4 launcher tests; it covers all earlier follow-ups. Review
follow-ups 49–54 (row-identity disclosures in `viewer/render.mjs`, and test and
rendered-visibility helper changes) have Node, renderer, and selected browser
checks only. The full Systura Python
regression (408 tests) was last run in slice 5a. No manual visual,
spoken screen-reader, large-model performance, or full conformance claim is made.
See the [task evidence](../munera/closed/016-systura-viewer-layout-redesign/implementation.md).
Git diffs, staging, and commits remain in separate Git tools.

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
