# Implementation checklist

Design choices and inventories are complete in [design-steps.md](design-steps.md).
All items below are implementation work, in [plan](plan.md) slice order. Record
commands, outcomes, limits, and commit references in `implementation.md` as work
completes. Do not treat unchecked items as unresolved design choices.

## 1. Baselines and edit boundary

- [x] Record the pre-change tool SHA, available Python/Node/Chromium versions, and focused test commands in `implementation.md`.
- [x] Build the real Git fixture for preservation case A using existing helpers: multiple models, active/retired records, cross-model pins, retained states, and clean/pending variants.
- [x] Capture old-tool current/find/node/graph/history/resolve results and fixture commits for repeatable comparisons against identical states with new tools.
- [x] Capture case-C active/archived index bytes, definition paths, file inventory, and Git staging entries before migration.
- [x] Create an explicit documentation edit manifest from `design/documents.md`, identifying maintained sections, preserved historical sections, and allowed content/title edits.

## 2. Optional source declarations

- [x] Implement the exact Entity/Model field recognition in `design/retained-reads.md` within the existing catalog parser, with path matching and `invalid-catalog` line/location diagnostics.
- [x] Add table-driven checks for every accepted heading/labelled form, backticks, absent/repeated/dual declarations, mismatches, empty/multiline values, and independent index/path mismatch.
- [x] Add exclusion checks for Subject prose, longer headings, inline mentions, fenced/indented code, and block quotations.
- [x] Verify declaration enforcement in current, archived, retained, reindex, and init preparation paths without adding mandatory fields or changing source bytes.
- [x] Run focused catalog/init/history tests; record retained-commit versus current-state failure attribution and unchanged adoption/capture support limits.

## 3. Coordinated CLI and viewer migration

- [x] Rename grouping attributes and internal uses in catalog and maintenance code to `model`, preserving tuple positions, exact-state comparison, directory discovery, row values, and same-model restrictions.
- [x] Rename every graph/current/find and retained history/resolve grouping result location listed in `design/interfaces.md` to `model`.
- [x] Change the shared CLI envelope to `systura/2` for all non-help results without changing request, conflict-file, or journal formats.
- [x] Update service node/occurrence validators to require string `model` and reject `entity`, including equal or unequal dual keys, while preserving unrelated extra-field handling.
- [x] Update browser admission to accept only `systura/2` successful results and attach CLI-error evidence only for that version; keep unversioned transport failures separate.
- [x] Rename local viewer facet/filter state, counts, groups, map clusters, selectors, labels, and wiring across presentation/app/render/HTML without changing sorting or adding HTTP parameters.
- [x] Update executable Python and viewer fixtures, assertions, and selectors to the new contract; preserve closed-task mockups and legitimate entity content.
- [x] Add producer checks for all grouping locations, including null current node with pending record, empty graphs, archived nodes, and retained metadata with/without content or exact selection.
- [x] Add service/browser rejection checks for missing/null/old/unsupported markers, missing/non-string model values, legacy/dual keys, and unsupported error evidence at their respective validation boundaries.
- [x] Verify shared markers for field-free reads, previews, apply, recovery, and errors through all three CLI entry points, retaining error and exit codes.
- [x] Verify saved-preview request/token extraction accepts unchanged valid inputs regardless of the old outer marker and still rejects invalid requests/tokens; retain conflict/journal validation coverage.
- [x] Run focused producer, service, browser-read, and pure presentation tests before committing the coordinated boundary change.

## 4. Maintained documentation

- [x] Update root protocol fields/path/index guidance and its standalone skill copy, preserving symlinks and the four-column headerless layout.
- [x] Update independent development index, glossary, navigation, attachments, and relationship guidance; preserve dated task-012 allocation evidence.
- [x] Update grouping terminology in the 19 active definitions reviewed in the manifest; preserve titles, revisions, and relationships.
- [x] Reconcile VIEW-D7’s explicit result-version choice with the maintained result reference; record its materiality treatment without inventing review evidence.
- [x] Write `systura/systura-cli/result-contract.md` with the complete envelope, operation payloads, pending/retained semantics, errors, source compatibility, and unchanged input boundaries; reconcile current locking behavior with CLI-D1.
- [x] Link that contract from the CLI index, revision-tooling guide, viewer integration boundary, and viewer README; update schema pointers in CLI/catalog/graph modules without deleting historical evidence links.
- [x] Update remaining maintained usage examples and workflow sections from the manifest, retaining archived definitions, dated accounts, actual entity meanings, and task-018 content.

## 5. Preservation and integration evidence

