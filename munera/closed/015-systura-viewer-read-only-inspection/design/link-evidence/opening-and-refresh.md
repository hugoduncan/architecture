# Link evidence: Opening and refresh

Part of [link evidence](../link-evidence.md).

## Opening and identity

“Inspect evidence” opens an evidence region for one edge key (source, kind, target).
It is available for every Depends on and Addresses edge from detail or findings.
Opening it does not change the selected proposition or Back history. One evidence
region is open at a time. Endpoint controls in the region select that proposition
in detail. The evidence region stays open.

## Inspect while open

An “Inspect evidence” control can be used while an evidence region is open
([task decision 10](../../task-decisions.md#10-read-open-evidence-again-for-the-same-edge-key)):

- Same edge key as the open region: the region reads its evidence again, as a
  [refresh](#refresh) does. Kept content, the occurrence choice, and failed reads
  follow that section. No other region is read.
- Different edge key: the earlier evidence results and the occurrence choice are
  removed at once, as for Close. The region then shows the new edge key with no
  kept content.

In both cases the change starts new generations for the four evidence regions, so
unsent reads of an earlier Inspect or Refresh are dropped (see
[refresh regions](../read-boundary.md#refresh-regions)).

## Close and focus

Close ([a change](../read-boundary.md#reads-for-each-change)) removes the evidence
region and its results. The opening control is the “Inspect evidence” control of
the latest Inspect, also after an Inspect while open. Its location is detail or
freshness findings. After Close, focus moves to the first of these that applies:

1. The “Inspect evidence” control for the edge key of the closed region in the
   location of the opening control, when that location shows one. If it shows more
   than one, use the first in document order.
2. Otherwise, that location: the detail region or the freshness findings stream.

A location shows a control when the control is rendered and no category filter
hides it. Re-renders replace controls, so the viewer finds the control again by
edge key and location, not by a kept element. For example, after an endpoint
control selects the target, the target detail shows the same edge as an incoming
edge, when its node read has the edge. That edge has its own “Inspect evidence”
control, and that control gets focus.

## Refresh

A full refresh reads the evidence again for the same edge key. It clears the
occurrence choice when the basis read changes the occurrence set. Otherwise it keeps
the choice by commit list. Failed reads, and a basis read that does not run, keep
earlier content only with stale labels ([failure retention](../read-boundary.md#refresh-rules);
kept-basis texts: [read-state label](../semantic-presentation/representation-selection.md#read-state-label)).
A state change does not read the evidence again.
