# Exploration and findings: Relationships and detail

Part of [exploration and findings](../exploration-and-findings.md). The task-014
exploration rules apply.

## Relationship labels

For each endpoint in the detail relationship lists, show one list-membership label:

- none, when the endpoint is in the loaded graph and passes the filters;
- “Hidden by current filters”, when it is in the graph but the entity, type,
  lifecycle, or search filter hides it;
- “Not in loaded graph”, when the graph observation does not contain it.

These labels describe the list only and never say “missing” or “broken”. Only a
CLI diagnostic can report a structural problem. The task-014 pin labels, Refines
explanation, and single-step traversal stay.

## Detail freshness

Outgoing Depends on and Addresses edges show the status entry with the same edge
key from the `status ID` observation: status, reason, pin, and committed target
revision. Show the status observation's provenance separately.

- No matching entry: “No freshness entry in status read.”
- The status pin differs from the node pin: show both values and
  “Reads disagree; refresh.” Do not choose one.
- Status read failed: show the error. The relationships from the node read stay.
- Incoming reviewable edges show: “Freshness belongs to source SRC”, with a
  control that selects SRC. Other kinds show “No freshness stream for this kind.”

Each reviewable edge has an “Inspect evidence” control (see [link evidence](../link-evidence.md)).

## Retained history

The detail region has a “Retained history” disclosure with a Load control. A load
reads `history ID`. List each occurrence: revision, title, location, lifecycle,
exact availability, and number of commits. Put the full commit list in a nested
disclosure. Show the number of pre-numbering commits. Selecting a revision reads
`resolve --content -- ID@N` and shows each occurrence as labeled literal text:
“ID@N, occurrence k of n”. Historical text is always labeled as historical and is
never placed where current detail text appears.

## Same-ID selection

A selecting control can name the proposition that is already selected. Examples
are a list click on the selected item, and the source endpoint of evidence opened
from the detail of that source. This is still the change “Select a proposition”
([reads for each change](../read-boundary.md#reads-for-each-change)), with these
results ([task decision 9](../../task-decisions.md#9-read-the-selected-proposition-again-and-keep-its-history)):

- The detail node and detail status reads run again, with new generations for the
  two detail regions.
- Back history does not change.
- The history list and historical text stay as they are. The change starts no
  generation for them and does not mark them stale, so a queued history or
  historical text read for that ID is not dropped.

Only a selection of a different ID removes the history list and historical text.
