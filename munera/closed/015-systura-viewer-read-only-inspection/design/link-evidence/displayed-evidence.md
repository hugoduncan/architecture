# Link evidence: Displayed evidence

Part of [link evidence](../link-evidence.md).

## Displayed evidence

- **Edge facts:** the status entry fields, as text, from the working-tree status
  read. They include working-state values (revisions, lifecycles, pending flags)
  and the committed revisions that this read reports. Each revision is labeled as
  working or committed.
- **Review question,** shown as information, not as a prompt:
  - Depends on: “Is the source valid and applicable under this target revision?”
  - Addresses: “Is this decision appropriate for this requirement revision?”
  Add: “This viewer records no judgment.”
- **Endpoints:** each endpoint shows its revision and lifecycle from its head node
  read (read 2 or 3), and its pending flags from the status entry. Each value
  shows its read and state. A pending endpoint shows “Uncommitted changes;
  committed content shown”. When the head read is unavailable, the endpoint shows
  no committed revision or lifecycle. When no single status entry exists, it shows
  no pending flags. The edge facts show the working-state lifecycles of the status
  entry. Lifecycles are not compared. After an uncommitted retirement of an
  endpoint, the two lifecycles differ, and both show with their reads.
- **Source definition:** literal text. Note: “Authored review notes are part of the
  definition text. The viewer does not classify them.”
- **Retained basis:**
  - No single status entry: “Basis unavailable: no single status entry for this edge.”
  - No pin: “No pin. There is no retained basis to compare.”
  - Read error, for example `revision-unavailable` or `known-conflict`: “Basis
    unavailable”, with the CLI error.
  - One occurrence: show it.
  - Several occurrences: list each with its commit count and commits in a
    disclosure. Require an explicit choice. Show no basis text before the choice.
    Never select one by default.
  - `exact_available` false: “Exact content unavailable for this occurrence.”
- **Current committed target:** literal text from the target head read. If no
  committed revision exists, state it.

## Comparison layout

Show the basis and current panes side by side at wide widths, and stacked at
narrow widths. Each pane heading states its role and identity: “Retained basis —
TGT@PIN, occurrence k of n” and “Current committed — TGT@N”. Each pane has its own
`data-role` hook and visible label. No computed diff is shown. The developer can use
Git tools for exact diffs. Basis text never appears in the current pane, and current
text never appears in the basis pane.
