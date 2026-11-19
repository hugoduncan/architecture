# Implementation notes

## 2026-11-18 — Terminology recorded; migration not started

Created task 019 and D35 at the user's request. Inspected representative catalog,
graph, and viewer uses of entity as grouping metadata. The full interface/history
inventory remains open. Added orientation notes that distinguish selected terminology
from current grammar/tool behavior. No code, public schema, path value, revision
pin, or viewer behavior was changed. D35 adds no relationship assertions.

## 2026-11-19 — Architecture review

- No architectural review feedback. Scope unchanged; task plan and steps not reviewed.
- `ramora/META.md` and `doc/architecture.md` are absent. Used
  `ramora/system-design/INDEX.md`, its metamodel and principles, `AGENTS.md`,
  `systura.md`, D35, and the Systura development, CLI, and viewer descriptions.
- For later compatibility decisions: `systura/systura-cli/INDEX.md` states prototype
  maturity, not a stable public interface guarantee. A breaking rename is not
  excluded on that basis; retained-history and safety obligations still apply.

## 2026-11-19 — Ambiguity review

- Ambiguity review added 4 new design steps and recorded project decisions 2–4
  and task decision 3. Scope unchanged; task plan and steps not reviewed.
- Targeted checks: `scripts/systura_cli.py` owns the shared `systura/1` envelope;
  `scripts/systura_viewer_contract.py` and `viewer/reads.mjs` check that marker.
  The service validator permits extra fields, so changing its required field
  alone would not reject dual grouping keys.
- `systura-protocol/definition-fields.md` already requires repeated grouping
  declarations to match the path. The inspected catalog loader derives grouping
  from paths/indexes; do not assume that it enforces authored declarations. The
  source-field design follow-up must address this distinction, not add a required
  field or use a global prose search as a parser.

## 2026-11-19 — Inconsistency review

- Inconsistency review added 1 new design step and project decision 5. Removed
  the index-preservation acceptance exception that contradicted D35 and the frozen
  invariants. Scope and invariants unchanged; task plan and steps not reviewed.

## 2026-11-19 — Design-follow-up handoff

- Check `Record.key()` in `scripts/systura_catalog.py` when defining preservation
  evidence: it includes exact source bytes and indexed metadata, and also drives
  occurrence grouping in `History.occurrences()` in `scripts/systura_history.py`.
  Preserve that distinction between exact states, not just revision numbers.
  Historical metadata and literal content are emitted separately there;
  `scripts/systura_graph.py` has the current node projection. Check both projection
  paths rather than assuming one field change covers current and retained reads.

## 2026-11-19 — Design follow-ups completed

- All five actionable follow-ups are specified; no `SCOPE_QUESTION:` items were
  present. No runtime or protocol migration was performed.
- Before implementation, reconcile `plan.md` and `steps.md`: they still describe
  compatibility selection as open and task creation as the current phase. The
  selected policies and completed design evidence now supersede those assumptions.
- Read frozen task-012 plans with current code, not as unchanged implementation
  truth: `plan/snapshots.md` says previews create no lock, but CLI-D1 and the current
  shared entry boundary lock reads and previews. Do not copy that old assertion
  into the maintained result reference.

## 2026-11-19 — Architecture review after design follow-ups

- No new architectural review feedback on the completed interface, document,
  retained-read, and preservation sections. The versioned result change preserves
  storage authority and the public CLI/viewer boundary. No new design steps;
  frozen scope unchanged. Task plan and steps not reviewed.

## 2026-11-19 — Ambiguity review after design follow-ups

- No new ambiguity review feedback. The completed design sections resolve the
  earlier compatibility, source-declaration, documentation, and preservation
  questions. Existing project and task decisions remain sufficient; no new
  design steps. Frozen scope unchanged; task plan and steps not reviewed.

## 2026-11-19 — Inconsistency review after design follow-ups

- No new inconsistency review feedback within the design or against its referenced
  design sections and decisions. Existing decisions remain sufficient; no new
  design steps. Frozen scope unchanged; task plan and steps not reviewed.

## 2026-11-19 — Plan ambiguity review

- No new actionable ambiguity review feedback on `plan.md` and `steps.md`, checked
  against the design sections, decisions, and referenced code/tests/docs. No new
  design steps; `steps.md` unchanged. Plan inconsistency review remains separate.

