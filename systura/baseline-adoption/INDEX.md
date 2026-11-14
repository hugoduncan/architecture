# Stored-model numbered baseline

## Scope and state

All 63 indexed definitions across Systura, KAOS skill, and task 010, including seven
archived decisions, now carry `Revision: 1`. This is the first numbered baseline of
their current meanings and lifecycle states. No earlier Git state is retroactively
numbered; retirement history and original SHA-based evidence remain in Git.

The starting committed state is `d2cde4e348ea289547750126300c07aaf38109e1`.
Baseline metadata and review notes are representation-only edits, not replacement of
historical choices or authorization to reconcile the independent KAOS view. Historical
D16 citations in task-010 definitions now explicitly name the full Git commit rather
than look like numbered revision references. Assessment JSON remains unchanged.

## Review and pinning boundary

The revision-1 baseline is committed as
`33f57a7304326d75f52912302d645035407868df`. The user authorized committing it and
applying reviewed pins. All target definitions were rechecked against that committed,
clean baseline before preparing the coherent pin-update batch.

Of 112 reviewable edges (76 Addresses, 36 Depends on), 90 affirmative scoped reviews
are now represented by `@1` pins. The remaining 22 unresolved/adverse edges remain
unpinned and explicitly unassessed; their reasons are retained below. No target was
redirected, historical state renumbered, or old assessment outcome automatically
transferred. Pin publication and status-note edits are non-material; all source
revision numbers remain 1, including sources also serving as targets in this batch.

Pins cite the committed target baseline; Git retains their exact subsequent basis
updates. This publication is recorded separately from the baseline. Pin equality
indicates freshness only, not approval, requirement satisfaction, or reactivation of
archived choices. Future uncommitted edits remain pending. Tools remain unchanged.

## Review records

- [Archived decisions](archived-decisions.md): historical choices remain historical;
  current requirement changes prevent blanket affirmation.
- [Active Systura](active-systura.md): 44 affirmative pins, three unresolved.
- [KAOS and task 010](kaos-task-010.md): 31 affirmative pins, three unresolved/adverse.

Across all 112 edges, the 90 individually reconciled candidates have pins; 22 remain
unresolved/adverse. These are scoped judgments, not automated transfers of earlier
assessments. No missing pin was filled merely to clear a report.

## Limits

No automatic numbering of historical states, compatibility adapter, tool implementation,
new review events, semantic replacement, or requirement-satisfaction claim is included.
Existing scripts still implement the old parser/version rules. The logical-edge TSV
remains valid because it stores IDs without pins; do not confuse structural validation
with committed revision availability or a completed relationship review.
