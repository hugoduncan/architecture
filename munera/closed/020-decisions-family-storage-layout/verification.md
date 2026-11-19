# Verification and review

## Passing checks before final regression

- Five repository migration checks in `verify-migration.py`: original identities,
  selected lifecycle/revision changes, unchanged existing edges/pins, navigation,
  exact JSON evidence, protocol packaging, retained bytes, and pending state.
- 124 Node tests: `node --test viewer/tests/*.test.mjs`.
- 1,106 maintained relative Markdown links resolve, excluding code examples and
  external links. An independent check confirms standalone protocol links stay
  within its representation.
- Working validation/relationship check: 162 records, 414 edges, 126 incomplete
  links; relationship TSV matches authoritative definitions.
- Graph export and public retained/current reads work against old HEAD/index with
  migrated working files. Eleven relocated JSON evidence files remain byte-identical.
- Independent model/materiality review and documentation review pass. Runtime review
  found name-overlap cases requiring follow-up; final acceptance is recorded below.

## Run handling

Earlier overlapping full/browser runs produced failures without completed summaries
and were stopped. They are not acceptance evidence. A later single full run was
stopped by the parent when review found two more runtime defects; it did not finish
and does not establish final regression success. Keep the final completed run
separate from these incomplete attempts.

## Known boundaries

- Actual-repository reindex preview rejects the existing tracked
  `.psi/skills/terminology.md` symlink. No apply ran; the migration does not weaken
  that existing navigation safety boundary. Fixture maintenance is tested separately.
- No relationship approval, manual browser inspection, screen-reader check, or
  Entities storage implementation is inferred from automated tests.
- Source changes and modeled decisions remain uncommitted; task closure is separate.

## Final source checks — 2026-11-19

- Fixed both runtime review findings: new type-named model guides no longer cause
  false mixed-layout detection; explicitly owned legacy Entities-name models now
  validate all definition directories, including unindexed definitions.
- `python3 -m unittest -v tests.test_systura_storage_layout
  tests.test_systura_directory_modes tests.test_systura_catalog` passed 48 tests
  in 91.724 seconds, including 15 layout tests.
- Final five repository checks, 1,106 maintained links, compile checks, and
  `git diff --check` pass. The 124 Node tests passed earlier; viewer JS is unchanged.
- Final full command: `python3 -m unittest discover -v -s tests -p
  'test_systura*.py'`. The tool reported user-abort after about ten minutes, while
  browser failure tests were running. No final suite summary or success exit was
  obtained. Stopped the surviving test process and its children. The partial log
  was `/tmp/task020-final-regression.log`; it is not durable acceptance evidence.
- At that interruption, full regression remained unchecked. The completed rerun
  below supersedes that verification limit; no staging or closure was performed.

## Completed full regression — 2026-11-19

At the user's request, ran the complete suite again without changing source or tests:

- `python3 -m unittest discover -v -s tests -p 'test_systura*.py'`:
  **438 tests passed in 912.253 seconds**, including real-browser tests. The final
  unittest summary was `OK`, with no failures, errors, or skips reported.
- `node --test viewer/tests/*.test.mjs`: **124 passed**, zero failures or skips,
  exit 0; 404.351 milliseconds reported by Node.
- `python3 munera/open/020-decisions-family-storage-layout/verify-migration.py`:
  **5 passed** in 3.710 seconds, exit 0.
- `git diff --check`: passed.

The tool wait was interrupted, but the Python process continued. Inspected its live
process and log instead of starting a duplicate run. It progressed through browser
failure scenarios, keyboard checks, and the remaining tests, then exited with the
complete successful summary above. No hang was observed. The 19 browser-failure
methods run 88 scenarios, with a new browser per scenario and no successful-subtest
progress lines. This explains long pauses on a single displayed test name; per-test
or per-scenario timing was not measured in this run.

Temporary logs: `/tmp/task020-full-tests-rerun.log` and
`/tmp/task020-node-rerun.log`. The durable result is this summary, not those logs.
Full regression is complete. Task remains open, changes uncommitted, and relationship
judgments unchanged. No product or test code was changed to obtain this result.

## Publication — 2026-11-19

The user authorized committing the tested migration and task records. Task 020
remains open. This publication does not approve relationship judgments. Earlier
uncommitted-state notes describe the state at those checks.

## Closure — 2026-11-19

Closed as completed at the user's request. Implementation was committed in
`bfc1fd1`; all checklist items are complete. Moved the task to `munera/closed/`,
removed its open-plan entry, and updated current orientation. Earlier open and
uncommitted statements describe the status when those checks were recorded.

Verification evidence and limits remain unchanged. Closure does not establish
relationship approval. No product tests were rerun for this administrative change.
