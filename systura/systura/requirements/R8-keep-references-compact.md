# R8 Keep References Compact

Revision: 1

## Subject

Authored references to propositions, material revisions, and exact historical states.

## Required outcome or constraint

References must be compact without sacrificing clear identity or historical retrieval.
Do not require repeated titles, paths, or metadata recoverable from retained repository
information. Distinguish a material revision from an exact document state: one revision
may include several non-material edits or review-basis updates. A compact revision
reference need not identify one byte-exact file.

Missing, invalid, or materially conflicting revision identities must fail explicitly.
A revision reference must not silently designate a different material revision as the
repository evolves. Exact-content or exact-review-basis requests must expose retained
occurrences or request exact provenance rather than silently choosing one. Exact Git
citations are permitted for audit without becoming ordinary revision identities.

## Rationale/source

The user selected readable per-proposition sequence numbers and links pinned to target
revisions. Local non-material edits may retain revision numbers; Git supplies exact
history without requiring commit SHAs in every authored relationship.

## Satisfaction criterion

- Resolve a compact logical-ID/revision reference without an authored path or title.
- Permit multiple non-material exact states within that material revision; expose
  provenance when historical content or a previous relationship basis is requested.
- Reject missing, invalid, or materially conflicting revisions; never substitute the
  latest different revision or pretend a revision reference is a unique exact snapshot.
- Move/rename a current definition without changing meaning: historical exact-state
  lookup uses retained indexes, not manual repair of every revision citation.
- Request an exact audit state with Git provenance and retrieve it when retained.
  Report unavailable provenance explicitly. Ambiguous abbreviated Git citations may
  be lengthened only from verified evidence of the original commit.

No minimum character count, measured saving, or migrated implementation is claimed.

## Relationships

- Related to: [R7 — Minimize Mechanical Maintenance](R7-minimize-mechanical-maintenance.md)
- Affects: [Q1 — LLM Context Usage](../qualities/Q1-llm-context-usage.md)
- Affects: [Q2 — Maintenance Cost](../qualities/Q2-maintenance-cost.md)