## 2026-11-19 — Plan inconsistency review

- No new actionable inconsistency review feedback across the plan, steps, design
  sections, and decisions. The current plan resolves the earlier plan-reconciliation
  note. No new design steps; `steps.md` unchanged.

## 2026-11-19 — Slice 1: preservation baseline

- Pre-change tool: `2fdc1a3c073526167bd2fe2017f8fbc2972ec459`. Python 3.14.6,
  Node v26.12.0, Google Chrome 157.0.8103.79 at the standard macOS application path.
  No separate actor-step worktree or PR metadata was supplied; used the current
  repository and task 019 only.
- Captured real Git history and clean/pending public reads in `baseline/`; see its
  README for exact-state replay. The Git bundle preserves commit identity, while
  text snapshots preserve working bytes and staging evidence. Do not regenerate
  old results with migrated tools. No runtime/schema changes or new components.
- `documentation-edit-manifest.md` defines candidate sections and preserved history;
  actual governing edits still require materiality review. Real-repository baseline
  includes all tracked Systura paths/indexes and archived-definition hashes.
- Verification: capture completed with preservation assertions; graph tests passed
  (13), history tests passed (24), using `python3 -m unittest discover -s tests -p
  'test_systura_graph.py'` and the same command for `test_systura_history.py`.
  Browser version was checked; browser behavior was not tested in this slice.
- Next: optional declaration parsing (slice 2). The fixture intentionally lacks a
  relationship index; establish coherent derived relationships before slice-5
  maintenance checks. Baseline reads cover working selection plus retained/exact
  resolution; broader migration contract and pending-state cases remain unchecked.

## 2026-11-19 — Slice 2: optional source declarations

- Added bounded Entity/Model validation to the existing catalog parser and
  reindex definition preparation. Init and retained classification use the same
  check. No new component, dependency, required field, or result-schema change.
  Existing task decision 4 governs this implementation.
- Heading values end at the next ATX heading of any level. All nonblank source
  lines in that section count toward its single-line limit; fenced examples do
  not become separate declarations. Errors identify the declaration line/path.
- Pure table-driven tests cover syntax, exclusions, index/path independence,
  archived records, and preparation. Real Git tests retain both label forms at
  one revision and check original content plus retained/current error attribution.
  Source snapshots remain unchanged. No mocks or Clojure changes were needed.
- Verification: `python3 -m unittest discover -s tests -p '<file>'` passed for
  `test_systura_catalog.py` (32), `test_systura_history.py` (25),
  `test_systura_author*.py` (21), `test_systura_maintain.py` (51),
  `test_systura_init.py` (11), and `test_systura_capture.py` (4).
  Existing adoption/history/capture regressions pass; their support limits are
  unchanged. `git diff --check` passed. Full regression and browser checks remain
  in slice 5; this slice changes no viewer behavior.
- Next: slice 3 must migrate all result producers and bundled consumers together.
  Internal `entity` attributes and `systura/1` remain intentionally unchanged here.

## 2026-11-19 — Slice 3: coordinated result boundary

- CLI results now use `systura/2`; current, find, graph/node, and retained metadata
  expose `model`. Catalog exact-state tuples retain their positions and values.
  Service validators reject legacy/dual keys, without rejecting unrelated fields.
  Viewer filters, cards, map clusters, and selectors now use model. Semantic UI
  entity vocabulary and optional Entity source syntax are unchanged.
- No new component, dependency, request format, or stored catalog edit. Existing
  project decisions 2–3 govern the breaking result change. Saved-preview extraction
  accepts old or absent outer markers while still rejecting invalid requests/tokens.
- Verification: Python catalog/graph/history/service-contract/process/maintenance
  suite passed (158 tests); graph rerun with all projection locations passed (14).
  Maintenance/contract/process/review/conflict suite passed (108), including marker
  assertions in shared real-CLI helpers. Pure viewer suite passed (124). Tests use
  real Git, pure values, and real Fetch data URLs, not mocks. No Clojure work.
  `git diff --check` passed. A sorted facet-key expectation needed lexical reordering
  after the rename; the corrected test passes.
