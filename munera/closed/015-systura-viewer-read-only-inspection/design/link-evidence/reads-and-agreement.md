# Link evidence: Reads and agreement

Part of [link evidence](../link-evidence.md).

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
its result to have the requested ID and revision (see [read boundary](../read-boundary.md)).

The agreement result is one of these:

1. “Evidence disagrees”, when at least one row disagrees.
2. “Evidence incomplete”, when no row disagrees and at least one row is unavailable.
3. “Evidence reads agree on revisions and pin.”, when all rows agree. Add: “This
   does not prove identical text or approval.”

For “Evidence disagrees” and “Evidence incomplete”, list each value with its read
and provenance, and offer Refresh. Never select one of the values.
