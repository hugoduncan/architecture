# VIEW-R6 Inspect the Evidence for a Local Link Review

Revision: 1

## Subject

The evidence shown before a no-change confirmation.

## Required outcome or constraint

For a selected stale Depends on or Addresses edge, expose the source definition,
retained pinned target basis, current committed target, their revision identities,
lifecycle, pending state, and relevant authored review prose. Permit comparison of
the retained target content with the current content.

A material revision can have several retained exact states. Show their commit
provenance and require explicit occurrence selection when an exact comparison is
ambiguous; do not choose an arbitrary historical file or substitute current content.
Unavailable bases and known identity conflicts block confirmation.

## Rationale/source

Evidence inspection refines VIEW-R1. A target number is not enough for an explicit local judgment, and material revisions do not uniquely identify file bytes.

## Satisfaction criterion

- Review a target with several same-revision exact states and select a retained
  occurrence with visible provenance for comparison.
- Missing history, a known material identity conflict, or a pending target prevents
  confirmation and gives a specific reason.
- Current and historical definitions remain distinguishable throughout the review.

These are proposed acceptance checks, not implementation or evaluation evidence.

## Relationships

- Refines: [VIEW-R1 — Explore and Review Systura Models](VIEW-R1-explore-and-review-systura-models.md)