- Next: slice 4 documentation. Do not regenerate frozen baseline results. Full
  regression, browser smoke, and separate preservation comparisons remain slice 5;
  no browser execution or complete acceptance claim is made in this slice.


## 2026-11-19 — Slice 4a: root protocol guidance

- Updated path/index/maintenance terminology in root protocol guidance and its
  standalone copy. Documented the implemented optional Model/Entity source forms
  and the distinction between model membership and Subject. No code, component,
  dependency, numbered definition, revision, pin, or stored index changed.
- Verification: real catalog tests passed (32), real history tests passed (25),
  using `python3 -m unittest discover -s tests -p 'test_systura_catalog.py'`
  and the same command for `test_systura_history.py`. `git diff --check` passed.
  Root/copy equality and unchanged symlink targets checked. No mocks or Clojure
  changes were needed. No browser or full-regression claim for this documentation slice.
- Next: finish slice 4 with independent development guidance and active-definition
  materiality review, then the maintained result reference and its consumers' links.
  The root optional-field rules now contain the source grammar; do not add a
  mandatory field or rewrite legacy source bytes. Cases A–C remain unverified.

## 2026-11-19 — Slice 4b: independent development guidance

- Updated the five independent guidance documents listed in the manifest. No
  numbered definition, stored index, component, dependency, or runtime changed.
  Kept the dated task-012 allocation account as historical evidence.
- Verification: `python3 -m unittest discover -s tests -p
  'test_systura_catalog.py'` passed (32 tests);
  `python3 scripts/systura_relationships.py check` and `git diff --check` passed.
  Tests use real catalog data, not mocks. No Clojure changes were needed.
- Next: active-definition materiality review and the maintained result reference
  remain in slice 4. No new tests are needed for this terminology-only slice;
  cases A–C and full integration remain open.

## 2026-11-19 — Slice 4c: active grouping definitions

- Updated 19 active definitions; the manifest records non-materiality and preserved
  meaning. No title, index, revision, relationship, pin, component, or dependency
  changed. No new tests are needed for these wording-only changes.
- Verification: catalog suite ran 32 tests (one skipped); relationship check passed
  with 158 nodes, 394 edges, matching index, and 121 existing incomplete links.
  No relationship approval is claimed. `git diff --check` passed. No mocks or
  Clojure changes. An initial replacement also touched the substring in identity;
  the failed catalog check exposed it, and diff review corrected all such edits
  before the successful check.
- Next: VIEW-D7 explicitly selects the old version, unlike the grouping-only
  definitions. Reconcile that choice under revision/replacement rules while writing
  the maintained result reference. Remaining usage edits and preservation cases
  A–C are still open. No full-regression or browser claim for this slice.

## 2026-11-19 — Slice 4d: maintained usage and workflow terminology

- Updated the six usage/workflow surfaces in the manifest to model terminology
  and the implemented `systura/2` marker. No runtime, component, dependency,
  numbered definition, revision, pin, or stored index changed. No new tests are
  needed for these wording-only edits; existing pure viewer tests cover the
  described filtering, grouping, and admission behavior.
- Verification: `node --test viewer/tests/*.test.mjs` passed all 124 tests;
  `python3 scripts/systura_relationships.py check` and `git diff --check` passed.
  No mocks or Clojure changes. Workflow frontmatter and data flow are unchanged;
  the workflow skill's runtime documentation is absent from this checkout, and
  no workflow reload/runtime execution is claimed.
- Next: reconcile VIEW-D7 and write/link the complete maintained result reference.
  Current usage now states the implemented version, but that does not resolve
  VIEW-D7's explicit older choice. Preservation cases A–C, browser smoke, full
  regression, and final audit remain open.

## 2026-11-19 — Slice 4e: maintained result contract

- Added and linked the current result reference, split into envelope, records,
  operations, and compatibility pages. It covers unchanged input versions and
  saved-preview extraction separately from result admission. Current coordination
  follows CLI-D1; frozen task-012 schemas remain historical evidence.
- No runtime behavior, component, dependency, numbered definition, or stored index
  changed. No new tests were needed for these documentation and docstring edits.
  No Clojure work or mocks. No separate actor-step worktree or PR data was supplied.
