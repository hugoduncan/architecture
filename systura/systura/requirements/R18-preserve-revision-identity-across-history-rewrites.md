# R18 Preserve Revision Identity Across History Rewrites

Revision: 1

## Subject

Material revision identity, historical retrieval, and relationship bases across Git rewrites.

## Required outcome or constraint

Rebase, amend, merge, or cherry-pick without changing a proposition's governing
meaning must not alone change its revision identity or make its relationship bases
stale. Non-material edits may share one revision, including reviewer-confirmed pin
updates. A revision identifies materially unchanged meaning, not byte-identical text.

Material changes require revision or replacement; materially conflicting meanings
must not share one identity. Retirement and restoration are distinct revisions even
when text is restored. Semantic classification requires review, not automatic byte
comparison. Matching revisions do not establish approval or satisfaction.

Retain required historical content and exact basis edits in Git. Missing or conflicting
material revisions fail explicitly. A numbered reference can identify multiple exact
document states of the same material revision; exact-state retrieval must expose those
occurrences or require additional provenance, never silently choose one. Numbered
identity does not promise recovery of states discarded by destructive squashing.

## Rationale/source

The user selected readable revision numbers independent of commit SHAs, then selected
review-controlled propagation. Git remains the exact historical store; non-material
review-basis edits must not force new material identities or duplicate snapshot storage.

## Satisfaction criterion

- Rebase, amend an unrelated ancestor, merge, and cherry-pick unchanged material
  revisions. Preserve their identity and pin freshness despite different commit SHAs.
- Review a basis-only edit as non-material. Retain the source number while Git retains
  before/after document states; an exact audit lookup does not silently collapse them.
- Resolve a merge conflict with material change. Require a new revision or replacement;
  distinguish that from non-material text differences sharing a revision.
- Squash while retaining required states through refs: retrieve the revisions and
  exact states. Discard the only occurrence of an intermediate state: report it missing.
- Retire and restore separately: advance revisions despite identical restored text.
- Detect a reported material identity conflict without choosing by branch, timestamp,
  or largest number. Do not claim automated semantic-equivalence verification.

These are acceptance scenarios, not implemented or verified behavior.

## Relationships

- Related to: [R6 — Detect Outdated Information](R6-detect-outdated-information.md)
- Related to: [R7 — Minimize Mechanical Maintenance](R7-minimize-mechanical-maintenance.md)
- Related to: [R8 — Keep References Compact](R8-keep-references-compact.md)
- Related to: [R10 — Identify Decisions Needing Reconsideration](R10-identify-decisions-needing-reconsideration.md)
