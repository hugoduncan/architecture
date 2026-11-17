# Semantic presentation: Representation selection

Part of [semantic presentation](../semantic-presentation.md).

## Representation selection (act low)

One function selects the representation from the entity kind and the resolved intent.
Resolved intent = explicit override, else the region default. Supported pairs:

| Entity | Intents |
|---|---|
| Proposition | overview, list-item, detail, review |
| Relationship | overview, list-item, detail, review |
| Finding | list-item, detail |
| Occurrence | list-item, detail |

For an unsupported pair, render the entity's `list-item` representation. Add visible
text: “Unsupported representation: INTENT for KIND; list item shown.” Set
`data-fallback`. Never show an empty region without a reason.

All representations of an entity show the same identity fields. For a proposition,
these are ID, revision, lifecycle, and pending state. For a relationship, these are
the edge key and pin. Representations differ in the fields they add. A
representation shows each shared value as its source observation supplies it and
never changes it.

ID and edge key are the same in all representations (invariant 6). Each displayed
revision, lifecycle, pending state, and pin has one named source observation
(invariant 2). This applies to every entity kind, also occurrences and findings.
Each overview, list-item, and detail representation takes these values from one
observation: the read that supplies its region or nested part. That read has the
state given in [refresh regions](../read-boundary.md#refresh-regions): selected,
`head`, `working`, or retained. The [read-state label](#read-state-label) shows
that state. A failed read gives no representation. The review
representation can take these values from more than one observation. Each value
then shows its read and state (see [link evidence](../link-evidence/displayed-evidence.md#displayed-evidence)).

Values from the same state are the same when no repository change occurs between
their reads. Values from different states can differ, for example the working and
committed revisions of a pending proposition. Each value shows the state and
provenance of its observation, so the difference stays traceable. Source and target labels in the neighborhood diagram are ID
labels, not proposition representations (see
[overview](../exploration-and-findings/state-filters-and-overview.md#overview)).

### Read-state label

Each read shows its state in one observation block. The block contains the
task-014 provenance of the read. The state is visible text in the block. The other
provenance fields can be in a collapsed disclosure inside the block; the state is
not. While its read is in progress, the block shows the requested state. A
failure display is in the same place and shows the reported state beside the
requested state (see [contract validation](../read-boundary.md#contract-validation)).
A stale result keeps its own state label ([failure retention](../read-boundary.md#refresh-rules)).

The block is at the start of the part that its read supplies. Each representation
in that part has the state of the block and shows no state label of its own. This
includes each list item. The only exceptions are the review representation (see
above) and detail freshness entries (see below). A nested part that a different read supplies has its own
block at its start, whatever the state of its region. The parts are the rows of
[refresh regions](../read-boundary.md#refresh-regions):

- Graph: one block for the proposition list and the model summary.
- Findings: one block for each stream.
- Detail: the detail node block is for the literal detail, the relationship lists,
  and the neighborhood diagram. Inside the “Retained history” disclosure, the
  history list and the historical text each have their own `retained` block.
- Evidence: the region has no block of its own. The edge facts have the `working`
  block of read 1. The source pane and the current pane each have a `head` block
  (reads 2 and 3). The retained-basis part (basis occurrence list and basis pane)
  has the `retained` block of read 4.

A part has an observation block only when its read has started for the latest
change that loads the part (see
[execution and ordering](../read-boundary.md#execution-and-ordering)), or the part
keeps an earlier result of its read. Otherwise the part has no read whose state it
can show (VIEW-R4): no block, no state label, and no `data-state`. It shows
only its text that states why no content shows, if any. For example:

- Retained-basis part, when read 4 does not run and no earlier basis for the same
  edge key is kept, for example on a first evidence open: “No pin. There is no
  retained basis to compare.” or “Basis unavailable: no single status entry for
  this edge.” (see [link evidence](../link-evidence/displayed-evidence.md#displayed-evidence)).
- History list, before a Load for the selected proposition: the Load control only.
- Historical text, before a revision is selected in the history list.
- A waiting part, that is, a part whose read for the latest change that loads the
  part is queued, until it starts or is known not to run: “Waiting for earlier
  reads.” The earlier reads can belong to other changes (see
  [execution and ordering](../read-boundary.md#execution-and-ordering)).

A waiting part that keeps an earlier result keeps its block. The result shows with
its stale label and “Waiting for earlier reads.” A change that loads a part removes
its earlier failure display, which is not a kept result.

When read 4 does not run and an earlier basis is kept, the part keeps
its `retained` block with the frame `stale` (see
[styling hooks](priority-hooks-and-skill.md#styling-hooks)). The no-pin and
no-single-entry texts above do not show. Beside the stale
label, the block shows why the basis was not read again:

- Read 1 failed, or it gave no entry or more than one entry with the edge key:
  “Basis not read again: no single status entry for this edge.”
- The single entry has no pin: “Basis not read again: the status entry has no pin.”

With no kept basis, the part has no block and shows the reason text of the list
above, also after an earlier read 4 failure.

Detail freshness entries are inside the relationship entries of the detail node
part. Their status block is separate (see
[detail freshness](../exploration-and-findings/relationships-and-detail.md#detail-freshness)).
If the two blocks show different states, for example when one result is stale from
an earlier state, each freshness entry also shows the state of its read.

In the edge facts, “working” and “committed” beside each revision are field labels
of the one status read, not read-state labels.