- Verification: real graph suite passed (14); service-contract suite passed (19),
  using `python3 -m unittest discover -s tests -p 'test_systura_graph.py'` and
  `test_systura_viewer_contract.py`. New reference links resolve; all reference pages
  are below 1000 words. `git diff --check` passed. No full regression/browser claim.
- Next: VIEW-D7 explicitly selects the old result version. Apply the established
  decision replacement rules if changing that choice; do not treat it as a word-only
  edit or infer relationship approval. Preservation cases A–C and integration/audit
  work remain unchecked. The result reference itself is now available for that review.

## 2026-11-19 — Slice 4f: replace the explicit version choice

- VIEW-D30 replaces VIEW-D7; retirement advances VIEW-D7 to revision 2. Retained
  history has only the original revision 1 allocation. The manifest lists the
  exact lifecycle exception for the later case-C comparison. No grouping value,
  existing relationship target, pin, runtime, or dependency changed.
- VIEW-D13 retains its unpinned dependency on retired VIEW-D7, with unresolved
  applicability stated. New Addresses links are unassessed. No approval is claimed.
- Maintenance retire preview failed before writes because the repository contains
  `.psi/skills/terminology.md`, a symlink rejected by its navigation scan. Applied
  the bounded definition/index/navigation edits directly under the protocol rules;
  did not change symlinks or broaden maintenance tooling. Relationship build preview, explicit apply, and check passed. Existing maintenance behavior needs no task-scope code change.
- Verification: real service-contract tests passed (19); catalog tests passed (32),
  using `python3 -m unittest discover -s tests -p 'test_systura_viewer_contract.py'`
  and `test_systura_catalog.py`. `git diff --check` passed. No new tests needed for
  the modeled decision change; no mocks or Clojure changes. No separate actor-step
  worktree or PR metadata was supplied. Full integration remains unchecked.
- Next: cases A–C must distinguish the deliberate VIEW-D7 lifecycle change from
  projection-only preservation. All slice-5 and final-audit items remain open.

- Verification correction: the first build only previewed index changes, so its
  following check reported index drift. Applied a fresh saved preview and reran
  check successfully before handoff; the derived index is now coherent.

## 2026-11-19 — Slice 5a: projection-only preservation

- Added `verify-projection.py`, a task-local replay check using the frozen bundle,
  real Git, and the public CLI. It refuses an occupied fixture path and removes
  only its own clone. No production component, dependency, or schema changed.
- All 14 recorded clean/pending reads match complete old results after only the
  `format` marker and structured grouping-key rename. This covers literal content,
  retained occurrence partitions, provenance, pins, and existing pending metadata.
  Exact files (including active/archived indexes) and staging entries match before
  and after each read. Git-internal lock artifacts are outside this file oracle.
- Verification: `python3 munera/open/019-decisions-model-scope-terminology/verify-projection.py`
  passed (one test, 14 command comparisons); `git diff --check` passed. The first
  run exposed a test-oracle typo (`schema` instead of `format`), corrected before
  the passing run. No mocks or Clojure changes; the requested Clojure standards
  do not apply to these Python-only changes. No actor-step worktree or PR metadata
  was supplied.
- Next: case B must exercise all four HEAD/index/working combinations separately;
  this replay proves unchanged projection, not source-edit behavior. Case C,
  browser smoke, full regression, and final audit remain open. Frozen baseline
  artifacts were not modified. No new project or task decision was needed.

## 2026-11-19 — Slice 5b: source-edit preservation

- Added real-Git case-B tests in `tests/test_systura_model_migration.py`. Matching
  Entity-to-Model edits retain revision 1 across all four HEAD/index/working states.
  Pending endpoint status takes precedence over a matching pin. After commit,
  both exact source states remain available through history and resolve, with and
  without content and with exact commit selection. Reads preserve files and staging.
- Matching title/index changes remain pending; inconsistent working edits fail as
  invalid catalogs. Existing history and status regressions cover new/deleted IDs
  and pin changes. Fresh status is not approval. No production component, dependency,
  schema, or design-policy change; no new Systura decision is needed.
- Verification: `python3 -m unittest discover -s tests -p` with
  `test_systura_model_migration.py` (2), `test_systura_history.py` (25), and
  `test_systura_status.py` (17) passed. `git diff --check` passed. No mocks or
  Clojure changes; Clojure standards are not applicable to this Python-only slice.
