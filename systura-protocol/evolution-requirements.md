# Currency and mechanical-maintenance rules

Use [Git-retained versions](versioning.md), [explicit reviews](revision-tooling.md),
and [preview-first maintenance](navigation-maintenance.md). Structural validity,
review currency, and semantic correctness are separate checks. The following
obligations and cases apply to the adopting repository's recorded propositions.

## Detect outdated information

Readers must be able to distinguish superseded information from current records
and identify dependent records needing reassessment after recorded information
changes. Every substantive change must have a distinguishable information state,
including Unknown resolution and changes to established requirements, choices,
applicability, or assessment methods. Choose revision or replacement under the version rules.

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
Use relation-aware reports for these reviews; dependency-only check remains separate.

## Minimize mechanical maintenance

Authors must not repeat semantic changes as manual updates to mechanically
derivable metadata, unchanged logical references, or discovery views. Derive these
updates or perform them with tooling. Presentation/location changes must not require
manual per-reference repairs, including references from archived records.

Dependency review needs must be discoverable without manually inspecting every
unrelated definition. Automation must not silently redirect historical references,
choose replacements, or declare dependent propositions valid. Those are semantic
judgments, not mechanical repairs.

Where an independently complete development description is also maintained,
review corresponding rules in both representations. Neither supplies omitted
rules or takes precedence; reconcile discrepancies explicitly.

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

### Maintenance evaluation

Compare mechanisms under equal change workloads and correctness conditions. Record
elapsed time, authored edits, generated changes, validation failures, and repair
iterations. Verify the expected final records, references, and review needs before
comparing effort. Treat incorrect or incomplete runs as failures, not low-cost
successes. Compare maintenance effort only for equally correct results; do not
claim global optimality or treat design estimates as measured savings. No numeric
time target or achieved improvement is specified.

## Operational limits

[Review reports](review-reporting.md) expose declared dependency paths and direct
Addresses reconsiderations. They do not infer undeclared relationships or changes
outside recorded definitions/indexes. Attachment content is not monitored.

[Maintenance](navigation-maintenance.md) repairs a bounded Markdown subset.
Reject unsupported affected syntax and require explicit repair rather than guessing.
Automatic normative-support tracking and abbreviation repair are unspecified;
handle such changes through explicit review and verified identity evidence.
Do not treat structural validity, successful maintenance, or dependency-only clean
as universal currency, semantic approval, or requirement satisfaction.
