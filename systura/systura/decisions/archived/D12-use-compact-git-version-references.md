# D12 Use Compact Git Version References

Revision: 1

## Subject

Proposition versions, logical identity, and lifecycle during recorded development.

## Alternatives

- Require logical ID, full commit SHA, and an explicitly recorded historical path.
- Use logical ID and a unique commit-SHA abbreviation; derive the path from history.
- Introduce independently allocated version numbers and a maintained lookup table.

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

Use Git-retained states. Author a version reference as `<ID>@<commit-prefix>`;
split at the final `@` if the logical ID contains that character. The suffix must
be a hexadecimal full commit SHA or an abbreviation uniquely identifying one Git
object, which must itself be a commit. Branches, tags, and revision expressions
are not accepted substitutes. No fixed seven-character length is mandated.

Resolve the abbreviation to a full SHA internally. At that commit, search all active
and archived proposition indexes for exactly one entry with the logical ID. Derive
the historical path from that entry, retrieve the definition, and verify its ID,
title, and indexed location. Missing or inconsistent indexes/definitions are errors,
not permission to use today's paths or rename heuristics. Paths and titles may be
displayed or cached but are not required authored identity components.

Reject missing, ambiguous, and non-commit identifiers. Repository growth can make
an abbreviation ambiguous; lengthen it only from verified original-commit evidence,
never by guessing. Full SHAs remain permitted. Compact references are repository-local;
repository selection must be explicit when used outside that context.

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
storage and dependency checks were supplied by D13; D16 selects relation-aware reviews.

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
logical target; version citations retain their logical ID and commit identity. Record
lifecycle transitions separately so retirement/restoration of identical text remains
distinguishable. Restoration does not retire replacements automatically.

Retain retired assertions and explicitly review incoming relationships on changes,
replacement, retirement, and restoration. Do not redirect historical references or
infer validity automatically. Archives retain records; Git retains exact versions.

## Rationale

R8 requires compact references. The historical index already maps logical IDs to
paths, and Git resolves unique abbreviations. Requiring authors to duplicate that
mapping and always write full SHAs adds maintenance and context cost. The user
selected this compact representation. D10 keeps document authority; no new version
numbering service is introduced.

D2 supplies the one-file-per-proposition boundary used by this version mechanism.
A commit SHA identifies a repository state, not a proposition by itself. The indexed
file identifies the proposition content within that state. If propositions shared
files, retrieval and change detection would need explicit record boundaries; a
change to one record must not automatically revise its neighbours. Changing D2
therefore requires review of this mechanism, though Git SHAs could still be used.

## Consequences

Resolve references before using them. Short forms may require later disambiguation;
full SHAs avoid that abbreviation risk. Historical indexes and cited commits must
remain available and consistent. Retain original resolved identities where needed
to repair abbreviations safely; never choose among newly ambiguous matches.

This replaces D11's reference encoding while preserving its version-change and
lifecycle obligations, restated above. D8's minimum fields remain applicable.
Keep assessment evidence outside assessed definitions to avoid review-only version
churn. [D16](D16-provide-relation-aware-review-tooling.md) supersedes D13, retaining
its implemented Git resolution and dependency assessments while selecting separate
Addresses reviews implemented by task 010. Version identity is unchanged. No
full R6/R7/R8 satisfaction or measured cost reduction is claimed. Current relationship
link grammar remains unchanged, so navigation metadata duplication remains a gap.
See the self-description's [Git version procedure](../../working-with-versions.md).

## Baseline review status

Reviewed pins use baseline 1; unpinned edges remain unassessed.
[Scoped findings](../../../baseline-adoption/archived-decisions.md); no reactivation.

## Relationships

- Replaces: [D11 — Version Requirement Changes and Unknown Resolution](D11-version-requirement-changes-and-unknown-resolution.md)
- Addresses: [R8 — Keep References Compact](../../requirements/R8-keep-references-compact.md)
- Addresses: [R6 — Detect Outdated Information](../../requirements/R6-detect-outdated-information.md)
- Addresses: [R7 — Minimize Mechanical Maintenance](../../requirements/R7-minimize-mechanical-maintenance.md)
- Addresses: [R1@1 — Relevant Propositions are Discoverable](../../requirements/R1-relevant-propositions-are-discoverable.md)
- Addresses: [R4 — Preserve Relationship Integrity](../../requirements/R4-preserve-relationship-integrity.md)
- Depends on: [D2@1 — Use Separate File for each Proposition](../D2-use-separate-file-for-each-item.md)
- Depends on: [D6@1 — Preserve Repository-wide Proposition Identity](../D6-preserve-repository-wide-proposition-identity.md)
- Depends on: [D10@1 — Maintain Document Authority](../D10-maintain-document-authority.md)
- Affects: [Q2 — Maintenance Cost](../../qualities/Q2-maintenance-cost.md)
