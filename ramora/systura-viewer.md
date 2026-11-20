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
`model`. Bundled consumers reject old results. Task 019 changed the result format,
not stored paths or index values. Optional legacy Entity source declarations remain
supported. The separate storage migration uses `systura/decisions/` and names the
protocol model `systura-decisions-protocol`. Command names were unchanged by task
019 and that storage migration only. Task 022 separately changes the write interface:
optional preview and current-input direct `--apply` replace saved version-1 publication
requests and token-bound apply. Old write forms are rejected. The `systura/2` read
contract and the viewer's six public CLI reads are unchanged. This does not implement
viewer writes or provide new browser verification. See the [current direct-apply and result contract](../systura/decisions/systura-cli/result-contract.md)
for compatibility and input boundaries.

Task 024 changes CLI invocation, not the read result contract. The viewer adapter
uses `scripts/systura.py [GLOBAL_OPTIONS] decisions review OPERATION` for all six
public reads (`graph`, `node`, `validate`, `status`, `history`, and `resolve`).
Global options precede the `decisions review` selectors. Viewer launch syntax and
`systura/2` read results remain unchanged. See the [current invocation contract](../systura/decisions/systura-cli/result-contract.md#explicit-protocol-selection).
This describes current behavior; the historical verification records below retain
their original scope and do not imply a new browser test run.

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

The [Systura viewer product model](../systura/decisions/systura-viewer/INDEX.md) links to the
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
Task 016 reached 123 passing Node tests. Its full viewer run after implementation
review 10 passed 146 viewer Python tests, including 4 launcher tests. Its later
follow-ups 49–54 had Node, renderer, and selected browser checks only. The 408-test
full Python regression was task-016 slice-5a evidence, not the latest full run.
See the [task-016 evidence](../munera/closed/016-systura-viewer-layout-redesign/implementation.md).

Task 019 completed the model-terminology migration, documentation, preservation
checks, and final audit. Slice 5e on 2026-11-19 passed 124 Node tests and the full
426-test Python regression, including real Chrome checks for model filters,
grouping, and retained detail through the public HTTP/CLI boundary. Later test-review
changes removed duplicate test discovery, strengthened byte-exact retained-content
checks, and isolated request-version rejection. Those changes have focused checks
only; no subsequent full Python or browser rerun is recorded. See the
[task-019 verification record](../munera/closed/019-decisions-model-scope-terminology/implementation.md).
No new test execution or approval is implied by this summary. No manual visual,
spoken screen-reader, large-model performance, or full conformance claim is made.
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
[VIEW-D22](../systura/decisions/systura-viewer/decisions/VIEW-D22-inject-nullable-read-infrastructure.md).
