# Preservation and history verification

Source baseline: `64cf12a2bb437622e86bb78ab8e047249f9737ea`.
The worktree was clean before verification. No runtime or test changes were needed.

## Command and result

Run from the repository root in the foreground:

```sh
python3 -m unittest tests.test_systura_capture tests.test_systura_history tests.test_systura_revision tests.test_systura_revisions tests.test_systura_pin tests.test_systura_line_endings tests.test_systura_storage_layout tests.test_systura_model_migration tests.test_systura_direct_publication tests.test_systura_retained_journal tests.test_systura_index_modes tests.test_systura_directory_modes tests.test_systura_maintain tests.test_systura_navigation
```

Result: 196 tests, 310.115 seconds, exit 0. No failures, errors, or skips.
`git status --short` remained empty after the run; `git diff --check` passed.

## Evidence boundaries

- History tests exercise exact commit selection, moved and archived paths, retained
  revision identity, branches and merges, unavailable history, and read preservation.
  Storage-layout and model-migration tests check retained literal content and original
  metadata rather than reinterpret old occurrences using current paths.
- Revision and pin tests retain material/non-material rules, retained allocation
  checks, explicit prepared revisions, semantic rejection, and pending-state rules.
  Line-ending tests compare authored bytes with CR, CRLF, and other accepted separators.
- Direct-publication tests check index and HEAD preservation, unrelated staged changes,
  capture changes, conflict-file changes, symlink targets, and refusal before publication.
  Maintenance and navigation tests retain lifecycle and derived-navigation contracts.
- Fixed retained-journal tests recover pre-consolidation bytes without changing index
  or HEAD. Later edits cause refusal while all bytes and the journal remain intact.
  The fixed fixture was not regenerated.
- Index-mode and directory-mode tests reject unsafe current and retained catalogs,
  compare tree state and raw Git index bytes, and check journal absence.
- Storage tests include Decisions isolation from absent or malformed Entities data
  and the migrated viewer adapter's retained-content read.

These are existing state-based tests with real Git repositories and public CLI
processes, plus direct internal checks where the existing suite tests capture,
publication, or revision-model logic. Not every test enters through a public process.
Successful writes can change their declared outputs; preservation claims apply to
unrelated state and each operation's existing guarantees, not to all repository bytes
across writes.

This bounded run completes the slice-3 preservation/history check. It does not replace
slice 6's filesystem-discovered suite, final viewer runs, caller audit, or acceptance
mapping. It does not establish semantic approval, protocol conformance, or production
readiness. No browser feature testing was needed for this verification-only slice.
