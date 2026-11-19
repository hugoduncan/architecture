# R24 Replace SHA and Event Interfaces Without Compatibility Layers

Revision: 2

## Subject

Python command boundary and removal of obsolete live assessment semantics.

## Required outcome or constraint

Implement current, resolve, history(ID), freshness report, explicit recording/pinning,
and structural/navigation operations for the new protocol. Add targeted discovery
and a read-only complete graph-data export under R26/R27; these are product-facing
queries, not old event adapters. Keep Python 3.10+ standard
library, Git, explicit worktree selection, JSON operation results/errors, and no hidden
network/service dependencies; Unix advisory locks remain acceptable for writes.
No backward-compatible SHA parser, event-schema adapter, general migration framework,
or old dependency-clean verdict. Existing assessment files are historical data, not
live inputs; leave their bytes untouched. Retire old live event operations and remove
unused event-runtime dependencies. Help/docs must state changed arguments and semantics.

## Rationale/source

Its breaking Python command contract specializes documented, distinguishable operation results.

Task 012 implements the material-revision/pinned-link protocol selected by D21–D24.
This is a task-owned implementation obligation, not a new general protocol rule.
The cited committed decision bases were inspected for this allocation; the task
record is implementation design, not conformance evidence. Changed records remain
pending until committed; product traceability does not imply parent satisfaction.

## Satisfaction criterion

- Reject hexadecimal commit references in ID@N position; decimal-only suffixes mean
  numbers exclusively, never SHA fallback. Full commit is a separate exact selector.
- Reject old assess/event-history/dependency-clean invocations explicitly; do not
  silently route them to fresh or successful empty results.
- Old event files, absent event directory, or malformed historical event JSON do not
  affect new freshness results; no command changes/deletes those files.
- Help and structured query results identify repository, selected state, scope, and
  read/preview/write effects. Search misses are valid empty results; malformed or
  unavailable inputs are errors. Verify discovery/export through an independent caller.
- Verify documented root selection, JSON/error/exit behavior and no implicit Git stage,
  commit, external service, package dependency, or live-record bulk approval.

## Relationships

- Depends on: [D21@1 — Use Per-proposition Revision Numbers](../../systura-decisions-protocol/decisions/D21-use-per-proposition-revision-numbers.md)
- Depends on: [D22@1 — Use Revision-pinned Links for Local Review](../../systura-decisions-protocol/decisions/D22-use-revision-pinned-links-for-local-review.md)
- Depends on: [D24@1 — Pin Reviewable Relationship Target Revisions](../../systura-decisions-protocol/decisions/D24-pin-reviewable-relationship-target-revisions.md)
- Refines: [CLI-R14 — Document and Distinguish Operation Results](../../systura-cli/requirements/CLI-R14-document-and-distinguish-operation-results.md)
