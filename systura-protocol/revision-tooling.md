# Revision and pin operations

Operations are relative to this Git worktree root. Return structured results and
explicit errors. Require validated regular-file catalogs and a stable worktree.
Read operations never modify definitions. Writes require explicit authorization;
no operation invents judgments, stages, or commits automatically.

## Read operations

- **current(ID):** validate committed, staged, and working catalogs. Return identity,
  metadata, lifecycle, current committed revision/reference (null for a new uncommitted
  definition), and pending flag. Unknown IDs fail. Do not represent a pending marker
  or pin as a committed basis.
- **resolve(ID@N, commit?, include-content=false):** follow [historical retrieval](versioning.md).
  Return retained occurrences with provenance, not a guessed single snapshot. If an
  exact full commit is supplied, require that occurrence to match ID/N. Include content
  only when requested. Missing/invalid history fails explicitly.
- **history(ID):** return retained exact definition occurrences and their material
  revision markers, indexed metadata, pins, and commit provenance. Do not reconstruct
  past bases from the current file or assume Git topology orders semantic revisions.
- **report:** apply [freshness reporting](review-reporting.md).

Successful read operations exit 0 when exposed as commands; errors exit 2. A report's
successful exit does not mean its links are fresh or judgments affirmative.

## Recording edits

Perform the [recording procedure](versioning.md) after an explicit materiality judgment.
Tooling may prepare revision/definition/index changes, but must not select materiality
or replacement identities automatically. Require a stable captured input state; preview
changed files and diffs and require explicit apply. Validate the complete proposed
catalog and supported relationship syntax before publication. Preserve unrelated edits.

For a pin update identify source ID, relation, target ID, and the reviewed current
target revision. Accept only Depends on or Addresses and exactly one authored edge.
Require explicit affirmative reconciliation under [local review](relation-aware-reviews.md),
not a number copied from a report. A pending source is allowed only as the proposed
source state explicitly reviewed; the target must be committed and non-pending.
Changing a pin alone does not allocate a source revision. Material source changes
must include the revision/replacement action selected by review.

Serialize cooperating writes and allocation. Recheck captured HEAD and exact input
files/index before publishing; fail and repeat review if they changed. A multi-file
write must retain recoverable before/after states under the [maintenance journal](navigation-maintenance.md)
rules; do not leave an unexplained partially applied catalog. Validate after editing,
inspect the resulting diff, and commit only with authorization. Pending publication
is not durable reconciliation. Locks do not coordinate arbitrary Git/editor actions.

There is no mandatory assess-event operation or event schema. Optional review prose
and evidence live outside relationship assertions; unresolved/adverse issues must be
visible. Git retains exact history. Do not infer approval from current/resolve/report,
rewrite pins during reads, or silently renumber conflicting material revisions.
