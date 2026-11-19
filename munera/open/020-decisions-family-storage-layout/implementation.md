# Implementation record

## 2026-11-19 — Task setup

- User requested implementation of the family-directory proposal. Task 019 remains
  closed. Starting worktree was clean at `0626113`.
- Task 020 separates the new storage migration from the completed model terminology
  migration. No commit or task closure is authorized by this implementation request.
- Existing paths are embedded in catalog parsing, safety/capture, history, maintenance,
  protocol guides, independent model descriptions, skill packaging, and tests.

## 2026-11-19 — Baseline and storage move

- Saved the starting SHA, indexed record metadata, content hashes, and complete
  move map in `baseline.json`. Moved protocol files and all Decisions model/catalog
  material; kept a new family index at `systura/INDEX.md`.
- Rebased actual relative Markdown navigation by old/new file location, including
  incoming navigation from closed task records. Left historical command strings,
  frozen fixtures, and Git content unchanged. Eleven JSON evidence files remained
  byte-identical after relocation.
- Updated task 018's current design/plan to distinguish relocated Decisions records
  from the proposed `systura/entities/` location. No Entities store was created.

## 2026-11-19 — Governing-choice review

- Independent materiality review identified D1/D2's canonical storage locations as
  established choices, not merely navigation. Added D36/D37 as complete successor
  choices, with explicit Replaces links; retired D1/D2 at revision 2. Retained logs
  for their original paths contained only revision 1. IDs D36–D38 had no retained
  allocation at those paths or in current active/archived indexes.
- D38 records the coordinated path/model migration and historical-read boundary.
  It explicitly distinguishes D34's naming scope and D35/task019's terminology
  scope. D34 and D35 were not rewritten or retired.
- D9/R5/R17 document-location references and D15's illustrative attachment path are
  nonmaterial repairs; their obligations and revision numbers remain unchanged.
- Existing logical relationship targets and pins are unchanged. Navigation to D1/D2
  now reaches their retired definitions, not D36/D37. Incoming D2 dependencies from
  D10, D12, D15, and D21 still require explicit review; no approval is manufactured.
- New Addresses links are deliberately unpinned/unassessed. Lifecycle changes and
  model edits remain pending and uncommitted.

## 2026-11-19 — Repository integration checks

- Runtime reads now validate the migrated working catalog against the old committed
  and staged catalogs. `current R5 --state working` reports the new protocol model
  and path, retained `R5@1`, and pending working state. `resolve R5@1 --commit
  06261131199f3079029e5c4dc165f69456219f2c --content` returns original model/path/content.
- `validate --state working` and `relationships check` pass with 162 records,
  414 edges, and 126 incomplete/unassessed links. The relationship index matches.
  The increase from 124 incomplete links is the two new, deliberately unassessed
  Addresses links. No relationship approval is implied.
- `verify-migration.py` passes five repository checks: identity/revisions/lifecycle,
  unchanged existing typed targets/pins, definition navigation, exact JSON evidence,
  protocol packaging, and public retained/pending reads (grouped into five cases).
- Complete retained-history inspection confirms D1/D2 have only revision 1 and
  D36/D37/D38 have no retained occurrences before this pending migration.

## 2026-11-19 — Independent model review and navigation audit

- Independent storage/model review passed: all 1,065 reachable commits checked for
  D1/D2 revisions and D36–D38 allocations, coherent migration and lifecycle choices,
  unchanged existing targets/pins, preserved evidence, and no definition link errors.
- Maintained-document scan checked 1,105 relative Markdown links with no missing
  destinations. Inline/fenced examples and external links were excluded.
- All 124 Node viewer tests pass. Working graph export returns 162 nodes/414 edges.
- A read-only repository reindex preview remains blocked by the existing tracked
  `.psi/skills/terminology.md` symlink: maintenance requires regular Markdown input.
  This symlink and the bounded navigation policy predate task 020. No symlink was
  replaced and no maintenance apply ran on this repository. Clean-fixture maintenance
  is covered by the runtime suite; this existing repository limit is not hidden.

## 2026-11-19 — Documentation integration

- Updated current entry points, CLI/viewer guidance, extraction workflow instructions,
  protocol and skill packaging, and current orientation. Command names and the
  `systura/2` result marker remain unchanged.
- Decisions orientation now cites D36/D37 as current storage choices and D38 as the
  separate path migration. D34/D35 remain prior scoped choices, not silently rewritten.
- Split evaluation guidance and storage-layout guidance into linked detail files to
  keep edited orientation/command guides within the documentation size convention.
- Review found two legacy model-name collision boundaries: `decisions` and `entities`
  were valid model names before protocol branches. Runtime follow-up must preserve
  explicitly indexed historical records for both without admitting new Entities data.

## 2026-11-19 — Documentation review

- Independent documentation review passed: current paths and instructions, family/
  Entities boundary, D36–D38 reconciliation, and historical evidence scope agree.
- The reviewer checked 44 standalone-protocol links: all resolve within the protocol,
  with no README/development dependency. Root/skill protocol bytes match.
- A mechanical comparison confirms all pre-existing definitions other than D1/D2,
  D9/D15, and R5/R17 differ only in navigation destinations. The named exceptions
  are the explicitly recorded lifecycle and nonmaterial path repairs.

## 2026-11-19 — Historical-name boundary follow-up

- Added explicit legacy-index ownership handling for a historical model named
  `entities`, alongside the legacy `decisions` model case. New Entities content
  remains excluded; historical indexed content and unsafe-link checks retain their
  original meaning. All 13 storage-layout tests pass after these fixes.
- Earlier overlapping full/browser runs produced failures and did not yield final
  completion results. They were stopped; their partial progress is not counted as
  acceptance. One verbose full regression is running against the final runtime.

## 2026-11-19 — Runtime review follow-up

- Final runtime review found overlapping path classification: a valid new model
  named `requirements`, `qualities`, or `decisions` with `INDEX.md` was mistaken for
  a legacy definition and rejected as mixed layout. These names are not reserved;
  fix classification instead of restricting model names retroactively.
- Parent also reproduced an unindexed legacy `entities` definition being ignored.
  Once old indexes establish that model's ownership, its full definition boundary
  must be validated. New Entities data must still remain excluded. Both fixes and
  focused regressions are required before implementation completion.

## 2026-11-19 — Final regression coordination

- Stopped the single full run after review found additional runtime defects. It
  was incomplete, not a reported product-test failure. Final source needs a new
  completed run. See [verification](verification.md) for acceptance evidence and limits.

## Full regression completed

438 Python tests pass. See [verification](verification.md) for results.
