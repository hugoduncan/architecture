# Implementation acceptance review

Reviewed 2026-11-19 against the eight design criteria. No implementation follow-up
was found. This is implementation evidence, not independent approval or task closure.

| Criterion | Evidence and result |
|---|---|
| 1. Optional preview and direct apply | `test_systura_direct_publication` exercises public pin, init-marker, change, retire, restore, reindex, and build. Revision coverage also exists in `test_systura_revision`. Results distinguish preview/write, omit request/token, and preserve state on preview. Direct apply needs no saved artifact. |
| 2. Semantic inputs | Authoring semantic-input tests run both modes. Pin, revision, init, conflicts, and maintenance suites retain target-pending, classification, allocation, catalog, and pin-preservation checks. Parsers still require affirmation and applicable classification/reason inputs. |
| 3. Current inputs | Revision, pin, init, maintenance, conflict, and build tests apply current valid inputs after preview. Direct-publication tests separately refuse changed execution captures. No saved-request loader or adapter remains. |
| 4. Execution safety | Shared CLI lock covers capture through result construction. The publisher rechecks even no-op proposals, validates destinations, journals changes, and uses atomic replacement. Direct-publication and operation-lock tests cover competing processes, changed HEAD/index/refs/conflicts, symlinks, semantic changes, and unfinished journals. Public recovery tests cover rollback and later-edit refusal. |
| 5. Old syntax and Git preservation | Public obsolete-syntax tests require structured usage failures and preserve caller files and repository state. Family checks preserve HEAD, staged bytes, and unrelated working bytes. Post-write results report pending state; no staging or commit operation was introduced. |
| 6. Interface agreement | Inspected all three public help outputs, parsers, shared result construction, interface mapping, and maintained result guide. Clarified optional preview in maintenance help and invocation-local conflict capture in relationship help. Existing viewer read-contract/process evidence remains valid. |
| 7. Model reconciliation | CLI-R4/R11 revision 2 and CLI-D2 record the selected policy. CLI-D1/D14 are retired; historical task allocations and unassessed relationships remain intact. The DCLI trial is explicitly historical, not current runtime evidence. |
| 8. Bounded verification | The preceding regression pass reports 331 CLI/viewer-contract tests and 18 viewer-process tests passing. This review reran 64 authoring, direct-publication, operation-lock, and viewer-contract tests: all passed in 29.281 s. Relationship check passed with 183 nodes, 464 edges, exact indexes, no pending records, and 169 incomplete-pin diagnostics. `git diff --check` passed. |

## Evidence limits

- Tests use real temporary Git repositories, files, and processes, without mocks.
  This pass changes help and task documentation only; no new behavior test is needed.
- Recovery tests construct representative partial journals. They do not kill a process
  during each publication instruction or establish power-loss durability.
- Advisory locks do not coordinate editors, Git, or other worktrees. Capture checks
  do not prove protection against arbitrary external edits after the final check.
- No full browser discovery, production readiness, measured savings, authenticated
  review, or semantic approval is claimed. The 169 unassessed links remain unassessed.
- No component, dependency, schema, or policy was added in this review. No Clojure
  files changed, so Clojure-specific checks do not apply.
