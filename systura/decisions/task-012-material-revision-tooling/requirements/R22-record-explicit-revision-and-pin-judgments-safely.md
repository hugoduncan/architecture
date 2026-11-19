# R22 Record Explicit Revision and Pin Judgments Safely

Revision: 1

## Subject

Preview-first authoring of material revisions and reviewed target bases.

## Required outcome or constraint

Require explicit caller materiality/affirmative-reconciliation input, not inferred
approval. New IDs start at 1; advancing an existing material/lifecycle revision uses
the next unused number above retained allocations under serialization. Non-material
source edits and pin updates can retain N. Reads/reindex never allocate. Pin updates
identify one source/relation/target and explicit reviewed current target revision;
target must be committed and non-pending. A pending source is allowed only as the
exact proposed state explicitly reviewed. Respect established replacement rules;
never choose new logical IDs or silently renumber conflicting meanings.
Preview diffs; require explicit apply and revalidate captured input tokens under a
shared writer lock. Recoverable multi-file publication preserves unrelated work;
no staging/commit, event creation, prose editing, or automatic re-review.

## Rationale/source

Its captured-input publication and explicit pin judgments specialize safe writes and reconciliation.

Task 012 implements the material-revision/pinned-link protocol selected by D21–D24.
This is a task-owned implementation obligation, not a new general protocol rule.
The cited committed decision bases were inspected for this allocation; the task
record is implementation design, not conformance evidence. Changed records remain
pending until committed; product traceability does not imply parent satisfaction.

## Satisfaction criterion

- Prove preview writes nothing; apply refuses changed HEAD, refs relevant to allocation,
  staged entries, or exact files since review. Two writers cannot allocate/publish together.
- Refuse automatic target-number defaults and pending targets; reject nonexistent or
  duplicate selected edges and non-reviewable kinds. Pin-only publication retains source N.
- Respect allocations on other retained refs and pending allocations; repeated preparation
  must not accidentally allocate twice for one proposed revision.
- Invalid proposed catalog produces no definition writes; interrupted multi-file writes
  remain recoverable; recovery refuses later unrelated edits and active-writer contention.
- Explicit reports of unresolved material identity conflicts block affected writes;
  no byte-hash check claims to prove semantic equivalence or discover every such conflict.

## Relationships

- Depends on: [D21@1 — Use Per-proposition Revision Numbers](../../systura-decisions-protocol/decisions/D21-use-per-proposition-revision-numbers.md)
- Depends on: [D22@1 — Use Revision-pinned Links for Local Review](../../systura-decisions-protocol/decisions/D22-use-revision-pinned-links-for-local-review.md)
- Depends on: [D23@1 — Require Proposition Fields and Revision Metadata](../../systura-decisions-protocol/decisions/D23-require-proposition-fields-and-revision-metadata.md)
- Depends on: [D24@1 — Pin Reviewable Relationship Target Revisions](../../systura-decisions-protocol/decisions/D24-pin-reviewable-relationship-target-revisions.md)
- Refines: [CLI-R11 — Apply Explicit Changes Against Reviewed Inputs](../../systura-cli/requirements/CLI-R11-apply-explicit-changes-against-reviewed-inputs.md)
- Refines: [CLI-R13 — Report and Reconcile Direct Relationship Bases](../../systura-cli/requirements/CLI-R13-report-and-reconcile-direct-relationship-bases.md)
