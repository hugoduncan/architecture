# R23 Preserve Pins Through Navigation and Lifecycle Maintenance

Revision: 1

## Subject

Pin-aware title/path repair, index generation, retirement, and restoration.

## Required outcome or constraint

Repair supported canonical ID@N labels and paths while preserving logical targets
and N, including archived incoming links. Preserve missing pins and free-form labels,
standalone exact citations, examples, and external URLs. Unsupported affected syntax
fails explicitly. Reindex does not allocate, fill bases, or approve. Non-material
navigation repair may retain source revisions after caller review. Each retire/restore
transition allocates a new revision for that proposition only; repaired sources do not
cascade. Preserve shared lock, journal/recovery, preview/apply, and no-commit safeguards.

## Rationale/source

Its pin-preserving repair and lifecycle allocation specialize navigation maintenance.

Task 012 implements the material-revision/pinned-link protocol selected by D21–D24.
This is a task-owned implementation obligation, not a new general protocol rule.
The cited committed decision bases were inspected for this allocation; the task
record is implementation design, not conformance evidence. Changed records remain
pending until committed; product traceability does not imply parent satisfaction.

## Satisfaction criterion

- Rename/move targets with pinned/unpinned active and archived incoming links: preserve
  pins and identities, derive correct paths/titles, and leave standalone citations intact.
- Retire then restore identical text in separate commits: allocate distinct revisions;
  incoming pins remain old and become stale, rather than being advanced automatically.
- Test collisions, missing old index, malformed catalog, unsupported Markdown, symlink
  escape, preview nonmutation, interrupted apply, and guarded recovery.
- Reindex is idempotent; generated TSV remains sorted logical triples with diagnostics
  for incomplete bases; no new pin column or authoritative duplicate metadata.

## Relationships

- Depends on: [D21@1 — Use Per-proposition Revision Numbers](../../systura-decisions-protocol/decisions/D21-use-per-proposition-revision-numbers.md)
- Depends on: [D24@1 — Pin Reviewable Relationship Target Revisions](../../systura-decisions-protocol/decisions/D24-pin-reviewable-relationship-target-revisions.md)
- Refines: [CLI-R12 — Maintain Navigation Without Changing Relationship Bases](../../systura-cli/requirements/CLI-R12-maintain-navigation-without-changing-relationship-bases.md)
