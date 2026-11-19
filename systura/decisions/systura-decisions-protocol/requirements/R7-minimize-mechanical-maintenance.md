# R7 Minimize Mechanical Maintenance

Revision: 1

## Subject

Author effort required to keep Systura records, references, and derived views correct.

## Required outcome or constraint

Authors must not be required to repeat a semantic change as manual edits to
mechanically derivable metadata, unchanged logical references, or discovery views.
Such updates must be derived or performed by tooling from authoritative input.
Changes in presentation or location must not require manual rewrites of references
whose intended target has not changed, including references in archived records.

Dependency-review needs must be discoverable without authors manually inspecting
every unrelated definition. Tooling must distinguish safe mechanical updates from
semantic judgments: it must not silently redirect historical references, choose a
replacement, or declare a dependent proposition valid.

Among mechanisms meeting correctness requirements, evaluate maintenance effort
using Q2. This requirement imposes the concrete anti-duplication constraints above,
not a claim of globally minimal cost or an arbitrary elapsed-time threshold.
Independent completeness still applies: separately authored rationale or rules
may require coordinated semantic review in both representations.

## Rationale/source

The user requested minimal maintenance burden as a counterweight to detecting
outdated information. New identities, revision tracking, and dependency reviews
can improve traceability while making ordinary development disproportionately
expensive. Automate repeated bookkeeping, not the judgment that makes it correct.

## Satisfaction criterion

- Correct a title or move a definition with both active and archived incoming
  references. Authors supply the intended change once; tools preserve unchanged
  reference targets and update derived metadata without manual per-reference edits.
- Resolve an Unknown, change an established obligation, retire, replace, and restore
  a record in separate scenarios. Discover affected dependency reviews and regenerate
  discovery views without a manual repository-wide scan or duplicate metadata entry.
- When a reference may need to change to a replacement, require an explicit semantic
  choice. A mechanical operation must not treat every old reference as a reference
  to the replacement or mark pending dependency reviews as successful.
- Record a successful reassessment by updating the source relationship basis without
  changing otherwise unchanged governing content or its material revision. Do not
  propagate identical review metadata or stale its incoming links solely for that edit.
- Compare equally correct candidate implementations using Q2's time, authored edits,
  generated changes, validation failures, and repair iterations. Report unsuccessful
  runs as failures. Qualitative design estimates are not measured cost savings.

## Relationships

- Related to: [R6 — Detect Outdated Information](R6-detect-outdated-information.md)
- Related to: [R5 — Preserve Independent Completeness](R5-preserve-independent-completeness.md)
- Affects: [Q2 — Maintenance Cost](../qualities/Q2-maintenance-cost.md)
