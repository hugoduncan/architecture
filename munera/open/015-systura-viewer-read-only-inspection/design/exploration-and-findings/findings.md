# Exploration and findings: Findings

Part of [exploration and findings](../exploration-and-findings.md). The task-014
exploration rules apply.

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
[failure retention rule](../read-boundary.md#refresh-rules). Freshness fails, for
example, on `revision-unavailable` or `known-conflict`. A
structural error fails `validate` and every other read (see
[catalog errors](../read-boundary.md#catalog-errors)).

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

**Category filters across reads.** A category filter is disposable browser state.
An active category filter stays active after a Refresh and after a state change,
whatever the read result. Only a user action changes or removes it. Items are the structural
diagnostics or the freshness entries. After a successful read:

- A severity that is not in the new `validate` read has no count. The filter
  stays, and the list states: “Severity S is not in this read.”
- A freshness status always has a count, which can be 0.
- If the stream has items but the filter matches none, the list shows “No items
  match this filter”, the visible, total, and hidden counts, and the control that
  restores the full list.
- If the stream has no items, the list shows the valid empty result: for
  `validate`, the no-diagnostics text above; for `status --all`, “status reported
  no relationship freshness entries.” It does not show “No items match this filter”.

After a failed read, the filter stays, and the list follows the
[failure retention rule](../read-boundary.md#refresh-rules).
