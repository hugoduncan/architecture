# Acceptance: Exploration and findings

Part of the [acceptance criteria](../acceptance.md). The evidence rules there apply
to each item.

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
   unavailable” shows the attributed edge and no counts from the failed read.
   Structural error sequence: in a good working state, select a proposition, load
   its history, and open evidence for one of its pinned reviewable edges. Add an
   uncommitted malformed pin (`ID@x`), then Refresh. Each region that reads shows
   its `invalid-catalog` failure, no data from it, and its earlier result only as
   stale. Evidence read 4 does not run, and the earlier basis stays only as stale.
   The structural region shows “Structural findings unavailable”, the error, and
   its `error` diagnostic. History stays stale and unread. Its Load control and
   the stale “Inspect evidence” controls stay available; Load shows a failed read.
   Switch to HEAD: the selected-state regions fail again. Each failure shows
   requested state `head` and reported state `working`. Each region keeps its
   earlier `working` result only as stale, labeled `working`. History and
   evidence are not read again and keep their display.
   Each category count goes to its items and shows hidden counts. CLI totals are
   not controls. Facet filters and search leave the findings lists unchanged.
   Category filter sequence: filter the structural stream by `incomplete`, add
   the pin of the last incomplete reviewable edge in the working tree, then Refresh. The filter stays, the
   list states that `incomplete` is not in this read, and it shows the valid
   empty text, not “No items match this filter”. Filter the freshness stream by a
   status, then make that status count 0 while other entries remain, and Refresh:
   the count shows 0, and the list shows “No items match this filter” with its
   counts. Both filters stay after a state change. For
   A ← B ← C, a change to A flags only B. Refines has no freshness. Successful
   validation shows no approval text.
5. **Detail freshness and history.** Outgoing reviewable edges show the status from
   `status ID`. A failed status read leaves the node-read relationships visible.
   Retained history lists occurrences and shows a selected revision as literal text.
