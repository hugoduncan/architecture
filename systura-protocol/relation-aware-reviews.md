# Reviews

| Relation | Judgment | Outcomes |
|---|---|---|
| Depends on | Source validity/applicability under target | `valid`, `invalid` |
| Addresses | Decision appropriateness for requirement | `appropriate`, `not-appropriate` |

Neither proves satisfaction; adverse outcomes do not automatically edit, replace,
or retire records. Addresses needs no Depends on assertion.

Review each declared edge when either endpoint version changes, including wording
corrections, Unknown resolution, and lifecycle changes. No basis means unassessed;
changed bases require review. Include retired endpoints. Review of an unchanged
source does not require a definition edit or clear other relationships' reviews.

1. Resolve current committed endpoints using [versions](versioning.md).
2. Judge explicitly; record relation, both endpoint versions, outcome, and explanation
   through [assess](revision-tooling.md). Pending endpoints cannot be assessed.
3. Retain events under the [event schema/integrity rules](review-events.md), including
   previous bases and outcomes. Commit new events separately for durability.
4. Inspect [reports](review-reporting.md) for conflicts, pending evidence, outstanding
   reviews, lifecycle, and removed relationships.

Depends on permits downstream investigation paths, not inferred invalidity. Addresses
reconsideration is direct, never transitive or a validity dependency. Outstanding
reviews prevent unqualified downstream-currency claims. Related to alone asserts no
validity dependence. [Reconsideration rules](evolution-requirements/decision-reconsideration.md)
apply to every requirement version.

Dependency check is not governance approval. Retired-source blocking for a combined
verdict is unspecified; keep those edges visible. Undeclared relationships, discarded
history, authentication, and automatic evidence monitoring remain outside review scope.
