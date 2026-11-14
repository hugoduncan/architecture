# Review reporting and dependency checks

Validate all [event integrity and retention rules](review-events.md), catalogs,
and authored relationships before reporting. Read relationships from definitions,
not the generated index. Include active and retired sources and targets.

## Status derivation

For each currently authored Depends on or Addresses edge, compute stream tips and
current committed endpoint versions. Apply this precedence:

1. Either endpoint pending: `pending`.
2. Multiple tips: `conflicting-assessments`.
3. No tip: `unassessed`.
4. A tip's source or target commit differs from the current version:
   `needs-review` for Depends on, `needs-reconsideration` for Addresses.
5. Matching commits: `reviewed` for an affirmative outcome, otherwise `invalid`
   or `not-appropriate` according to the relation.

Keep event durability separate from this status. A matching uncommitted event may
produce `reviewed`, but its tip ID must appear as uncommitted evidence and cannot
make a dependency check clean.

For each non-reviewed dependency, report `affected_paths` beginning with
`[source, target]`. Repeatedly prepend sources depending on the path's first ID;
never repeat an ID within a path. Include active and retired dependency sources.
Reviewed dependencies have no affected paths. Addresses has no transitive traversal.
Paths expose investigation scope, not automatic invalidity of every dependent.

## Relation-aware report

Return an object containing:

- `scope: "relation-aware-reviews"` and `head`: captured full HEAD commit.
- `pending`: IDs differing between HEAD and staged or working catalogs.
- `assessment_count`: number of loaded events.
- `assessment_changes_pending`: true when loaded event IDs differ from committed
  evidence or the assessment directory has staged, working, or untracked changes;
  ignored untracked events count too.
- `dependencies` and `reconsiderations`: current Depends on and Addresses entries.
- `inactive_dependencies` and `inactive_reconsiderations`: typed
  `[source, relation, target]` triples no longer asserted, drawn from loaded reviews
  and every catalog in HEAD ancestry, including never-assessed historical assertions.
- `retired_source_governance_blocking: "unresolved"`.

Each current entry contains `source`, `relation`, `target`, derived `status`,
`source_status` and `target_status` (`active`/`retired`), current committed
`source_ref` and `target_ref` (null for uncommitted new endpoints), `assessments`
(tip IDs), and `uncommitted_assessments` (tip IDs absent from HEAD evidence).
Only dependency entries include `affected_paths`. Use history to retrieve prior
bases and outcomes. Typed inactive entries preserve relation identity.

Report has no global `clean` field or governance approval. If exposed as a command,
exit 0 for any valid report, including outstanding needs, and 2 for errors. Do not
use exit 1 as a review-needs gate for this operation.

## Dependency-only check

Return `scope: "depends-on"`, the same common `head`, `pending`, `assessment_count`,
and `assessment_changes_pending` fields, and dependency entries without `relation`,
endpoint reference fields, or `uncommitted_assessments`. Retain lifecycle, status,
tip IDs, and affected paths.

Return `inactive_assessed_or_committed_edges` as source/target pairs from loaded
dependency reviews or the HEAD catalog that are absent from current authored edges.
Unlike the relation-aware report, this projection does not enumerate every historical
never-assessed assertion.

Set `clean` true only if there are no pending propositions, no pending assessment
changes, and every current dependency has status `reviewed`. Validate all event
integrity even when events concern Addresses. Addresses needs alone do not change
this dependency verdict. If exposed as a command, exit 0 for clean, 1 for outstanding
or pending state, and 2 for operational errors.

## Interpretation

A clean dependency check does not establish Addresses reconsideration, requirement
satisfaction, semantic truth, or governance approval. Unknown: whether outstanding
reviews of retired sources should block a combined governance verdict. Keep their
reviews visible and do not supply that combined verdict under this protocol.