- [x] Compare old/new case-A outputs on identical fixture states, normalizing only marker/key names; assert identity, content, provenance, occurrence partitions, edges/pins, and clean/pre-existing pending states.
- [x] Verify case-A reads preserve source/index bytes and staging entries, with existing lock artifacts outside catalog data.
- [x] Exercise all four case-B HEAD/index/working states for a reviewed non-material Entity-to-Model edit at the same revision, checking pending metadata and reviewable-edge status precedence.
- [x] Verify both committed exact states remain retrievable at one revision with original blobs/provenance through history/resolve, content options, and CLI exact-commit selection.
- [x] Verify case-B title/index edits remain pending, inconsistent edits fail, and existing new/deleted-ID and pin-change regressions pass.
- [x] Verify case-C coherent relationship build/reindex preview/apply preserves index bytes/paths; stale-index repair retains grouping identity and cross-model maintenance requests fail.
- [x] Compare real-repository ID/model/path/index-layout fields against the manifest baseline, allowing only reviewed content/title changes and preserving retained indexes and archived definitions.
- [x] Run pure viewer tests and one or two real-browser exploration smoke checks covering model filtering, grouping, and retained detail through the public service.
- [x] Run existing Python regression in the foreground and record results, unavailable checks, and manual/pure-only evidence limits under VIEW-D21.

## 6. Audit and handoff

- [x] Audit entity/entities and `systura/1`, including `.psi/workflows`; fix stale active grouping references and record classified exceptions.
- [x] Check documentation links, protocol-copy agreement, model validation, and derived-index consistency without modifying historical sources or relationship pins to hide findings.
- [x] Update current orientation in `mementum/state.md` and `munera/plan.md` only with verified implementation status.
- [x] Record acceptance-criterion evidence, remaining blockers, and preservation limits in `implementation.md`; reconcile decision artifacts with actual choices and leave task closure for review.

## 7. Test-review follow-up

- [x] Move `test_saved_preview_wrapper_does_not_version_requests` out of `MaintenanceFixture` into one concrete test class in `tests/test_systura_maintain.py`. Discovery currently runs the same new real-Git test five times: on the fixture and on ChangeLifecycleTests, ConflictTests, RecoveryTests, and ReindexTests. Keep its contract assertions, but run this case once.
- [x] Add a byte-exact retained-content case for the new Entity/Model compatibility boundary. The new history test compares stripped text; the migration test uses `Repo.git`, which enables universal-newline conversion and strips output before adding a newline. Use raw Git blob bytes and a source with CRLF and significant trailing whitespace to check `history` and `resolve` content encoded as UTF-8, including exact-commit selection. Do not normalize either side. Keep this within the existing retained-read test budget; it must detect newline or whitespace normalization prohibited by `design/retained-reads.md`.

## 8. Test-shaper follow-up

- [x] Isolate the unsupported request-version case in `tests/test_systura_maintain.py::ReindexTests.test_saved_preview_wrapper_does_not_version_requests`. It currently replaces the request with `{'version': 2}`, so missing required fields can reject it even if version validation is removed. Copy the valid preview request and change only its version; assert the `usage` error for malformed requests so a later token mismatch cannot satisfy the check. Keep this in the existing test. The assertion must fail if unsupported request versions are admitted by request validation.

## 9. Documentation-review follow-up

- [x] Add a concise migration notice to `systure-README.md` and `ramora/systura-viewer.md`, linked to the maintained result contract. The primary adoption guide currently changes only the path placeholder, and the Ramora guide does not mention the result change. State that all non-help CLI results now use `systura/2`, grouping metadata uses only `model`, and bundled consumers reject old results. Distinguish this breaking output change from optional legacy Entity source declarations and unchanged stored paths/index values and request versions. A reader starting at either guide must be able to discover the compatibility boundary without reading task artifacts.
- [x] Refresh current migration and verification summaries in `systura/INDEX.md`, `viewer/README.md`, and `ramora/systura-viewer.md`. The index still says task 019 tracks remaining documentation and preservation checks. The viewer guides still use current claims such as “now 123” Node tests and “last” full regression of 408 Python tests, despite task 019 slice 5e recording 124 Node and 426 Python tests, including browser checks. Preserve attributed task-016 evidence, but distinguish it from task-019 verification and link to the latter. Keep later focused-test changes and the lack of a subsequent full rerun explicit; do not imply new test execution or approval.

## 10. Documentation-review follow-up

- [ ] Correct the closing status in `systura/systura-viewer/INDEX/integration-boundary.md`: it still says whole-model spatial graph layout is deferred. The maintained guide contradicts VIEW-D27, `viewer/README.md`, and the implemented model clusters in `viewer/presentation.mjs::modelMapLayout`. State that the fixed Model map is implemented, link to its choice or usage limits, and keep review judgments and writes deferred. Preserve the attributed task-015 evidence rather than presenting it as verification of the later map. The eight checks in `viewer/tests/model-map.test.mjs` pass; this review did not rerun browser or full regression tests.
