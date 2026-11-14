# R10 Identify Decisions Needing Reconsideration

Revision: 1

## Subject

Local decision review after material changes to requirements explicitly addressed.

## Required outcome or constraint

When a requirement advances its material revision, identify each Addresses
relationship still based on an earlier revision as needing reconsideration. No
additional Depends on assertion is necessary. Requirement changes are reviewed for
materiality; wording corrections and non-material metadata completion need not
advance the revision. Unknown resolution that supplies governing meaning is material.
Ancestry-only rewrites do not trigger reconsideration.

The decision review determines whether the decision remains appropriate. Confirmation
may update its target basis while retaining its own revision. Only material changes
to the decision propagate through its incoming links, using revision or replacement
rules as applicable. An unresolved or adverse review must not be disguised by updating
the pin. A missing basis is unassessed; matching revision numbers establish freshness,
not approval, requirement satisfaction, or completed semantic review.

Review a changed decision's outgoing relationships even when target pins match.
Retain prior bases and exact edits in Git; separate review events are not mandatory.
Optional review explanations may record reasoning. Do not silently clear other links,
infer transitive Addresses effects, or redirect references to replacement decisions.

Include retired endpoints and show lifecycle. Unknown: whether outstanding retired-
source reviews should block a combined governance verdict; freshness alone supplies
no such verdict. Addresses remains intended contribution, not validity dependence.

## Rationale/source

The user selected every explicit Addresses edge for direct reconsideration, then
selected local materiality judgment to stop bookkeeping-only propagation. The target
pin identifies the reconciled basis without requiring a separate assessment ledger.

## Satisfaction criterion

- Given D addresses R@2, materially revise R to 3. Flag that edge without requiring
  a Depends on relationship; include all such decisions and their lifecycle status.
- Confirm unchanged D against R@3. Update the pin without advancing D's revision or
  making incoming links to D stale. Retain the exact basis update in Git.
- If D materially changes, apply revision/replacement rules and expose incoming
  review needs. Do not infer invalidity or satisfaction from that trigger.
- Correct non-material wording in R: permit retaining its revision after review.
  Separately resolve a governing Unknown: advance R and flag old Addresses bases.
- Leave unresolved/adverse reviews visible; do not update pins as if reconciled.
  Missing pins are unassessed, and matching pins do not prove source review occurred.
- Changes to unrelated requirements do not trigger this decision's reconsideration.

## Implementation boundary

D21/D22 select material revisions and pinned-link freshness. The protocol now specifies that design; the
[existing commands](../revision-tooling.md) still implement retired D16's SHA-based,
both-endpoint review-event design, including every-edit triggers. Task 010 records
that earlier scope, not evidence that the new design is implemented.

## Relationships

- Related to: [R6 — Detect Outdated Information](R6-detect-outdated-information.md)
- Related to: [R7 — Minimize Mechanical Maintenance](R7-minimize-mechanical-maintenance.md)
- Affects: [Q2 — Maintenance Cost](../qualities/Q2-maintenance-cost.md)
