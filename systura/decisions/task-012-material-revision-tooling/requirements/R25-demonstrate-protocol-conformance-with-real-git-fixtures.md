# R25 Demonstrate Protocol Conformance With Real Git Fixtures

Revision: 2

## Subject

Acceptance evidence and honest implementation documentation for task 012.

## Required outcome or constraint

Provide a named acceptance case for each task criterion, using real temporary Git
repositories and filesystem/subprocess operations. Cover normal, malformed, pending,
rewrite, lifecycle, retained-history, collision, and recovery behavior. Replace obsolete
semantic expectations rather than preserving SHA/event compatibility assertions.
Retain applicable structural/navigation safety coverage. Run read-only verification
on a pinned real-repository snapshot without authoring live judgments; dynamic counts
must include task records. Update usage, README, model implementation status and tests
independently; no satisfaction, semantic-equivalence, or benchmark claim follows from
a passing mechanical suite. Record commands, structured outputs, counts, and limits.

## Rationale/source

Task 012 implements the material-revision/pinned-link protocol selected by D21–D24.
This is a task-owned implementation obligation, not a new general protocol rule.
The cited committed decision bases were inspected for this allocation; the task
record is implementation design, not conformance evidence. Changed records remain
pending until committed; product traceability does not imply parent satisfaction.

## Satisfaction criterion

- Complete acceptance matrix maps R19–R27 criteria to named tests or explicit bounded
  manual checks; all selected suites finish successfully, not a killed partial run.
- An independent consumer using only documented JSON can select records, read content
  and neighbors, and construct the full graph including isolated/retired nodes and
  Refines edges. Verify coherence, pending-state disclosure, and nonmutation.
- Actual repository discovery/graph/current/resolve/history/report and structural check work against
  recorded revision-1 history; missing new-task pins are reported honestly.
- Fixtures cover both material propagation and non-material stopping, source edit/pin
  pending states, old unnumbered ancestry, archived records, and exact occurrences.
- Verify no changes to live assessment JSON, existing unresolved relationships, or
  authoritative meaning. Report runtime verification separately from semantic review.
- Reconcile protocol/model/usage for any implementation-driven clarification explicitly;
  preserve standalone protocol completeness, and state remaining unsupported semantics.

## Relationships

- Depends on: [D21@1 — Use Per-proposition Revision Numbers](../../systura-decisions-protocol/decisions/D21-use-per-proposition-revision-numbers.md)
- Depends on: [D22@1 — Use Revision-pinned Links for Local Review](../../systura-decisions-protocol/decisions/D22-use-revision-pinned-links-for-local-review.md)
- Depends on: [D23@1 — Require Proposition Fields and Revision Metadata](../../systura-decisions-protocol/decisions/D23-require-proposition-fields-and-revision-metadata.md)
- Depends on: [D24@1 — Pin Reviewable Relationship Target Revisions](../../systura-decisions-protocol/decisions/D24-pin-reviewable-relationship-target-revisions.md)