- Next: case C must check coherent maintenance, stale-index repair, cross-model
  rejection, and the real-repository manifest exception for VIEW-D7/VIEW-D30.
  Browser smoke, full regression, and final audit remain open. Frozen baseline
  artifacts are unchanged. No separate actor-step worktree or PR data was supplied.


## 2026-11-19 — Slice 5c: maintenance storage preservation

- Added real-Git case-C checks for coherent relationship build and reindex
  preview/apply. Exact file bytes and staging entries stay unchanged across
  multiple models, archived records, and a pinned cross-model relationship.
  A stale derived title is repaired without changing definition paths or models;
  a cross-model move fails without writes. No production component, dependency,
  schema, or design-policy change; decision artifacts need no new choice.
- Verification: migration tests passed (4); maintenance tests passed (56), using
  `python3 -m unittest discover -s tests -p test_systura_model_migration.py` and
  `test_systura_maintain.py`. `git diff --check` passed. The initial new test
  expected the wrong error category; corrected it to the existing
  `invalid-maintenance` contract. No mocks or Clojure changes.
- Next: compare the real repository with the frozen manifest baseline, including
  the VIEW-D7/VIEW-D30 lifecycle exception. These fixture tests do not establish
  real-repository preservation. Browser smoke, full regression, and final audit
  remain open. No separate actor-step worktree or PR metadata was supplied.


## 2026-11-19 — Slice 5d: real-repository storage comparison

- Added the read-only `verify-repository.py` check against the frozen baseline.
  All type-index bytes match after only the explicit VIEW-D7 retirement and
  VIEW-D30 addition. Four-column layout, all other IDs/titles/model values/paths,
  and existing relationship rows are unchanged. The only added relationship rows
  are VIEW-D30's five declared links. File inventory changes match the manifest:
  the decision move/addition and five maintained result-reference files.
- Pre-existing archived definitions match their SHA-256 hashes. Baseline indexes
  and archive blobs remain retrievable unchanged at the pre-migration commit.
  This check does not claim that edited active definitions retain identical bytes
  or that new links have approval. No runtime, component, dependency, or policy
  changed; decision artifacts remain applicable.
- Verification: `python3 munera/open/019-decisions-model-scope-terminology/verify-repository.py`
  passed all 3 tests. Checks use real Git and file data without mocks. No Clojure
  changes; its coding standards are not applicable to this Python-only slice.
  `git diff --check` passed. No separate actor-step worktree or PR data was supplied.
- Next: run pure viewer tests, affected-flow browser smoke, and the full Python
  regression, then finish the terminology/link audit and acceptance handoff.
  This repository-specific check is task evidence, not a permanent prohibition
  on future modeled changes. Frozen baseline artifacts were not modified.


## 2026-11-19 — Slice 5e: integration regression

- `node --test viewer/tests/*.test.mjs` passed all 124 tests. Foreground
  `python3 -m unittest discover -s tests -p 'test_systura*.py'` passed all
  426 tests in 860 seconds after the correction below; no skips were reported.
  Real Chrome checks include model facets/grouping and retained detail through
  the production HTTP/CLI boundary. Existing browser coverage was reused; no new
  broad tests, mocks, dependencies, components, or production behavior were added.
- The first full run had one failure: the regional-observation test still expected
  old evidence-control locations. Updated its selectors and callback expectations
  to the existing `relationships` and `freshness-content` locations. The focused
  test and full rerun pass. Browser failures now include their stack for diagnosis.
  This is a test correction, not a result-contract or design-policy change.
- `git diff --check` passed. No Clojure changes; Clojure-specific standards do not
  apply. No separate actor-step worktree or PR metadata was supplied. No manual
  browser or spoken screen-reader verification is claimed; VIEW-D21 limits remain.
- Next: final terminology/link audit, protocol-copy and model/index checks, then
  acceptance handoff and orientation updates. Preservation evidence is recorded
  in slices 5a–5d; regression success does not imply relationship approval.

## 2026-11-19 — Slice 6: final audit and handoff

