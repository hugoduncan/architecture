# Acceptance

This document is part of the [task 015 design](../design.md).

Each item needs real CLI, process, HTTP, or browser evidence, as applicable. Use
temporary Git repositories without mocks. A browser test must prove a new
observation, not an unchanged old display.

1. **State and provenance.** Switch between working and HEAD. Each observation shows
   its state. A staged-only edit is pending in working state. A new uncommitted
   proposition has no committed reference. Graph, findings, and detail show separate
   provenance.
2. **Filters and overview.** Filter by entity, type, and lifecycle with search.
   Visible, total, and hidden counts are correct. A proposition that two active
   filters exclude adds to both hidden counts. Omit retired records, see the
   omitted count, then restore them. Find an isolated proposition by ID and by title.
   Each model-summary entity, type, and lifecycle count applies its filter.
   A proposition pending in both `index` and `working` adds to both counts, and
   “Not pending” counts the propositions with no pending state. Pending-state
   counts are not controls. A search-hidden endpoint shows “Hidden by
   current filters”. The neighborhood diagram shows two kinds between the same
   endpoints as two edges and has a text alternative.
3. **Relationships.** Distinguish hidden-by-filter, not-in-loaded-graph, missing
   reviewable pin, and non-reviewable kind. Refines reads as child-to-parent. A
   dependency cycle can be explored, and no automatic traversal occurs.
4. **Findings.** One fixture repository shows these distinct cases, possibly in
   different states (commits or working-tree changes): a structural error,
   unassessed, stale, fresh, a pending endpoint, and unavailable history. One
   successful `status --all` read shows unassessed, stale, fresh, and
   pending-endpoint entries. Unavailable history and the structural error fail whole
   reads and use their own states. With unavailable history, “Freshness
   unavailable” shows the attributed edge and no partial counts. With an
   uncommitted malformed pin (`ID@x`), in both selected states, the structural
   region shows “Structural findings unavailable” with the `invalid-catalog` error,
   its `error` diagnostic, and no counts. Other reading regions, history and
   evidence included, show their failed reads, not empty data. Each category
   count goes to its items and shows hidden counts. CLI totals are not controls.
   Facet filters and search leave the findings lists unchanged. For A ← B ← C, a
   change to A flags only B. Refines has no freshness. Successful validation shows
   no approval text.
5. **Detail freshness and history.** Outgoing reviewable edges show the status from
   `status ID`. A failed status read leaves the node-read relationships visible.
   Retained history lists occurrences and shows a selected revision as literal text.
6. **Link evidence.** A stale Depends on edge and a stale Addresses edge show their
   different review questions. A target with several same-revision exact states
   needs an explicit occurrence choice and shows commit provenance. Basis and current
   panes stay distinguishable at all widths. A pending endpoint shows as pending. A
   startup known-conflict file produces a displayed `known-conflict` error. A
   new target revision committed after read 1 and before read 3 shows “Evidence
   disagrees”, with each value. A commit between the same reads that changes no
   compared value, for example to an unrelated proposition, shows “Evidence reads
   agree on revisions and pin.” The test places the commit with the task-014
   entry barrier (`tests/systura_viewer_barriers.py`): `ReadAdapter.cli` is a
   test-owned script that pauses each read before the real CLI. The test
   identifies read 3 by its CLI arguments, commits while read 3 waits, then
   releases it. The test adds no service route or option. A
   pending source with a changed pin shows the pin row as disagreeing. A failed
   evidence status read shows “Evidence incomplete” and starts no basis read. An
   adverse note in source text stays visible beside a fresh edge. No confirmation
   control or write route exists.
7. **Semantic presentation.** With no repository change between reads, one
   proposition shows the same ID, revision, lifecycle, and pending state in its
   overview, list-item, and detail representations in each selected state. A
   committed, non-pending proposition shows the same values in its review
   representation, where each revision, lifecycle, and pending value shows its read
   and state. After an uncommitted retirement of an
   endpoint, the evidence endpoint shows the committed lifecycle from the head
   read. The edge facts show the working lifecycle from the status read and label
   each revision as working or committed. With working state selected, a
   proposition with a pending revision change shows its working revision in the
   detail region and its committed revision in the evidence region, each with its
   state. Normal evidence and history
   display shows no fallback. A nested override does not change sibling regions. A
   priority change does not change any meaning field. An unsupported intent shows
   the fallback and a diagnostic.
8. **Failures and ordering.** Each region keeps its last good result only with a
   stale label after a failed read. Late responses do not replace newer state. New
   reads show CLI errors, including `writer-busy`, `recovery-required`, `timeout`,
   `invalid-conflict`, and `incompatible-output`. A missing known-conflict file
   does not stop startup; reads show `invalid-conflict`. A relative known-conflict
   path resolves against the service's current directory.
9. **Safety.** New parameters reject injection and invalid values before a CLI
   starts. Hostile historical text stays inert. New routes follow the task-014 HTTP
   policy. Large revisions, pins, and history numbers display exactly.
10. **Basic accessibility.** New controls work by keyboard with visible focus and
    labels. States show as text. A narrow layout reaches all information and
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
