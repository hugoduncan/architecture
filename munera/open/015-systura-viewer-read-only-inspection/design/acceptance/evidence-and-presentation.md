# Acceptance: Evidence and presentation

Part of the [acceptance criteria](../acceptance.md). The evidence rules there apply
to each item.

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
   evidence status read shows “Evidence incomplete” and starts no basis read. With
   no repository change, two same-revision occurrences, and occurrence 2 chosen,
   “Inspect evidence” for the same edge runs reads 1–4 again and keeps occurrence 2.
   “Inspect evidence” for another edge removes the earlier evidence and occurrence
   choice before its reads return: while the entry barrier holds its read 1, no
   content of the earlier edge shows. An
   adverse note in source text stays visible beside a fresh edge. No confirmation
   control or write route exists.
7. **Semantic presentation.** With no repository change between reads, one
   proposition shows the same ID, revision, lifecycle, and pending state in its
   overview, list-item, and detail representations in the selected-state regions
   (proposition list and detail), in each selected state. With working state
   selected, each fixed-state part shows one state label at its start (see
   [read-state label](../semantic-presentation/representation-selection.md#read-state-label)):
   the edge facts `working`, the evidence source and current panes `head`, and the
   retained-basis part (basis occurrence list and basis pane), the retained-history
   list, and the historical text `retained`. A `retained` label shows only when the
   read of its part has started for the latest change that loads the part, or the
   part keeps an earlier result. While the item 6 entry barrier holds read 1 of a
   first evidence open, the edge facts block shows `working` with `data-state`
   `loading`. The source, current, and retained-basis parts each show only
   “Waiting for earlier reads.”, with no block. During a Refresh after a good
   evidence load, while the barrier holds read 1, the retained-basis block shows
   the kept basis with its stale label, “Waiting for earlier reads.”, and
   `data-state` `stale`. On a first
   evidence open with a failed status read, the retained-basis part shows only
   “Basis unavailable: no single status entry for this edge.” Before Load, the
   history disclosure shows only the Load control. Neither has a state label or
   `data-state`. After a good evidence load, an uncommitted edit that removes the
   source pin, and a Refresh, the retained-basis part keeps the earlier basis
   with its stale label, its `retained` block, and `data-state` `stale`. It shows
   “Basis not read again: the status entry has no pin.”, not “No pin. There is
   no retained basis to compare.” The evidence region has no
   region-level state label. Items in the proposition, findings, history, and basis
   occurrence lists show no state label of their own. Each state label is visible
   when its part is visible, without opening a provenance disclosure. Each
   observation block sets `data-state` as the
   [styling hooks](../semantic-presentation/priority-hooks-and-skill.md#styling-hooks)
   rule gives: for example, `failed` for a failed read that keeps an earlier result
   stale, and `stale` for a history list after Refresh. No element sets
   `data-state` to a read state. A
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
