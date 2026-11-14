# Evolution requirements: currency and maintenance

These requirements identify remaining gaps in the implemented mechanisms.
Document authority and Git-retained versions are adopted; follow the
[version procedure](versioning.md) for requirement changes and Unknown resolution.
The structural checker alone does not establish currency. Separate
[revision tooling](revision-tooling.md) now resolves versions, stores assessments,
and reports currency. [Maintenance commands](navigation-maintenance.md) automate
bounded title/path/index repairs; unsupported navigation remains manual. The prototype
ledger and graph authority are not adopted.

## Detect outdated information

Readers must be able to distinguish superseded information from current records
and identify dependent records needing reassessment after recorded information
changes. Every substantive change must have a distinguishable information state,
including Unknown resolution and changes to established requirements, choices,
applicability, or assessment methods. Logical ID replacement is not prescribed.

For each declared dependency, retain which source and target states were assessed
together. Missing assessment is unassessed, not current. Changes to either endpoint,
the dependency, or lifecycle state must not silently inherit a previous assessment.
Record reassessment outcomes, including continued validity without changing an
otherwise unchanged dependent proposition's meaning.

Expose affected dependency paths for investigating indirect effects. Outstanding
dependency reviews prevent unqualified currency claims for downstream chains, but
do not automatically make dependents false or require content changes. Related to
links alone do not assert validity dependencies.

The guarantee covers declared dependencies and recorded changes, not unrecorded
relationships or outside-world changes. Current assessment means reviewed against
identified states, not proven true or satisfied.

### Acceptance cases

For B depending on A and C depending on B:

- After assessing B against A, separately resolve an Unknown and change an
  established obligation in A. Each change exposes B's review need and the path
  to C while retaining the old assessment basis.
- Without an assessment, B is unassessed despite unchanged IDs or structural validity.
- Reassess unchanged B against new A as valid. Clear that direct review need without
  silently clearing other outstanding reviews or changing B's meaning.
- Changing B or its dependency prevents reuse of its old assessment as current.
- Retirement, replacement, and restoration remain detectable, including restoration
  of identical text; historical references retain their intended targets.
- An unrelated record change does not alone flag B.

## Identify decisions needing reconsideration

Every explicit Addresses relationship requires reconsideration after its requirement
acquires a new version. See [the complete requirement and acceptance cases](evolution-requirements/decision-reconsideration.md).
Relation-aware tooling implements these reviews; dependency-only check remains separate.

## Minimize mechanical maintenance

Authors must not repeat semantic changes as manual updates to mechanically
derivable metadata, unchanged logical references, or discovery views. Derive these
updates or perform them with tooling. Presentation/location changes must not require
manual per-reference repairs, including references from archived records.

Dependency review needs must be discoverable without manually inspecting every
unrelated definition. Automation must not silently redirect historical references,
choose replacements, or declare dependent propositions valid. Those are semantic
judgments, not mechanical repairs.

Evaluate equally correct mechanisms by maintenance effort, not a claim of global
optimality. Independent completeness still requires semantic review of both
representations where applicable.

### Acceptance cases

- Correct a title or move a target with active and archived incoming references.
  Supply the intended change once; tools preserve reference targets and update
  derived metadata without manual per-reference edits.
- Separately complete an Unknown, change an obligation, retire, replace, and restore
  a record. Discover affected reviews and regenerate views without manual exhaustive
  scans or duplicate metadata entry.
- Redirect a reference to a replacement only after an explicit semantic choice.
  Mechanical operations cannot mark pending reviews successful.
- Record successful reassessment without rewriting unchanged proposition content
  or manually duplicating review metadata.
- Compare equal workloads and correctness conditions, recording elapsed time,
  authored edits, generated changes, validation failures, and repair iterations.
  Incorrect runs are failures, not low-cost successes. Design estimates are not
  measured savings; no numeric time target or achieved improvement is claimed.

## Authority, versions, and assessment tooling

Maintain document authority for proposition content and declared relationships;
graphs and navigation views remain derived, not separately authored authorities.
[Version rules](versioning.md) now require a new Git-retained version for every
requirement-definition content change and every Unknown resolution, preserving the
logical ID of a continuing proposition. The revision commands supply immutable
assessment records and dependency review reports. Relationship syntax is unchanged. These choices do not by
themselves satisfy the currency and maintenance requirements on this page.
