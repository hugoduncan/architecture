# CLI-R13 Report and Reconcile Direct Relationship Bases

Revision: 1

## Subject

Direct freshness diagnostics and recording a caller-selected review basis.

## Required outcome or constraint

For every declared Depends on and Addresses edge, expose source/target identity,
lifecycle, current revisions, stored pin, and pending state. Distinguish missing bases,
valid mismatches, matching bases, and invalid/unavailable inputs; none means approval.
A reconciliation must select the edge and reviewed current target revision explicitly,
with a committed non-pending target. Preserve unresolved issues and unrelated pins.

Source changes require outgoing review even when pins match. Do not propagate stale
status through an unchanged intermediate revision or automatically interpret adverse
prose as a machine approval state.

## Rationale/source

Direct status and edge-specific reconciliation refine review attention while retaining the boundary between mechanics and judgment.
The user requested a small lower-level set for the CLI goals. This is a product
obligation, not a task-012 allocation or a claim of current tool support.

## Satisfaction criterion

- A → B → C: changing A stales B's pin, not C's automatically; confirming unchanged
  B updates only that basis and does not force B to advance its material revision.
- Missing pin, pending endpoint, mismatch, match, and unavailable history are separately
  observable. Retired endpoints remain visible; no combined governance verdict appears.
- Refuse unrequested pin advancement or a pending target; publication of a reviewed
  pending source remains provisional until committed.

These are proposed checks, not recorded implementation evidence or complete coverage
of the parent goal.

## Relationships

- Refines: [CLI-R5 — Direct Review Attention Without Making the Judgment](CLI-R5-direct-review-attention-without-making-the-judgment.md)
