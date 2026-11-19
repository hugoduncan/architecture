# D28 Share Guarded Publication Across All Record Writers

Revision: 1

## Subject

Concurrency, review input capture, revision allocation, and recovery.

## Alternatives

- Add separate locks and ad hoc publication to each operation.
- Reuse one worktree-scoped maintenance journal and writer lock for all mutations.
- Require a daemon/database transaction service.

## Chosen alternative

Use one cooperating writer lock and recoverable before/after journal for revision,
pin, lifecycle, and navigation operations. Extend the existing maintenance boundary;
no separate assessment-store lock for new work. Preview captures HEAD, relevant refs,
staged catalog, and exact read/write input bytes. Apply under the lock rechecks this
capture before writing, validates the complete proposed catalog, and rejects stale
review input. Allocate max retained/pending allocations plus one only when an explicit
advance is selected; new IDs initialize at 1. Reapplying a stale preview cannot allocate
again. Record same-number pending edits only on explicit non-material classification.
Atomic file replacements plus journal recovery are recoverable, not a globally atomic
multi-file transaction. Preserve prior lock/recovery safety and unrelated modifications.
Lifecycle allocation is explicit in retire/restore; reindex and label repair never
advance pins or sources. Caller-reported unresolved material conflicts block affected
writes; no semantic-conflict inference service is introduced.

## Rationale

Pin reconciliation and lifecycle edits now share authoritative files. One serialization/publication boundary avoids competing locks and inconsistent recovery rules.

## Consequences

Arbitrary Git/editor operations remain outside cooperating locks; capture rechecks detect changes but do not provide a universal filesystem transaction. Reject rather than overwrite uncertain state. No automatic staging/commit.

These are task-012 implementation choices, not implemented behavior. Addresses links
remain unpinned/unassessed until their bases receive explicit review; revised targets
are pending. Intended contribution is not approval.
Dependencies on committed general decisions are reconciled within this task's scope.

## Relationships

- Addresses: [R22 — Record Explicit Revision and Pin Judgments Safely](../requirements/R22-record-explicit-revision-and-pin-judgments-safely.md)
- Addresses: [R23 — Preserve Pins Through Navigation and Lifecycle Maintenance](../requirements/R23-preserve-pins-through-navigation-and-lifecycle-maintenance.md)
- Depends on: [D21@1 — Use Per-proposition Revision Numbers](../../systura-decisions-protocol/decisions/D21-use-per-proposition-revision-numbers.md)
- Depends on: [D22@1 — Use Revision-pinned Links for Local Review](../../systura-decisions-protocol/decisions/D22-use-revision-pinned-links-for-local-review.md)
