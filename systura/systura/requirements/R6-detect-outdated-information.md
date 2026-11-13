# R6 Detect Outdated Information

## Subject

Currency of recorded Systura information and assessments of its dependencies.

## Required outcome or constraint

Readers must be able to distinguish superseded information from current records
and identify dependent records that need reassessment after recorded information
changes. Every substantive change must have a distinguishable information state,
including resolution of an Unknown and changes to established requirements,
choices, applicability, or assessment methods. This does not prescribe whether
logical proposition IDs change.

For each declared dependency, retain which states of the source and target were
assessed together. Missing assessment is unassessed, not current. A changed
endpoint, changed dependency, retirement, replacement, or restoration must not
silently inherit a previous assessment. Record reassessment outcomes, including
continued validity without rewriting an otherwise unchanged dependent proposition.

Expose the affected dependency paths so readers can investigate indirect effects.
A dependency awaiting reassessment prevents an unqualified claim of currency for
its downstream dependency chain. It does not automatically make every dependent
false or require changing its content. Ordinary Related to links do not imply
validity dependencies.

The guarantee concerns declared dependencies and recorded changes, not missing
relationships or unobserved changes in the outside world. Current assessment means
reviewed against identified information states, not proven true or satisfied.

## Rationale/source

The user requested a requirement for determining when information is outdated,
rather than choosing identity-preservation rules arbitrarily. Unknown resolution
can invalidate an earlier assumption just as a changed established value can.
Stable references alone do not establish continuing validity.

## Satisfaction criterion

Use hypothetical records B depending on A and C depending on B:

- Record an assessment of B against A. Resolve an Unknown in A, then separately
  test changing an established obligation. In both cases, identify B as needing
  reassessment and expose the path to C; the old assessment remains inspectable.
- Without a recorded assessment, report B as unassessed. An unchanged ID or a
  passing structural check must not report it as current.
- Reassess B against the new A state as still valid. Clear that direct review need
  without requiring B's meaning to change; retain the assessment basis and outcome.
  Do not silently clear other outstanding dependency reviews.
- Change B's meaning or its dependency target. Its previous assessment cannot
  establish currency for the changed source or dependency.
- Retire, replace, and restore A in separate cases. Preserve historical targets
  and detect the changed lifecycle state, including restoration of identical text.
- Change an unrelated record. Do not flag B solely because the repository changed.

## Relationships

- Related to: [R4 — Preserve Relationship Integrity](R4-preserve-relationship-integrity.md)
