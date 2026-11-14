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

There are 112 reviewable edges (76 Addresses, 36 Depends on). All remain unpinned
and explicitly unassessed. No numbered target is committed yet. The protocol requires
a committed, non-pending target for pin publication; working-tree baseline numbers
are not durable reconciliation. No pins were inferred from old event outcomes or
copied from current numbers to make a report look complete.

This is a valid incomplete representation, not a fully reconciled model. Every source
with reviewable links points here. The review findings below are provisional and do
not override pending state or existing adverse findings. After an authorized baseline
commit, recheck target/source inputs and publish pins only for explicitly reconciled
edges. Unresolved edges stay unpinned with their issues visible. Commit pin edits only
with authorization; non-material basis updates may retain source revision 1.

## Review records

- [Archived decisions](archived-decisions.md): historical choices remain historical;
  current requirement changes prevent blanket affirmation.
- [Active Systura](active-systura.md): 44 provisionally affirmative, three unresolved.
- [KAOS and task 010](kaos-task-010.md): 31 provisionally affirmative, three unresolved/adverse.

Across all 112 edges, 90 are provisional affirmative candidates and 22 remain
unresolved/adverse. No candidate has been published as a pin. These are scoped
judgments, not automated transfers of earlier assessments.

## Limits

No automatic numbering of historical states, compatibility adapter, tool implementation,
new review events, semantic replacement, or requirement-satisfaction claim is included.
Existing scripts still implement the old parser/version rules. The logical-edge TSV
remains valid because it stores IDs without pins; do not confuse structural validation
with committed revision availability or a completed relationship review.
