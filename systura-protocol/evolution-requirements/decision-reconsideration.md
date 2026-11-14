# Identify decisions needing reconsideration

When a requirement acquires a new recorded version, identify every decision that
explicitly Addresses it as needing reconsideration against the changed requirement.
No additional Depends on assertion is necessary. This applies to every new
requirement version, including Unknown resolution and wording corrections.

Record the reconsideration outcome and the decision and requirement versions
considered. An earlier review must not silently establish that the decision remains
appropriate for the changed requirement. Without a recorded review basis, report
the relationship as unassessed rather than assuming it has been reviewed.

Reconsideration may confirm the decision without changing its definition. A review
trigger does not establish that the decision is invalid, that the requirement is
satisfied, or that the decision must be replaced. Preserve earlier review bases and
outcomes; completing one review must not silently clear other outstanding reviews.

This concerns direct, explicit Addresses relationships, not inferred or transitive
impact. Addresses retains its meaning of intended contribution to satisfying a
requirement; it does not become a validity dependency. Include every such
relationship and expose endpoint lifecycle status. Unknown: whether outstanding
reviews of retired decisions should block a current-governance check remains a
separate policy question; retirement must not silently exclude these relationships.

## Acceptance cases

- Given D addresses R and a review against R's current version, change R. Identify
  D as needing reconsideration even without a Depends on relationship.
- Separately resolve an Unknown and correct wording in R. Each new recorded
  requirement version triggers reconsideration.
- If several decisions address R, identify each one, including retired decisions,
  with endpoint lifecycle status visible; do not infer the unresolved blocking policy.
- Without a recorded review basis, report the Addresses relationship as unassessed.
- Record that unchanged D remains appropriate against the new R version without
  rewriting D or clearing other outstanding reviews. Retain the reviewed endpoint
  versions, outcome, and earlier review history.
- Changing an unrelated requirement does not trigger reconsideration of D.
- Do not infer requirement satisfaction, decision invalidity, replacement, or
  transitive review completion from either the trigger or a completed review.

The [review commands](../revision-tooling.md) implement the
[relation-aware design](../relation-aware-reviews.md), including Addresses judgments
and direct reconsideration reports. A clean dependency check still does not establish
that Addresses relationships have been reviewed. Acceptance tests establish bounded
behavior, not universal satisfaction or semantic truth; retired-source governance
blocking remains unresolved.
