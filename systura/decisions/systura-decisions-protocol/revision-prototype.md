# Revision-aware prototype results

An isolated prototype follows the [evaluation](evolution-evaluation.md), without
itself replacing D6–D8 or changing the definition format.
[D11](decisions/archived/D11-version-requirement-changes-and-unknown-resolution.md) subsequently
replaces D7's policy, requiring Git-retained versions for requirement changes and
Unknown resolution, not adoption of this prototype ledger. Implementation and
commands: [usage](../../../experiments/systura_revisions/USAGE.md).
Machine-readable evidence: [comparison](../../../experiments/systura_revisions/comparison.json).

The former protocol-side narrative is retained as
[historical background](protocol-prototype-background.md), outside the standalone
protocol representation.

## Do links need revisions?

Not every link. Three meanings must remain distinct:

1. **Navigation:** B's current definition links to the current A by logical identity.
2. **Dependency:** B declares that its validity depends on A. This names a logical
   target, not a successful review and not a floating evidence claim.
3. **Assessment basis:** a review records B revision 1 assessed against A revision 1,
   with outcome and explanation. Both endpoints are pinned and retained.

After A becomes revision 2, navigation reaches A revision 2 while the assessment
continues to point to A revision 1. The mismatch identifies the review need.
Reassessment can record B revision 1 against A revision 2 without editing B or
propagating new review-only proposition revisions.

Historical references intended to identify an exact statement must pin its revision.
Links intended to identify a continuing proposition may follow its logical ID.
Existing historical references must not be silently redirected to replacements.
This is prototype semantics, not new syntax imposed on existing Markdown links.

The prototype's supporting-content behavior is experimental, not the adopted
[attachment policy](attachments.md). Evidence attachments do not revise production
propositions; normative supporting specifications are a different category.

## Implemented comparison

Both forms use identical hypothetical A/B/C dependency-chain records, an archived
incoming source H, an unrelated record U, and explicit supporting content:

- **Document authority:** per-record JSON metadata fence plus Markdown body.
- **Graph authority:** JSON records with the same metadata and Markdown body strings.

One shared model retains per-ID sequential snapshots and explicit assessment records.
Content, dependency, support, and observed lifecycle changes create revisions; source
file moves and assessment-only changes do not. Derived views contain current links
and historical assessment links. Missing and mismatched assessments are exposed;
invalid reviews remain visible. A cycle-safe traversal exposes indirect affected paths.

All ten scenario pairs produced identical ledgers and review results:

| Scenario | Authored paths changed: documents / graph | Generated files changed, either form |
|---|---:|---:|
| Title correction | 1 / 1 | 4 |
| Source-file move | 2 / 0 | 0 |
| Unknown completion | 1 / 1 | 2 |
| Established choice change | 1 / 1 | 2 |
| Retirement | 1 / 1 | 2 |
| Replacement | 2 / 1 | 4 |
| Restoration | 1 / 1 | 2 |
| Reassessment | 0 / 0 | 1 |
| Unrelated change | 1 / 1 | 2 |
| Supporting-content change | 1 / 1 | 2 |

The ledger also changes in every scenario except the move. Review outcomes are
explicit authored inputs stored once in that ledger; zero proposition-source edits
for reassessment does not mean zero author work. Replacement changes two logical
records in either form, even though graph authority stores them in one file. A move
counts a removed and added path; graph authority has no per-node source path to move.

No unchanged incoming source needed manual link edits. Unknown completion and choice
changes expose B/H review needs and C's affected path. Restoration creates a distinct
revision even with identical content. Replacement preserves B's target A. Reviewing
B alone leaves H pending. Unrelated changes do not invalidate the chain.

## Evidence and recommendation

Validation: 14 prototype tests plus 14 existing relationship tests pass. Tests cover
source/dependency changes, unknown completion, lifecycle, missing/invalid assessments,
reassessment, cycles, supporting snapshots, representation equivalence, generated
link resolution, duplicate IDs, and malformed model inputs.

This is scripted file-diff evidence, not operator timings, repair-iteration data,
retrieval-token measurement, or a complete Q2 benchmark. No general R6/R7 satisfaction
claim follows from the fixtures. In particular, arbitrary prose links and unobserved
changes are not tracked; generated protocol views have not been implemented.

[D10](decisions/D10-maintain-document-authority.md) now selects **document authority**.
Continue structured-ID and retained-assessment work on that basis; production
formats remain open. The graph form
showed no currency advantage and no reduction in logical edits for these scenarios.
Its one-file storage changes file counts, not the amount of semantic work.

Before adopting production revision machinery, resolve distributed revision identity,
atomic persistence/recovery,
checkpoint enforcement, existing-link migration, historical prose-link semantics,
status-sensitive review filtering, and conservative cosmetic invalidation. Then run
actual Q2 operator workloads and retrieval comparisons. Do not migrate the corpus
or replace the identity decisions solely on this small experiment.
