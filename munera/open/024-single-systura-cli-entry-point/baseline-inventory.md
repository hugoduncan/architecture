# Slice 1 inventory

Source: `e43ddcbb9dd0494bdf52302450dea797e79170e5`.
All module names below omit `scripts/systura_` and `.py`. All test names omit
`tests.test_systura_`. This is a migration map, not new-interface evidence.

## Operation matrix

Each group currently registers and validates in its module's `arguments` function
and executes through `run`. Review and relationships select `args.command`;
maintenance selects `args.operation`. All call `cli.main` once.

| Group / operation | Admission beyond positional arguments | Handler beneath run | Result scope | Regression modules |
| --- | --- | --- | --- | --- |
| review current | state=head by default | current | current | revisions |
| review resolve | numbered reference; full lowercase commit if supplied | history.resolve | resolve | history, revisions |
| review history | ID; optional content | history.history_of | history | history |
| review status | exactly ID or --all; state=working | freshness | relationship-freshness | status |
| review find | query; optional exact ID; state=head | graph.find | find | graph |
| review node | ID; optional content; state=head | graph.neighbourhood | node | graph |
| review graph | state=head | graph.graph | complete | graph |
| review validate | state=head | graph.validate | validate | graph, catalog |
| review pin | positive revision; affirmation; classification; prepared revision iff prepared-material | author → pin_request → authoring.pin_proposal | pin | pin, authoring, direct_publication |
| review revision | material XOR non-material; reason iff material; positive prepared revision | author → revision_request → authoring.revision_proposal | revision | revision, authoring, direct_publication |
| review init-marker | ID and required path | author → init_request → authoring.init_proposal | init-marker | init, direct_publication |
| maintain change | title/path; non-material required | proposal → propose | change | maintain, direct_publication |
| maintain retire | ID | proposal → propose; lifecycle_revision | retire | maintain, direct_publication |
| maintain restore | ID | proposal → propose; lifecycle_revision | restore | maintain, direct_publication |
| maintain reindex | non-material required | proposal → reindex_admission → propose | reindex | maintain |
| maintain recover | apply required | recover → publish.recover | recovery | maintain, direct_publication, retained_journal |
| relationships check | state=working | capture.read_capture; TSV equality | relationship-index | catalog |
| relationships build | optional apply | proposal | build | catalog, authoring, direct_publication |

Authoring, maintenance except recovery, and build default to preview; `--apply`
writes. Semantic repository checks remain in handlers/proposals. Global root and
repeatable known-conflict options belong to `cli.parser` before protocol selection.

## Maintained caller migration

- `tests/systura_fixtures.py`: three script constants, `scoped_args`, and fixture
  process helpers. Changing constants alone loses group selection.
- Direct/raw callers: `test_systura_authoring`, `catalog`, `maintain`,
  `model_migration`, `storage_layout`, `review`, `viewer_launcher`, and the new
  `retained_journal`. Other operation suites inherit fixture routing.
- `test_systura_protocol_scope`: imports all three modules; raw script matrix;
  direct argument parsing. Keep raw negative calls independent of prefix helpers.
- `test_systura_direct_publication`: dynamically constructs script paths in
  `apply_current`; explicit recovery process; embedded child calls `review.main`.
- `test_systura_operation_lock`: embedded child invokes `cli.main` with
  `review.arguments` and a held handler. Migrate to production unified dispatch;
  preserve deterministic synchronization, not a test-owned lock.
- `scripts/systura_viewer_process.py::ProcessRunner`: old script path and scoped
  arguments. Six reads are graph, node, validate, status, history, resolve.
- Capability docstrings are public guidance today. `systura_catalog.py` has a
  descriptive reference, not another executable entry.

## Guidance and historical classification

Migrate `systure-README.md`, `viewer/README.md`, Decisions `relationships.md`,
CLI `result-contract.md`, and protocol model `navigation-maintenance.md`,
`revision-tooling.md`, `working-with-versions.md`. Inspect CLI
`tooling-observations.md` and KAOS `verification.md` as dated evidence rather than
blindly replacing commands. CLI-D4 is an authoritative transitional decision:
replace and retire under slice 5, not a textual command update.

Preserve closed Munera task evidence and DCLI/SCLI historical model content.
Task 024 references are implementation history or outstanding checklist instructions.
No old script-name matches were found in `skills/` or `.psi/` Markdown/Python files.
Recheck workflow commands and aliases during final audit; a name search alone does
not prove absence of indirect callers.

Inventory commands: `git grep -l -E 'systura_(review|maintain|relationships)|review\\.main|maintain\\.main|relationships\\.main'`,
`git grep -n 'main(' -- tests/test_systura*.py`, and filesystem grep under
`skills/` and `.psi/`. Read capability parsers, run handlers, fixture helpers,
and publication/lock child programs to classify matches.
