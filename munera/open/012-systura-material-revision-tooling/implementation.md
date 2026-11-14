# Implementation record

Append-only entries are organized below; prior entry text is preserved verbatim.

- [Initial design and plan reviews](implementation/initial-reviews.md)
- [Plan reconciliation and subsequent reviews](implementation/reconciled-plan-reviews.md)

## 2026-11-13 — Follow-up implementation pointers

- For reindex, inspect `scripts/systura_maintain.py::old_index_records` and `plan`:
  prior rows establish path ownership/origins for navigation, not current definition
  truth. Preserve that distinction in any preparation adapter. Concrete regressions:
  `tests/test_systura_maintain.py::test_reindex_manual_move_uses_old_index_to_repair_links`
  and `test_reindex_repairs_authoritative_title_and_new_definitions`.
- For retained-read input boundaries, compare the separately specified read operations
  in `systura-protocol/revision-tooling.md` with historical retrieval in
  `systura-protocol/versioning.md`; do not inherit working-state validation merely
  through a shared helper. The existing SHA-era `scripts/systura_versions.py::Repository`
  is implementation context, not authority for the new pending-output contract.

## 2026-11-13 — Retained-read plan follow-up

- Starting HEAD `1785a6c` was clean. Resolve/history now require independently valid
  current context before retained lookup because their envelope promises pending IDs;
  this is repository-wide, not a filter to the requested historical ID. Current input
  failures are attributed separately from unavailable retained history. No optional
  uninspected-context mode or result-schema expansion was introduced.
- Added planned subprocess cases for staged-only/unrelated edits, malformed current
  input and capture races. No runtime suite or CLI smoke was run; S1–S7 remain pending.
