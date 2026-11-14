# D19 Separate Review Report From Dependency Check

Revision: 1

## Subject

Observable report shape, command scope, and exit policy.

## Alternatives

- Extend check.clean to include both relations.
- Keep check and provide a non-governance report of both kinds.

## Chosen alternative

Keep `check` dependency-only, preserving existing fields and 0 clean / 1 outstanding
or pending / 2 operational-error exits. Add `scope: "depends-on"`; preserve existing
all-event retention validation and evidence-pending safeguards. Addresses review needs
alone do not change dependency clean status. This is not a governance verdict.

Add read-only `report`: exit 0 when a valid report is produced, including outstanding
reviews; exit 2 for malformed state or operational failure. It has no global `clean`
field and no exit-1 review gate. Return `scope: "relation-aware-reviews"`, HEAD,
pending proposition IDs, assessment count, and assessment_changes_pending, plus
separate `dependencies` and `reconsiderations` arrays. Each entry exposes source,
relation, target, both lifecycle statuses, current committed endpoint references
(null for uncommitted additions), tip event IDs, and uncommitted tip IDs.

Use unassessed, pending, conflicting-assessments, and reviewed for both kinds;
changed bases are needs-review for dependencies and needs-reconsideration for
Addresses; matching adverse events are invalid and not-appropriate respectively.
Apply precedence: pending endpoint, multiple tips, missing tip, changed basis,
matching outcome. Evidence-pending flags qualify reviewed status as non-durable;
never claim it is committed evidence. Dependency affected_paths remain unchanged;
reconsiderations have no transitive paths.

Report inactive assessed-or-previously-committed relationships as typed triples in
separate dependency and reconsideration arrays; preserve legacy check's pair format.
Include retired sources/targets. State retired-source governance blocking as unresolved,
not false or true. History remains the source for complete prior endpoint bases.

## Rationale

Separate observation from gating so all R10 review needs are visible without silently deciding the unresolved lifecycle policy or breaking check consumers.

## Consequences

Consumers must inspect report entries rather than treat exit 0 as review completion. The legacy check still validates all evidence integrity; malformed Addresses evidence can cause an operational error, not a new governance policy.

These are task-010 implementation choices, not claims of implemented behavior.

## Baseline review status

Initial numbered baseline, not historical renumbering. Links are unassessed without
pins pending committed targets. See [review findings](../../baseline-adoption/INDEX.md).
No approval or current support is inferred, including for archived assertions.

## Relationships

- Addresses: [R13 — Detect Relation-specific Review Needs](../requirements/R13-detect-relation-specific-review-needs.md)
- Addresses: [R14 — Report Without Implied Governance Approval](../requirements/R14-report-without-implied-governance-approval.md)
- Addresses: [R15 — Preserve Existing Tooling Contracts](../requirements/R15-preserve-existing-tooling-contracts.md)
- Depends on: [D16 — Provide Relation-aware Review Tooling](../../systura/decisions/archived/D16-provide-relation-aware-review-tooling.md)