- Final classifications and acceptance evidence are in `audit.md`. No stale active
  grouping term was found; compatibility, historical, and actual-entity uses remain.
  Task summaries and orientation now state implementation complete, ready for review.
  No new component, dependency, schema, policy, or test was needed.
- Verification: catalog tests passed (32), migration tests passed (4), repository
  preservation checks passed (3). Public HEAD validation and working relationship
  check passed: 159 nodes, 399 edges, matching index, 124 incomplete links retained.
  Protocol copies match; symlinks are unchanged. Relative documentation paths pass
  after excluding ten fenced examples; anchors/external URLs were not checked.
- No mocks or Clojure changes. Full regression/browser evidence remains slice 5e;
  it was not rerun for this documentation-only audit. `git diff --check` passed.
  No separate actor-step worktree or PR metadata was supplied. No blocker remains.
- Review should preserve the explicit VIEW-D7/VIEW-D30 lifecycle exception and
  unresolved VIEW-D13 applicability. Implementation completion does not establish
  relationship approval. Task remains open for review; no further slice is identified.

## 2026-11-19 — Implementation review

- No new actionable findings; no follow-up steps added.

## 2026-11-19 — Test review

- Added 2 steps to be addressed.

## 2026-11-19 — Test-review follow-ups

- Addressed review step 1: moved saved-preview coverage to ReindexTests; discovery confirms one instance. Maintenance suite passed (52 tests).
- Addressed review step 2: strengthened the existing retained-read case with raw Git blobs, CRLF, UTF-8, and trailing spaces/tabs. History, resolve, and exact-commit content match bytes without normalization. History (25) and migration (4) tests passed; no new test case or production change. Both review steps are complete; no blockers.

## 2026-11-19 — Test-review recheck

- No new findings after the two fixes. Passed: 44 focused Python tests, 124 pure viewer tests, projection replay, and 3 repository-preservation checks. Full Python and browser suites were not rerun.

## 2026-11-19 — Test-shaper boundary review

- Added 1 step to be addressed.

## 2026-11-19 — Test-shaper follow-up

- Addressed 1 review step: copy the valid request and change only its version; assert `usage`. All 19 ReindexTests pass. Removing the version check makes this assertion fail with `stale-preview`; restored production code after the check. No blockers.

## 2026-11-19 — Test-shaper request-version recheck

- No new findings after the request-version fix. Passed: 30 focused Python tests and 124 pure viewer tests. Full Python and browser suites were not rerun.

## 2026-11-19 — Documentation review

- Added 2 steps to be addressed.

## 2026-11-19 — Documentation-review follow-up 1

- Addressed 1 review step: added linked migration notices to both entry guides.
  Checked compatibility wording against the maintained result contract; relative
  links resolve and `git diff --check` passes. No tests run; documentation only.

## 2026-11-19 — Documentation-review follow-up 2

- Addressed 1 review step: refreshed three migration/verification summaries;
  separated task-016 evidence, task-019 full regression, and later focused checks.
  Verified counts against this record, checked relative links, and passed
  `git diff --check`. No tests run; documentation only. No blockers remain.

## 2026-11-19 — Documentation-review recheck

- Added 1 step to be addressed.

## 2026-11-19 — Documentation-review follow-up 3

- Addressed 1 review step: corrected Model map status and linked VIEW-D27; kept
  task-015 evidence separate and review judgments and writes deferred. All 8
  model-map tests pass; link target exists and `git diff --check` passes.
  Browser and full regression tests were not rerun. No blockers.

## 2026-11-19 — Documentation-review final recheck

- No new findings. Passed 5 source-declaration checks and 8 Model map checks;
  maintained result-reference links resolve. Full regression and browser checks
  were not rerun.

## 2026-11-19 — Code-shaper review

- No new actionable findings. Passed 24 focused Python checks and 124 pure viewer tests. Full regression and browser checks were not rerun.

## 2026-11-19 — Closure

- Closed as completed at the user’s request after lifecycle review and knowledge
  extraction. All implementation checklist items are complete.
- Moved the task to `munera/closed/`, removed its open-plan entry, and updated
  maintained navigation links and current orientation. Earlier open-for-review
  statements describe the status at those earlier steps.
- Verification limits and unresolved relationship judgments remain unchanged.
  Task closure does not establish Systura relationship approval. No new product
  tests were run for this administrative change.
