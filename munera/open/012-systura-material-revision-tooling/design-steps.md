# Design follow-ups

The original 11 attributed plan-review follow-ups are resolved as planning changes in
[plan.md](plan.md) and the checked P1 section of [steps.md](steps.md).
Both additional ambiguity follow-ups below are resolved in the checked P2 section of
[steps.md](steps.md); their named subprocess cases remain future implementation work.
Implementation S1–S7 remains unchecked; no runtime success is implied.

- [Plan ambiguity review — 6 completed items](design-steps/plan-ambiguity.md)
- [Plan inconsistency review — 5 completed items](design-steps/plan-inconsistency.md)

Original finding text and attribution are retained in those sections. The original
combined file exceeded 1,000 words; this index preserves its entry path.

## Reconciled-plan ambiguity review — 2026-11-13

- [x] Define pending-context capture and validation for retained-history reads
      (plan/results.md, plan/snapshots.md; S2; R20/R24). The envelope requires
      `pending`, and every successful read promises pending context, but snapshot
      rules say historical retrieval validates retained catalogs separately without
      specifying whether resolve/history also validate HEAD/index/working catalogs.
      Freeze the input boundary and pending-ID scope: explain the result when the
      selected retained occurrence is valid but an unrelated working definition is
      malformed or a staged-only edit exists. Specify which mutable inputs are
      rechecked and how errors differ from unavailable retained history. Add named
      subprocess cases; do not leave callers to interpret an empty pending array as
      either verified absence or context that was never inspected.

- [x] Define the bounded reindex preparation adapter and pending projection before
      repair (plan/cli.md, plan/snapshots.md, plan/publication.md; S1/S5; R23/D28).
      Reindex explicitly accepts prior-index drift, while shared capture step 4
      requires independently valid committed/staged/working catalogs before
      projecting pending context. Unlike init-marker, reindex has no specified
      exception sequence. State exactly which pre-repair mismatches are admitted,
      whether staged drift is ever admitted, and how pending IDs are computed from
      captured authoritative definitions plus prior navigation metadata without
      pretending the input was a valid indexed catalog. Preserve rejection of
      malformed markers, missing formerly indexed IDs and identity/type reassignment;
      validate the complete repaired proposal before publication. Name real-Git
      cases for manual title/path edits, a numbered unindexed addition, staged drift,
      and a malformed marker. This is a preparation boundary, not permission for
      ordinary reads or historical catalogs to accept drift.
