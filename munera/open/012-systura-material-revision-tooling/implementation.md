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
