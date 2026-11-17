# Exploration and findings

The task-014 [exploration rules](../../../closed/014-systura-viewer-skeleton/design/exploration-and-observations.md)
remain in force. This document adds to them.

## State selection

One control selects “Working tree” (default) or “Committed (HEAD)”. It applies to
graph, validate, status --all, node, and status ID reads. Every observation panel
shows its state. Pending propositions show their pending states (`index`, `working`)
as text. A proposition with no committed revision shows “No committed reference”.
History and evidence reads keep fixed states and say so.

## Facet filters and counts

Filters: entity, type, and lifecycle. Each is a select with “All” and the values
in the loaded graph. Filters combine with search by AND. The list shows “Showing V
of T”, the number hidden by each active filter and by search, and “Clear all filters”.
Each hidden count is the number of propositions that this filter or search alone
excludes. Counts can overlap, so their sum can exceed T − V. If a selected value is
absent after refresh, keep the filter and state that the value is not in the loaded
graph. Filters never change source data, T, or model-summary counts.

## Overview

**Model summary.** Counts by entity, type, lifecycle, and pending state, over the
whole graph observation. Each entity, type, and lifecycle count is a control that
applies that facet filter. The pending-state counts are `index`, `working`, and
“Not pending”: the propositions whose `pending_states` list contains that value, or
is empty. Pending-state counts are text, not controls. There is no pending filter.

**Neighborhood diagram.** A non-interactive SVG inside the detail region, built
only from the node observation. The selected proposition is in the center column.
Incoming sources are on the left; outgoing targets are on the right. Sort by kind,
then ID. Each edge key is a separate arrow labeled with its kind and pin. The center
node is the `overview` representation of the selected proposition, from the node
observation. Each source and target is an ID label, not a proposition
representation, because node edges supply only source, kind, target, pin, and
reviewable. Do not borrow fields from the graph observation. The layout is
deterministic, with no layout engine and no cap on edge count. A text alternative
states the incoming and outgoing counts and refers to the relationship lists for
navigation. At narrow widths, the diagram can be replaced by a text note; the lists
stay.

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

Each reviewable edge has an “Inspect evidence” control (see [link evidence](link-evidence.md)).

## Findings

A findings region has two separate streams with separate observations.

**Structural (validate).** Show node, edge, reviewable, and incomplete counts from the
CLI. List each diagnostic with severity text, code, message, location and line, and
source, kind, and target where supplied. With no diagnostics, show: “validate reported
no structural diagnostics. This is not approval or satisfaction.”

**Freshness (status --all).** Show counts for `pending`, `unassessed`, `stale`, and
`fresh`, and list the stream diagnostics. Each entry shows source, kind, target, pin,
source and target revisions and committed revisions, lifecycles, pending flags,
status, and reason. Show this note: “Fresh means the pin matches the committed
target revision. It is not approval. Statuses are direct; nothing is propagated.”

**Failed stream read.** Show “Structural findings unavailable” or “Freshness
unavailable” with the CLI error, including any attributed edge, and its
diagnostics. These diagnostics are not findings. Counts and entries follow the
[failure retention rule](read-boundary.md#refresh-rules). Freshness fails, for
example, on `revision-unavailable` or `known-conflict`. A
structural error fails `validate` and every other read (see
[catalog errors](read-boundary.md#catalog-errors)).

**Summaries and filters.** The counts and the filters that they apply:

| Stream | Count | Control |
|---|---|---|
| Structural | node, edge, reviewable, incomplete (CLI fields) | Not a control. CLI totals, shown as text. |
| Structural | diagnostics by severity: one count for each `severity` value in the stream | Shows only the diagnostics with that severity. |
| Freshness | entries by status: `pending`, `unassessed`, `stale`, `fresh` | Shows only the entries with that status. |

The viewer counts the listed diagnostics and entries for these category counts. At
most one category filter is active in each stream. The status filter does not apply
to the freshness stream diagnostics; they stay listed. The facet filters and search
of the proposition list do not apply to findings. Each stream list shows visible,
total, and hidden counts, and a control that restores the full list. Each finding
has controls that select its source or target. Each freshness entry also has
“Inspect evidence”. The viewer does not combine the streams into one status or
verdict.

## Retained history

The detail region has a “Retained history” disclosure with a Load control. A load
reads `history ID`. List each occurrence: revision, title, location, lifecycle,
exact availability, and number of commits. Put the full commit list in a nested
disclosure. Show the number of pre-numbering commits. Selecting a revision reads
`resolve ID@N --content` and shows each occurrence as labeled literal text:
“ID@N, occurrence k of n”. Historical text is always labeled as historical and is
never placed where current detail text appears.
