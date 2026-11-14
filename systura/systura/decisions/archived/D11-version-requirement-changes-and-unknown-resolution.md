# D11 Version Requirement Changes and Unknown Resolution

Revision: 1

Retired: replaced by [D12](D12-use-compact-git-version-references.md).
The reference encoding below is historical, not current policy.

## Subject

Proposition versions, logical identity, and lifecycle during recorded development.

## Alternatives

- Preserve IDs on Unknown resolution without requiring distinguishable versions.
- Allocate a new logical ID for every requirement change and Unknown resolution.
- Require new versions while preserving the identity of a continuing requirement
  or a proposition whose Unknown is resolved.

## Chosen alternative

Require a new recorded version for every change to requirement definition content
and every resolution of an Unknown in any proposition type. Requirement content
includes subject, obligation, scope, applicability, satisfaction criteria, rationale,
and relationships; wording corrections are not exempt. Completing Unknowns in
choices, obligations, assessment methods, or evidence also requires a new version.
An unchanged read or reassessment recorded separately is not a definition change.

A logical ID names the continuing proposition; a version identifies a retained
state. Revising the same requirement or completing its Unknown retains its logical
ID but never its version. A different requirement introduced as a replacement gets
a new ID and a Replaces assertion. Do not repurpose an ID for an unrelated subject.

Use Git-retained states as the baseline version mechanism: identify a version by
logical ID, full commit SHA, and repository-relative definition path at that commit.
The commit must contain that definition change; unrelated commits do not create
new versions of unchanged propositions. Preserve prior states in reachable Git
history. Uncommitted changes are pending versions, not durable reviewed states.
Record each distinct state intended for review before relying on it; committing
only the final state cannot preserve an intermediate Unknown resolution.

This does not adopt the prototype's ledger or sequential revision numbers. No new
TSV column or mandatory definition field is introduced. Current definition links
navigate by logical ID; historical citations and assessments must identify exact
versions. Assessment records must identify both endpoint versions and an explicit
outcome. A changed endpoint requires reassessment, including after Unknown completion;
old assessments remain historical, not evidence of current validity. Assessment
storage and automatic review detection remain implementation gaps.

Preserve the previous lifecycle rules except that a changed continuing requirement
no longer requires retirement and a new ID merely because its obligation changed.
Material changes to an established decision's choice, scope, or applicability, or
a quality's characteristic/assessment meaning still require replacement under a
new ID. If Unknown resolution also makes such a change, replacement is still
required. Meaning-preserving corrections to those types may retain logical IDs.

Retirement moves the definition to
`systura/<entity>/<type>/archived/<ID>-<title-slug>.md` and its sole index entry to
`systura/archived/<type>-index.tsv`; restoration moves both back. Active means only
not retired. Update ordinary links to the moved definition, preserving the intended
logical target; version citations retain their historical SHA and path. Record
lifecycle transitions separately so retirement/restoration of identical text remains
distinguishable. Restoration does not retire replacements automatically.

Retain retired assertions and explicitly review incoming relationships on changes,
replacement, retirement, and restoration. Do not redirect historical references or
infer validity automatically. Archives retain records; Git retains exact versions.

## Rationale

The user requires version changes on requirement changes and Unknown resolution.
Both can invalidate dependent reasoning. Distinguishing logical identity from
version avoids unnecessary reference churn while retaining the assessed information.
Git supplies durable historical states without adopting an experimental persistence
format. D10 keeps document authority.

## Consequences

Authors must commit reviewable states and retain their history. Git availability
is required to recover prior versions; the relationship checker does not validate
version citations or compute review currency. Commit SHAs alone are not global
proposition versions: identity and historical path are also needed. Merge/history
rewrites must not destroy cited states.

This replaces D7's lifecycle choice and preserves its remaining archive rules.
D8's minimum fields remain applicable: retaining an ID never means retaining a
version. Existing assessments are not grandfathered into currency. R6/R7 are not
fully implemented, and no measured cost reduction is claimed. The self-description's
[Git version procedure](../../working-with-versions.md) supplies operational steps.
Keep assessment evidence separate from the definitions assessed, so recording a
review does not itself create another endpoint version; its storage remains open.

## Baseline review status

Initial numbered baseline, not historical renumbering. Links are unassessed without
pins pending committed targets. See [review findings](../../../baseline-adoption/INDEX.md).
No approval or current support is inferred, including for archived assertions.

## Relationships

- Replaces: [D7 — Retain Retired Propositions and Replace Material Changes](D7-retain-retired-propositions-and-replace-material-changes.md)
- Addresses: [R6 — Detect Outdated Information](../../requirements/R6-detect-outdated-information.md)
- Addresses: [R7 — Minimize Mechanical Maintenance](../../requirements/R7-minimize-mechanical-maintenance.md)
- Addresses: [R1 — Relevant Propositions are Discoverable](../../requirements/R1-relevant-propositions-are-discoverable.md)
- Addresses: [R4 — Preserve Relationship Integrity](../../requirements/R4-preserve-relationship-integrity.md)
- Depends on: [D6 — Preserve Repository-wide Proposition Identity](../D6-preserve-repository-wide-proposition-identity.md)
- Depends on: [D10 — Maintain Document Authority](../D10-maintain-document-authority.md)
- Affects: [Q2 — Maintenance Cost](../../qualities/Q2-maintenance-cost.md)
