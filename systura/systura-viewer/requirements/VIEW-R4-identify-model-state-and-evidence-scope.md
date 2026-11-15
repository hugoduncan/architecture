# VIEW-R4 Identify Model State and Evidence Scope

Revision: 2

## Subject

The provenance and revision scope of displayed model data.

## Required outcome or constraint

Identify the repository, captured HEAD, selected committed or working state, and
complete or restricted scope. Distinguish pending definitions and pins from committed
ones; new uncommitted propositions have no committed reference.

Show data as the last loaded observations, not continuously synchronized repository
state. Results from separate CLI calls need not share one exact snapshot; retain
their provenance and do not present them as an atomic observation. Manual refresh
is sufficient. Imported snapshots are not live repository state.

For a link review, retain the repository/worktree, source ID and material revision,
relationship kind, target ID, existing pin, and current target material revision
shown. Evidence used for that review must agree on these values where applicable.
Historical evidence identifies the pinned revision separately. Mismatched or
unavailable evidence blocks confirmation, not all exploration.

Confirmation is against these material revisions and the selected pin, not exact
file contents. Matching revisions do not prove identical text or approval. Committed
non-material edits, review-note edits, and other pin updates can retain a revision;
the viewer does not guarantee their detection during review. No general session or
shared-capture mechanism is required.

## Rationale/source

Trustworthy exploration and review refine VIEW-R1. The user selected material-revision
and pin agreement instead of exact-snapshot agreement for this prototype. Graph
export alone still supplies neither freshness evidence nor a human judgment.

## Satisfaction criterion

- Load a snapshot and a live working model; each shows its origin and scope.
- Read different source/target revisions or pins in separate results; confirmation
  is blocked until refreshed evidence agrees, without hiding available exploration.
- Commit a non-material text edit with unchanged revisions and selected pin; do not
  claim byte identity or require a shared capture solely because the text changed.
- A staged-only change is visible as pending even when working content matches HEAD.

These are proposed acceptance checks, not implementation or evaluation evidence.

## Relationships

- Refines: [VIEW-R1 — Explore and Review Systura Models](VIEW-R1-explore-and-review-systura-models.md)
