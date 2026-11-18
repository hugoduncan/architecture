# Acceptance: Failures, safety, and handoff

Part of the [acceptance criteria](../acceptance.md). The evidence rules there apply
to each item.

8. **Failures and ordering.** After a failed read, each region keeps its last good
   result only with a stale label, unless that result is for another proposition,
   historical revision, or edge key. A failed detail read for a newly selected
   proposition shows no detail of the earlier one. Late responses do not replace
   newer state. When the page opens, the CLI reads run in this order, all in
   working state: graph, validate, status --all. With evidence closed, the item 6 entry barrier holds the graph read
   of a Refresh, and the user selects another proposition. The CLI reads then run
   in this order: graph, validate, status --all, then node and status for the new
   proposition. No detail read for the earlier proposition runs. While the
   barrier holds read 1 of a first evidence open, the user closes the evidence
   region, and the test then releases read 1. Read 1 runs, its response shows
   nowhere, and evidence reads 2–4 do not run. With its history list and a
   historical text loaded, a click on the selected proposition in the list runs
   node and status for it again. The history list and historical text stay
   without a stale label, and Back history does not change. New reads show CLI errors, including `writer-busy`,
   `recovery-required`, `timeout`, `invalid-conflict`, and `incompatible-output`.
   A missing known-conflict file does not stop startup; reads show
   `invalid-conflict`. A relative known-conflict path resolves against the
   service's current directory.
9. **Safety.** New parameters reject injection and invalid values before a CLI
   starts. Hostile historical text stays inert. New routes follow the task-014 HTTP
   policy. Large revisions, pins, and history numbers display exactly.
10. **Basic accessibility.** New controls work by keyboard with visible focus and
    labels. States show as text. Close of the evidence region moves focus as
    [Close and focus](../link-evidence/opening-and-refresh.md#close-and-focus)
    states: to the opening “Inspect evidence” control while it shows; for evidence
    opened from the source detail, after an endpoint control selects the target,
    to the “Inspect evidence” control of the same edge in the target detail; when
    a category filter hides the freshness entry that opened the region, to the
    freshness findings stream. A narrow layout reaches all information and
    controls, including evidence.
11. **Preservation and offline operation.** Model files, Git index, and HEAD stay
    unchanged, except for the documented lock file. The bounded offline criterion of
    task 014 passes for the new reads.
12. **Handoff.** Existing CLI and viewer tests pass. The README documents new reads,
    limits, prototype maturity, and evidence with tested versions. Project decisions
    are reconciled and recorded in Systura under their handoff rules. Update these
    derived descriptions of the task-014 read subset to match the implemented read
    boundary and the recorded decisions:
    - `ramora/systura-viewer.md`;
    - the status text in `systura/systura-viewer/INDEX.md`;
    - the “Implemented read boundary” section of
      `systura/systura-viewer/INDEX/integration-boundary.md`;
    - the “Remaining decisions and integration work” section of the same file,
      without comparison layout and occurrence selection once their decisions are
      recorded;
    - `mementum/state.md`.
