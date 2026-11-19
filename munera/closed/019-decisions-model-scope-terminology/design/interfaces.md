# Interface inventory and compatibility checks

Paths below are repository-relative. This inventory covers the three CLI entry
points, their shared producers, the bundled viewer, and executable fixtures.
It describes the target contract, not implemented behavior.

## Result producers and grouping locations

| Producer | Result locations that change from `entity` to `model` |
|---|---|
| `scripts/systura_graph.py`, dispatched by `scripts/systura_review.py` | `current.node`, non-null `current.pending_record` (also has `record_state`), `find.results[]`, `node.node`, `graph.nodes[]` |
| `scripts/systura_history.py`, dispatched by `scripts/systura_review.py` | `history.occurrences[].metadata`, `resolve.occurrences[].metadata`, with or without content and with or without an exact commit selector |
| `scripts/systura_cli.py` | Shared `format` becomes `systura/2` for every non-help success, preview, apply, recovery, and error |

`status` entries, edges, diagnostics, validation counts, publication requests,
changed paths, diffs, and recovery payloads have no structured grouping field to
rename. Literal content, diff text, diagnostic prose, and arbitrary authored text
are not grouping-key locations. `systura_relationships.py` check/build and
`systura_maintain.py` change/retire/restore/reindex/recover use the shared envelope;
the marker changes even when their payload has no grouping field.

## Consumers and internal representations

- `scripts/systura_catalog.py`: record attribute, canonical-path tuple, index row,
  reindex preparation, exact-state comparison, and model-directory discovery.
  `scripts/systura_maintain.py`: row generation and same-model path constraints.
  Internal names change, not tuple positions, stored values, or comparison meaning.
- `scripts/systura_viewer_contract.py`: node checks for graph/node and occurrence
  metadata checks for history/resolve. The six-read subset also includes status
  and validate. `scripts/systura_viewer_process.py` invokes those reads and passes
  results through this validator; `systura_viewer_http.py` transports them through
  `browser_value`, which retains keys and converts integers to decimal strings.
- `viewer/reads.mjs`: result-marker admission, including CLI-error observation
  evidence. Unversioned service/transport errors remain failures, not CLI evidence.
  The service owns full CLI payload validation; the browser is not a second full
  CLI schema validator. Neither boundary may admit an old result as valid evidence.
- `viewer/presentation.mjs`: facet names, filter state, summary counts, list
  membership, top-level groups, and map clusters. `viewer/app.mjs`,
  `viewer/render.mjs`, and `viewer/index.html`: filter wiring, labels, selectors,
  group/cluster headings, and display. Preserve sorting and grouping values.
- `tests/systura_fixtures.py`, `tests/systura_viewer_fixtures.py`, and
  `tests/test_systura_*.py`: fixture grouping parameters, result assertions, real
  CLI/service/browser reads, and marker examples. `viewer/tests/`: facet, top-level,
  map, rendering, and keyboard fixtures/selectors. Update executable expectations,
  not closed-task mockups. Semantic-UI entity/intent vocabulary is not grouping.

## Inputs and version boundaries

There is no CLI `--entity` grouping selector or viewer HTTP grouping parameter.
CLI reads select by ID/title/state/revision; viewer model filtering is local browser
state. Rename that local filter key and DOM selector coherently, without inventing
an HTTP parameter or a persisted-filter migration.

Grouping inputs are the directory component, the second column of active/archived
indexes, optional authored declarations, and internal fixture-builder parameters.
Maintenance/init path arguments contain the unchanged directory value. Keep path
constraints and reject attempts to change a record's model through maintenance.

Publication request `version: 1`, `systura-conflicts/1`, recovery-journal schema,
and their existing validation remain unchanged. In particular,
`scripts/systura_publish.py::load_preview` consumes `request` and `token` from a
saved preview, not its outer result contract. It does not validate the outer
`format`. Preserve that input rule: an old saved wrapper is not rejected solely
for its marker; request, token, operation, capture, and proposal checks still apply.
This is not acceptance of `systura/1` read results or a grouping-key alias. New
preview results and all apply results use `systura/2`.

## Required compatibility evidence

- Check all grouping locations above, including null `current.node` with a non-null
  pending record, empty graphs, archived nodes, and retained occurrence metadata.
  Present grouping objects require a string `model`; no `entity` key is emitted.
- At the viewer's supported result-validation boundary, accept `systura/2` with
  `model`; reject missing, null, old `systura/1`, and unsupported markers. Reject
  missing/non-string `model`, `entity` alone, and dual keys whether equal or unequal.
  Exercise node and occurrence-metadata validators. Preserve unrelated extra-field
  handling and literal entity prose. Browser transport must reject unsupported
  successful envelopes and must not attach unsupported CLI-error envelopes as evidence.
- Check the shared marker on reads without grouping fields, previews, writes,
  recovery, and errors. Existing error codes, exit codes, and support limits stay.
- Check unchanged request/conflict versions and validation, including saved-preview
  request extraction. An outer result-marker change must not silently version the
  request or journal, relax token checks, or invalidate a request solely by its wrapper.
