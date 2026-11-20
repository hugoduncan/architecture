# Final acceptance evidence

Source: `d3e1957` (2026-11-19). The worktree was clean before verification.
No runtime or test changes were needed in this pass. Existing real-process,
real-Git, and state-based checks were reused without mocks.

## Regression runs

The foreground command was `python3 -m unittest` followed by these modules,
selected by sorted filesystem discovery of `tests/test_systura_*.py`, excluding
`test_systura_viewer_*`, then adding the viewer contract suite:

```text
tests.test_systura_authoring
tests.test_systura_capture
tests.test_systura_catalog
tests.test_systura_conflicts
tests.test_systura_decimal_limits
tests.test_systura_direct_publication
tests.test_systura_directory_modes
tests.test_systura_graph
tests.test_systura_history
tests.test_systura_index_modes
tests.test_systura_init
tests.test_systura_legacy_entries
tests.test_systura_line_endings
tests.test_systura_maintain
tests.test_systura_model_migration
tests.test_systura_navigation
tests.test_systura_operation_lock
tests.test_systura_parser_composition
tests.test_systura_pin
tests.test_systura_protocol_scope
tests.test_systura_retained_journal
tests.test_systura_review
tests.test_systura_revision
tests.test_systura_revisions
tests.test_systura_status
tests.test_systura_storage_layout
tests.test_systura_unified_cli
tests.test_systura_unified_operations
tests.test_systura_viewer_contract
```

Result: 358 tests, 389.762 seconds, exit 0; no failures, errors, or skips.

Separate foreground command:

```sh
python3 -m unittest tests.test_systura_viewer_process tests.test_systura_viewer_preservation tests.test_systura_viewer_launcher
```

Result: 24 tests, 19.999 seconds, exit 0; no failures, errors, or skips.
No discovered non-viewer module was excluded. Other viewer modules (browser,
rendering, HTTP, ordering, and related UI checks) were excluded as specified in
plan.md: this task changes the CLI route, not browser features. These results do
not establish full viewer or protocol conformance.

## Acceptance mapping

| Criterion | Evidence |
| --- | --- |
| 1: operations and retirement | `unified_operations` covers all 18 operations; `legacy_entries` checks direct execution rejection and absent public entry functions. All three files remain internal modules. |
| 2: help and admission | `unified_cli`, `protocol_scope`, and `parser_composition` cover help depth, both flags, global values, invalid input, literal operands, and Git traces with positive controls and barriers. Empty Git traces do not prove absence of all filesystem reads. |
| 3: ownership and recovery | `operation_lock` and `direct_publication` exercise real production dispatch with synchronized competing processes, release, and journal admission. The guard covers handler result construction, not later JSON serialization or exception-result construction. |
| 4: contracts and preservation | All 358 regression tests pass, including retained-journal bytes captured before consolidation, history, revision/pin, capture, publication, and storage tests. See also preservation-verification.md for the bounded guarantees. |
| 5: viewer reads | Viewer contract and separate process/preservation/launcher suites pass for all six reads, unchanged launch syntax, results, and repository preservation. The storage-layout viewer case is included in the full run. |
| 6: callers and guidance | Caller audit plus the final reference classification below; no supported legacy route found. |
| 7: isolation | `storage_layout` checks absent/malformed Entities data and preservation; `unified_cli` rejects Entities/analysis. No such runtime support is claimed. |
| 8: records and model | CLI-D5/CLI-D6 record the choices; CLI-D4 is retired at revision 2. Allocation/source evidence and ucli-verification.md record uniqueness, baseline, 9 entities, 19 local links, and bounded checks. DCLI/SCLI have no diff from the pre-implementation baseline `e43ddcb`. |

## Final reference classification

Repository-wide `git grep` for the three old script filenames found only:

- `munera/closed/`: historical designs, results, snapshots, and one-off verification
  scripts. These are not maintained CLI callers.
- This task's implementation and source-allocation records: historical migration
  evidence and internal source locators.
- KAOS `verification.md` and CLI `tooling-observations.md`: dated observations.
- Archived CLI-D4: retired interface choice. CLI-D5 names the routes to remove,
  not supported commands.
- DCLI definitions/model: preserved historical trial evidence.
- UCLI capability definitions: internal source-module locators.

A broader old-capability-name search in scripts/tests found internal router imports,
a catalog responsibility comment, parser-composition imports, a maintenance proposal
fixture import, a test-module command example, and an intentional invalid group operand.
Legacy rejection tests also construct filenames dynamically; these remain intentional.
Recursive searches under `.psi/` and `skills/` found no old capability names.
Inspection of public `main` definitions/calls found the unified entry, shared guarded
service, and separate viewer launcher, not an alternate capability entry. See
caller-audit.md for the prior helper and embedded-process inspection. Search scope
is this checkout, not external automation.

## Limits and final scope review

CLI-D5 Addresses CLI-R6/CLI-R14 and CLI-D6 Addresses CLI-R17 remain unassessed
without pins. No review judgment or semantic approval is inferred. UCLI structural
checks and source inspection do not establish runtime conformance. Prototype maturity
is unchanged; no production-readiness or future-feature claim is made.

The task diff contains routing, tests/fixtures, caller/guidance migration, required
model records, and task evidence. Historical DCLI/SCLI content is unchanged.
The closed task-023 navigation repair preserves its logical target and historical
revision claim. No new component, dependency, schema, or design choice was added in
this final pass. `git diff --check` passed; the final staged/unstaged review is
limited to task evidence and orientation updates. Implementation is complete;
independent implementation review and task closure are separate actions.
