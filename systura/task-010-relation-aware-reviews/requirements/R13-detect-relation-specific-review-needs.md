# R13 Detect Relation-specific Review Needs

## Subject

Current review eligibility and currency for every authored reviewable relationship.

## Required outcome or constraint

Use D12/D16's committed first-parent endpoint versions. Either endpoint changing
requires review; pending staged/worktree changes prevent current review recording.
Every new requirement version triggers direct Addresses reconsideration, including
Unknown completion and wording corrections. Read authoritative definitions, not the
cached edge index. Preserve review history and lifecycle visibility.

## Rationale/source

Task 010 operationalizes the selected D16 design (`D16@d493bf3`) for R10,
without changing its governing semantics. This is an implementation obligation
allocated to task 010, not a new general Systura protocol rule.

## Satisfaction criterion

- Unknown completion, wording correction, and decision content change each stale a prior Addresses review.
- Title/path changes, retirement, and identical restoration in separate commits change the basis.
- All decisions addressing the changed requirement appear, including retired sources.
- Unrelated commits and reviews do not revise endpoints or stale unrelated streams.
- Confirm an unchanged decision against a changed requirement without rewriting it or clearing other reviews.
- New, dirty, staged, deleted, or structurally malformed endpoint states cannot receive a current review.
- Removed or retargeted relationships retain separately discoverable typed history.

## Relationships

- Depends on: [D16 — Provide Relation-aware Review Tooling](../../systura/decisions/archived/D16-provide-relation-aware-review-tooling.md)
- Related to: [R10 — Identify Decisions Needing Reconsideration](../../systura/requirements/R10-identify-decisions-needing-reconsideration.md)
