# Implementation record

## Prototype scope

The user authorized following the revision-aware recommendation and asked whether
links must become versioned. The prototype separates current navigation from pinned
assessment bases. This task does not migrate the live proposition corpus or adopt
replacement decisions. Existing uncommitted R5–R7 documentation is preserved.

## Prototype implementation and comparison

Implemented a shared pure model, document/graph input adapters, retained snapshot
ledger, current/historical views, and a CLI. Ten paired scripted scenarios produce
identical ledgers. Fourteen prototype tests plus fourteen production relationship
tests pass. Machine evidence is experiments/systura_revisions/comparison.json;
interpretation and limitations are systura/systura/revision-prototype.md.

Assessment links pin both revisions; generated navigation links follow logical IDs.
Historical definitions preserve logical dependency declarations without fabricating
review bases. Explicit support content is snapshotted. Assessment-only edits do not
create proposition revisions. Checkpoint gaps and single-writer persistence remain
explicit limitations, not hidden production guarantees.

Both forms eliminate incoming-link edits in these fixtures. Graph-wide JSON reduces
some file counts, not logical edits; recommend continuing document authority before
considering migration. This is not a full Q2 operator benchmark. Independent protocol
and development descriptions record experimental semantics without replacing D6–D8.

An attempted delegated review was interrupted and supplies no review evidence.

## Authority decision following comparison

The user selected maintaining document authority. D10 records this choice, and the
protocol states it independently. Graph and navigation views remain derived; the
prototype's revision/assessment format is not thereby adopted. Task closure and
production migration are not implied by this authority decision.

## Subsequent version-policy adoption

The user required versions on requirement changes and Unknown resolution. D11 now
replaces D7: continuing requirements and completed Unknowns retain logical IDs but
require new Git-retained versions. D7 was archived, its links/index path repaired,
and current governing references redirected explicitly. The prototype's sequential
ledger remains experimental; assessment persistence and automatic currency detection
are still gaps. Two added regression tests cover requirement changes (including
wording corrections) and Unknown completion across requirement/decision/quality
records. No prototype runtime behavior change was needed.

Validation: 30/30 tests, 53 relationships, 32 Systura Markdown files below 1,000
words, 95 resolving relative links, D11 required fields, clean diff whitespace.
This policy update does not change the historical prototype comparison evidence.
