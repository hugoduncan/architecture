# CLI-R5 Direct Review Attention Without Making the Judgment

Revision: 1

## Subject

CLI identification of recorded relationship bases needing local human or agent review.

## Required outcome or constraint

Expose direct Depends on and Addresses links whose target basis is missing, differs
from the current material revision, or cannot be established. Include pending states
and retired endpoints rather than hiding uncertainty. Keep validity/applicability and
decision appropriateness distinct; neither implies requirement satisfaction.

Support recording an explicit caller reconciliation without deciding materiality,
inferring approval from matching numbers, or silently clearing unresolved issues.
A local basis update may retain the source revision. Further review needs propagate
only through materially changed intermediate propositions, not automatically across
an entire dependency chain. Source-originated edits and adverse evidence still need
review even when pins match; the CLI must disclose this detection limit.

## Rationale/source

The user requested a persistent systura-cli model starting with big-picture CLI goals.
This candidate product requirement is derived from the current command responsibilities
and intended protocol behavior, not an assertion that observed implementation choices
are mandatory. See [tooling observations](../tooling-observations.md) for the bounded
inspection and current gaps. Task-012 implementation obligations are separately scoped.

## Satisfaction criterion

- In A → B → C, materially revise A: show B's direct stale basis without declaring
  C stale solely through reachability. Reconcile unchanged B and stop propagation;
  materially revise B and expose C's direct mismatch.
- Show missing, unavailable, pending, stale, and fresh bases without a global approval
  verdict. Keep retired endpoints visible and do not choose their governance policy.
- An explicitly authorized basis update preserves unrelated pins and unresolved issues;
  no report or reindex implicitly completes reviews.
- Matching pins do not assert that outgoing source review occurred or evidence is true.

These are proposed acceptance scenarios, not executed evidence or measured benefits.

## Relationships

- Related to: [CLI-R1 — Operate Systura Models Reliably from the Command Line](CLI-R1-operate-systura-models-reliably-from-the-command-line.md)
