# R6 Detect Outdated Information

Revision: 1

## Subject

Currency of declared dependency bases and review-controlled propagation of material changes.

## Required outcome or constraint

Readers must distinguish superseded material revisions from current propositions
and identify direct dependencies whose recorded target basis differs from the
current target revision. A missing basis is unassessed, not current. Invalid or
unavailable identities must not be reported as fresh. Detect lifecycle changes,
including restoration of identical text, without silently redirecting replacements.

Review determines whether the source changes materially. Confirming a source
against a new target may update its recorded basis without advancing the source
revision; incoming links to that unchanged source must not become stale solely
because its basis was updated. If review materially revises the source, its incoming
dependencies require review in turn. A different logical replacement needs explicit
relationship handling, not automatic redirection.

Material changes include governing obligations, applicability, choices, and assessment
meaning. Review Unknown resolution and wording edits for materiality rather than
requiring every edit to propagate. Source changes require review of outgoing
relationships even when their target revisions match; that obligation cannot be
proved by target-version comparison alone. Preserve prior exact edits and bases in Git.

Expose direct stale bases and, where useful, possible downstream investigation paths.
Paths do not imply automatic transitive staleness or invalidity. Matching bases mean
freshness only: they do not prove review completion, semantic validity, or satisfaction.
Unresolved/adverse judgments must remain visible, not be cleared by mechanical updates.
No separate both-endpoint assessment-event store is required for basic detection.

This concerns declared dependencies and recorded changes, not undeclared relationships,
automatic evidence monitoring, or unobserved outside changes. Related to is not a
validity dependency. Ancestry-only rewrites do not change material revision identity.

## Rationale/source

The user requested detection of outdated information, then selected revision-pinned
links with local review deciding whether consequences are material enough to propagate.
Bookkeeping updates should not create review cascades by themselves.

## Satisfaction criterion

Given B depends on A and C depends on B:

- Materially revise A. Identify B's old target basis as stale, not C's link to B
  automatically. An investigation path to C is not a claim that C is already stale.
- Confirm unchanged B against the new A revision and update its basis. Keep B's
  revision and C's freshness unchanged; retain the exact edit in Git.
- Separately change B materially during review. Advance its revision or replace it
  under the identity rules, and expose the consequences for C without guessing a redirect.
- Correct wording without changing meaning: reviewer may retain the revision. Resolve
  an Unknown governing obligation: classify as material and expose direct review needs.
- Edit B independently. Review outgoing relationships even if target pins still match;
  do not claim mechanical target checks prove that source review occurred.
- Missing, invalid, pending, or unavailable bases cannot yield unqualified freshness.
  An unresolved/adverse review must not be cleared by merely copying a target number.
- Retire, replace, and restore A separately. Detect lifecycle revisions, preserve old
  bases, and require explicit replacement choice. Unrelated edits do not stale B.

## Relationships

- Related to: [R4 — Preserve Relationship Integrity](R4-preserve-relationship-integrity.md)
