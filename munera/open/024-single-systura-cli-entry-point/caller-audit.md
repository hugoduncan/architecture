# Maintained caller audit

Source: `34a0979641f291c7fa77d7fe8eb2e6c35d9b8945`.
This completes the executable-caller part of slice 4. Guidance migration and the
final repository-wide classification remain in slices 5–6.

## Inventory reconciliation

- `tests/systura_fixtures.py`: Repo, PinRepository, and BuildRepository invoke
  `systura.py`; `scoped_args` requires an explicit capability group.
- Authoring, catalog, maintenance, model/storage migration, review, retained-journal,
  decimal-limit, line-ending, conflict, and history process callers select the
  unified entry and explicit groups. Embedded authoring shell examples do likewise.
- Protocol-scope parsing uses `systura.arguments`. Its generic process helper retains
  a script parameter for intentional legacy rejection tests.
- Publication and operation-lock child programs call `systura.main`, not capability
  entry functions. The maintenance import in `interrupted_change` constructs a
  proposal for a fault fixture; it is not public dispatch.
- Parser-composition tests import internal registration/validation functions.
  Legacy-entry tests dynamically construct the three old filenames and import the
  modules to prove rejection and absence of `main`/`arguments`. Keep these checks.
- The viewer adapter selects `systura.py decisions review` after global options.
  The socket-barrier child and launcher checkout use the new path. Generic process
  runner workloads and browser-test processes are not alternate Decisions entries.
- Production old-name references are capability imports in `systura.py` and an
  internal responsibility comment in `systura_catalog.py`. The old-name operand in
  unified rejection tests is an intentionally unsupported group.

No remaining executable caller needed modification in this pass. No aliases,
components, dependencies, result contracts, or design choices changed.

## Search scope

Used `git grep` for `systura_(review|maintain|relationships)`, public `main` and
`arguments` calls, script paths, subprocess calls, and `scoped_args` in scripts and
tests. Inspected the matched entry calls, helper routing, imported parser tests,
recovery proposal fixture, and dynamic legacy filename construction.

A recursive filesystem search under `.psi/` and `skills/` found no old capability
names or `systura.py` command references. A tracked shell/YAML/TOML/JSON/EDN/Makefile
search outside Munera and Systura records found no additional command callers.
These searches cover this checkout, not external automation.

Maintained Markdown still needs migration in `systure-README.md`, `viewer/README.md`,
Decisions `relationships.md`, CLI `result-contract.md`, and protocol-model
`navigation-maintenance.md`, `revision-tooling.md`, and `working-with-versions.md`.
Keep CLI-D4 replacement separate from text migration. Inspect CLI
`tooling-observations.md` and KAOS `verification.md` as dated evidence. Preserve
closed-task fixtures and historical DCLI/SCLI records.

## Verification

```sh
python3 -m unittest tests.test_systura_legacy_entries tests.test_systura_parser_composition tests.test_systura_unified_operations tests.test_systura_viewer_contract
```

Result: 30 tests, 14.444 seconds, exit 0, no failures or skips. Existing real-process
and parser contract tests were sufficient; no mocks or source-text assertion tests
were added. This focused run is not the final full regression run and does not
establish that maintained guidance is current.
