# Link evidence

## Purpose

Show the VIEW-R6 evidence for one reviewable edge without recording a judgment.
The view prepares the later write task but adds no confirmation, eligibility
verdict, or write.

## Opening and identity

“Inspect evidence” opens an evidence region for one edge key (source, kind, target).
It is available for every Depends on and Addresses edge from detail or findings.
Opening it does not change the selected proposition or Back history. One evidence
region is open at a time. Close ([a change](read-boundary.md#reads-for-each-change))
returns focus to the control that opened it.
Endpoint controls in the region select that proposition in detail. The evidence
region stays open.

## Reads

Evidence uses fixed states, independent of the state selector:

1. `status --state working -- SRC`: the entry for the edge key gives status, reason,
   pin, revisions, committed revisions, lifecycles, and pending flags.
2. `node --state head --content -- SRC`: committed source definition.
3. `node --state head --content -- TGT`: current committed target definition.
4. `resolve --content -- TGT@PIN`: retained basis occurrences, only when a pin exists.

Read 4 starts after read 1 returns, because PIN comes from the status entry.

The region states: “Endpoint revisions and lifecycles, the source definition, and
the current target come from the committed (HEAD) reads. Edge facts and pending
flags come from the working-tree status read.”

Read 1 must give exactly one entry with the edge key. Otherwise, reads 2 and 3 still
run, read 4 does not run, the basis is unavailable, and the agreement result is
“Evidence incomplete”. The region shows the reason and does not choose an entry:

- Read 1 failed: the CLI error.
- No entry with the edge key: “Edge not found in this status read”. Do not claim removal.
- More than one entry with the edge key: “Ambiguous edge in this read”.

## Agreement check

Compare the values that several reads supply. Compare values only; this is not a
model rule. A commit between reads that changes no compared value, or a changed
HEAD alone, does not cause disagreement (VIEW-D2).

| Value | Compared reads |
|---|---|
| Source committed revision | status entry vs source head node |
| Target committed revision | status entry vs target head node |
| Pin | status entry vs the outgoing edge with the same edge key in the source head node |
| Edge key | status entry vs the source head node outgoing edges |

The status entry gives the pin of the working-state source. The source head node
gives the pin of the committed source. These pins can differ when the source is
pending. Two absent pins (`null`) agree.

A row is unavailable when the status entry or the compared head node read is
unavailable. The edge key row disagrees when the status entry exists and the source head node
has no outgoing edge with that edge key. The pin row is then unavailable.

The basis read is not part of the agreement check. Contract validation requires
its result to have the requested ID and revision (see [read boundary](read-boundary.md)).

The agreement result is one of these:

1. “Evidence disagrees”, when at least one row disagrees.
2. “Evidence incomplete”, when no row disagrees and at least one row is unavailable.
3. “Evidence reads agree on revisions and pin.”, when all rows agree. Add: “This
   does not prove identical text or approval.”

For “Evidence disagrees” and “Evidence incomplete”, list each value with its read
and provenance, and offer Refresh. Never select one of the values.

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

## Refresh

A full refresh reads the evidence again for the same edge key. It clears the
occurrence choice when the basis read changes the occurrence set. Otherwise it keeps
the choice by commit list. Failed reads, and a basis read that does not run, keep
earlier content only with stale labels ([failure retention](read-boundary.md#refresh-rules);
kept-basis texts: [read-state label](semantic-presentation/representation-selection.md#read-state-label)).
A state change does not read the evidence again.
