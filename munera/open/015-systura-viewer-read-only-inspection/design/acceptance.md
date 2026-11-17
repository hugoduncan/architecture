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
   Visible, total, and hidden counts are correct. Omit retired records, see the
   omitted count, then restore them. Find an isolated proposition by ID and by title.
   Each model-summary count applies its filter. The neighborhood diagram shows two
   kinds between the same endpoints as two edges and has a text alternative.
3. **Relationships.** Distinguish hidden-by-filter, not-in-loaded-graph, missing
   reviewable pin, and non-reviewable kind. Refines reads as child-to-parent. A
   dependency cycle can be explored, and no automatic traversal occurs.
4. **Findings.** One fixture shows these as distinct cases: a structural error,
   unassessed, stale, fresh, a pending endpoint, and unavailable history.
   Unavailable history shows the freshness stream as unavailable, with the
   attributed edge, not partial freshness. Each summary count goes to its items and
   shows hidden counts. For A ← B ← C, a change to A flags only B. Refines has no
   freshness. Successful validation shows no approval text.
5. **Detail freshness and history.** Outgoing reviewable edges show the status from
   `status ID`. A failed status read leaves the node-read relationships visible.
   Retained history lists occurrences and shows a selected revision as literal text.
6. **Link evidence.** A stale Depends on edge and a stale Addresses edge show their
   different review questions. A target with several same-revision exact states
   needs an explicit occurrence choice and shows commit provenance. Basis and current
   panes stay distinguishable at all widths. A pending endpoint shows as pending. A
   startup known-conflict file produces a displayed `known-conflict` error. A
   commit between evidence reads shows “Evidence disagrees”, with each value. An
   adverse note in source text stays visible beside a fresh edge. No confirmation
   control or write route exists.
7. **Semantic presentation.** One proposition shows the same ID, revision, lifecycle,
   and pending state in overview, list item, detail, and review representations.
   A nested override does not change sibling regions. A priority change does not
   change any meaning field. An unsupported intent shows the fallback and a diagnostic.
8. **Failures and ordering.** Each region keeps its last good result only with a
   stale label after a failed read. Late responses do not replace newer state. New
   reads show CLI errors, including `writer-busy`, `recovery-required`, `timeout`,
   `invalid-conflict`, and `incompatible-output`.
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
    are reconciled and recorded in Systura under their handoff rules.

This task does not establish full viewer conformance, approval, or production readiness.
