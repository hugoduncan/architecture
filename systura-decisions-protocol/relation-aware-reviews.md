# Local relationship review

| Relation | Judgment |
|---|---|
| Depends on | Is the source valid/applicable under this target revision? |
| Addresses | Is this decision appropriate for this requirement revision? |

Neither proves satisfaction. Addresses needs no Depends on assertion. Related to,
Affects, Replaces, and Refines have no target-pin review stream.

## Triggers

Review a direct edge when its target pin differs from the target's current revision
or is missing. Include retired endpoints and expose lifecycle. Also review outgoing
relationships when editing their source and when adverse evidence arises, even when
pins match. Matching numbers cannot prove these process obligations were fulfilled.

## Procedure

Apply [pin publication safeguards](revision-tooling.md) before writing review edits.

1. Read the source, pinned basis if present, and current target. Validate identities,
   retained basis, lifecycle, and pending state under [versioning](versioning.md).
2. Judge explicitly. For reconciliation against an unchanged source, require committed
   endpoints without pending changes. For a source-edit review, inspect the proposed
   source as well as committed context; target must be committed and non-pending.
   Treat the result as provisional until source edits and pins are coherently committed.
3. If the source remains suitable, set that edge's pin to the reviewed current target
   revision. Let the review decide whether source edits are material. A basis-only
   confirmation may retain the source's own revision.
4. If material source change is needed, apply revision or logical replacement rules,
   then review the resulting source's outgoing relationships. Its incoming links need
   review only when its material revision changes or replacement requires explicit action.
5. If unresolved/adverse, do not advance a pin as if reconciled. Retain the outstanding
   old or missing basis and record the issue in ordinary prose outside Relationships.
   If the pin already matches, keep the adverse issue visible; do not manufacture a
   mismatch or claim that matching pins clear it. Explicit removal, retirement, or
   replacement may be chosen; none is inferred from a mismatch alone.
6. Apply the judgment only to the selected source/relation/target and record its
   reviewed target revision in the pin. Validate and commit under the
   [adopting policy](../systura-decisions-protocol.md#authorization-policy).
   Uncommitted changes remain pending. Input-change detection and coordination of
   publication are implementation concerns; no separate source-state record or
   review-session mechanism is required.

Do not bulk-copy target numbers to clear a report. Reindex and navigation maintenance
must never supply missing bases, advance pins, or choose replacements. Confirming one
edge does not reconcile another. Keep relevant exact basis changes and judgments in Git.
No separate event format, both-endpoint ledger, or supersession graph is required.
Explanations may document positive judgments; unresolved/adverse issues must be explicit.

## Propagation and limits

For B depends on A and C depends on B, A advancing flags B's old pin. Confirming B and
updating its pin without material change leaves C's pin fresh. Materially changing B
advances/replaces it and exposes review needs for C. Dependency paths aid investigation,
not automatic transitive staleness or invalidity. Addresses is direct, never transitive.
Cycles need explicit local review; no fixed-point completion is guaranteed.

[Reports](review-reporting.md) measure freshness, not approval, satisfaction, or a
combined governance verdict. Retired-source governance blocking remains unspecified.
Undeclared relationships, reviewer authentication, automatic evidence monitoring, and
lost-history recovery are outside scope. Apply [reconsideration](evolution-requirements/decision-reconsideration.md)
to material requirement revisions, not every wording or navigation edit.
