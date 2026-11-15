# VIEW-R7 Confirm No Source Change for One Outdated Link

Revision: 1

## Subject

The developer judgment that requests a basis-only pin update.

## Required outcome or constraint

Offer an explicit “No source change needed” action for one selected stale Depends on
or Addresses edge. Require committed, non-pending endpoints for this workflow.
Ask whether the source remains valid/applicable under the target revision for
Depends on, or whether the decision remains appropriate for the requirement revision
for Addresses. Show the exact edge and proposed old-to-new pin change.

Require an affirmative local reconciliation and explicit non-material classification
of the basis-only update. Change only the target pin to the reviewed current target
revision. Retain the source revision, logical endpoints, and relationship kind.
Do not bulk-copy pins, infer agreement from opening a view, or update other edges.

Allow cancellation and an unresolved/adverse outcome without advancing the pin.
Require unresolved/adverse findings to be recorded in ordinary review prose outside
Relationships before treating that review as recorded. Preserve existing issues;
a new pin alone does not resolve them. If source meaning must change, stop this
workflow and direct the user to a separate source-edit review.

## Rationale/source

The developer supplies the code and domain knowledge needed for the local judgment;
the viewer presents evidence and records the explicit judgment, not its own semantic
conclusion. The user confirmed this responsibility split.

The user explicitly requested marking outdated links as needing no changes and updating the link version. This refines VIEW-R1 as a target-pin update, not source revision allocation or model approval.

## Satisfaction criterion

- Confirm a stale Depends on edge and a stale Addresses edge using their distinct
  review questions; each proposed diff changes only the selected pin.
- Cancel or record an unresolved judgment; the old pin remains and the issue is visible.
- Pending endpoints, non-reviewable kinds, and source changes cannot use this action.
- Confirming B’s basis after A changes leaves B’s revision and C’s pin to B unchanged.

These are proposed acceptance checks, not implementation or evaluation evidence.

## Relationships

- Refines: [VIEW-R1 — Explore and Review Systura Models](VIEW-R1-explore-and-review-systura-models.md)
