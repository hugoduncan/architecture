# Integration notes

Parent work is complete for storage moves and decision records:

- D36 replaces index-location choice D1; D37 replaces definition-location choice D2.
  D1/D2 are now retired at revision 2. Existing incoming targets and pins stay unchanged.
- D38 records the family path/model migration. D34/D35 retain earlier migration scope.
- Current catalog: 162 records, 414 edges, 126 incomplete/unassessed links.
- Parent regenerated relationship index from the parser. Documentation owner should
  link current storage guidance to D36/D37/D38, not describe retired D1/D2 as current.
- Parent updated task018 proposal and task020 artifacts, and added read-only
  `verify-migration.py`. Runtime owner should not edit these.
- No commits or staging. Parent will run final integration after worker completion.

Potential runtime review boundary found by parent: valid old model names `entities`
and `decisions` were not reserved in the old protocol. A retained legacy index
explicitly naming `systura/entities/requirements/R1-...md` must not lose its history
merely because a future family branch uses that name. The current parser admits
`decisions` after a recent worker change but still rejects indexed legacy `entities`.
Distinguish explicit old indexed ownership from unindexed Entities branch content;
add a retained-real-Git regression or document a deliberate compatibility limit
rather than claim all old model metadata remains readable. Parent has not edited
runtime files. New-layout Entities exclusion remains required.

The runtime worker fixed the explicit legacy `entities` ownership boundary and
added real-Git retained-content and unsafe-link tests. All 13 layout tests pass.
A single final full suite is running against the updated source.
