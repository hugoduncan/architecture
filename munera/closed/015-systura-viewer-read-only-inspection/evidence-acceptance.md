# Link evidence verification

## Combined run — 2026-11-17

This map records executed evidence, not full task acceptance. Test paths below are
relative to `tests/`. Tests use real Chromium, the local service, and CLI reads
against temporary Git repositories. Semantic overrides use direct renderer inputs;
they do not replace CLI responses.

| Acceptance 6 behavior | Executed test module |
|---|---|
| Stale Depends on and Addresses questions; pending endpoints and source pin; adverse literal note | `test_systura_viewer_browser_evidence_pending_app.py` |
| Multiple exact states, explicit choice, same-key retention, different-key removal before reads complete | `test_systura_viewer_evidence_ordering.py` |
| Read-3 commit changes a compared revision or only text; separate provenance; Refresh recovery | `test_systura_viewer_evidence_agreement.py` |
| Startup known conflict; continued HEAD reads; skipped basis | `test_systura_viewer_browser_evidence_conflict_app.py` |
| Failed/absent status, unpinned basis, retained basis after failed status or removed pin, Refresh | `test_systura_viewer_browser_evidence_app.py` |
| Distinct basis/current panes at wide and narrow widths; separate working and HEAD fields | `test_systura_viewer_browser_evidence_attribution.py` |
| Findings Inspect and Close focus after filtering | `test_systura_viewer_browser_evidence_findings_app.py` |

The combined command
`python3 -m unittest discover -s tests -p 'test_systura_viewer*evidence*.py'`
passed 20 tests in 92.825 seconds. This run includes the real entry-barrier tests.

## Acceptance 7 evidence and remaining work

The combined evidence run also checks endpoint and fact overrides, fixed-state
labels, retained choice during Refresh, and initial or retained no-read basis
states. Additional runs passed:

- `test_systura_viewer_browser_history*.py`: 2 tests, 8.515 seconds; occurrence
  overrides, literal historical text, explicit basis choices, and app history.
- `test_systura_viewer_browser_observations.py`: 1 test, 3.790 seconds; finding
  overrides and observation displays.
- `node --test viewer/tests/*.test.mjs`: 69 tests, no failures or skips.

Runtime versions: Python 3.14.6 and Node v26.12.0. `git diff --check` passed.

Do not mark acceptance 6–7 complete from this run alone. The combined run does not
establish the absence of write routes or confirmation controls. Slice 8 must verify
that boundary. Overview semantic inputs are covered by the observations module. Cross-representation
identity checks in both selected states are covered by the pending-app module. Basic accessibility,
full failure coverage, offline operation, and full regressions remain separate
checklist obligations.

Successful CLI occurrences always contain exact text. False exact availability has
direct renderer evidence only. Duplicate edge keys fail catalog validation; a
successful ambiguous status entry has pure-test evidence only. These limits remain
as recorded in plan.md.

## Cross-representation check — 2026-11-17

The pending-app module passed 5 tests (35.364 seconds). Each fixture now compares
list, detail, and neighborhood-center ID, revision, lifecycle, and pending values
in working and HEAD states. Fixtures include committed, pending-source, and
pending-retirement inputs. The checks also verify separate owning state labels,
normal representation intents, and no fallback. Repository bytes, index, and HEAD
remain unchanged during browser reads. Observations passed 1 test (3.490 seconds);
Node passed 69 tests. Safety and remaining integrated acceptance stay open.

## Scheduling and browser-state regression — 2026-11-17

- `python3 -m unittest discover -s tests -p 'test_systura_viewer*ordering.py'`: 21 tests passed (64.175 seconds). Includes app, driver, evidence, history, and task-014 HTTP-response barriers.
- Browser app, observations, and pending-app modules: 7 tests passed (42.523 seconds).
- `node --test viewer/tests/*.test.mjs`: 69 passed, no failures or skips.

The first ordering run failed five task-014 tests. Their barrier URLs omitted the
selected state, and their waits assumed concurrent browser sends. Updated tests
queue replacement actions before release, then wait for regional completion.
They retain real response bodies and repository/HEAD preservation checks. App and
driver entry-barrier tests separately check obsolete display rejection and send order.
This completes the focused slice-3 run, not full integrated acceptance.

## Findings integration — 2026-11-17

Findings freshness, findings evidence, and catalog-sequence modules passed together:
3 tests (10.802 seconds). After a whole-stream unavailable-history failure, Inspect
from a retained finding performs a new status read, displays its failure, continues
both HEAD endpoint reads, and skips basis without invented provenance. The stream
keeps its own failed observation and stale entries; Close restores its control.
The catalog sequence covers malformed pins with loaded history and evidence,
including requested HEAD/reported working failures. Exact request order and
repository/index/HEAD preservation are checked. Node passed 69 tests without skips;
`git diff --check` passed. This completes slice 5, not integrated acceptance 8–12.

## Integrated ordering reconciliation — 2026-11-17

The following command passed 15 tests in 59.624 seconds, with no skips:

```sh
python3 -m unittest tests.test_systura_viewer_app_ordering tests.test_systura_viewer_history_ordering tests.test_systura_viewer_evidence_ordering tests.test_systura_viewer_browser_history_app
```

| Acceptance-8 ordering clause | Executed evidence |
|---|---|
| Page-open graph, validate, status-all order; Refresh graph held while another proposition is selected; old unsent detail drops | App ordering, real CLI entry barrier and exact HTTP/CLI order |
| Obsolete sent detail cannot replace a new selection | App ordering, entry barrier and display observation through replacement completion |
| Close during evidence read 1; no late display or reads 2–4 | Evidence ordering, entry barrier followed by completed detail reads to prove late-response consumption |
| Same-ID selection rereads node/status, keeps loaded history/text ready, and adds no Back entry | Browser history app, exact HTTP sequence and unchanged history/text |
| Refresh stales queued and sent history/text results, with explicit reload recovery | Four history ordering cases, real CLI entry barriers and retained provenance |

Each module checks repository bytes, index, and HEAD preservation. No read response
is replaced. Same-ID retention uses completed real reads, not a barrier; barriers
control the overlapping cases. Node passed 69 tests with no failures or skips;
`git diff --check` passed. No additional tests or production changes were needed.
This completes the slice-8 ordering item only. Error-code coverage, targeted
mutations, safety, accessibility, linked-worktree and offline checks remain open.

## Regional failure regression — 2026-11-17

Browser failures, catalog sequence, and history app passed together: 20 tests
(234.628 seconds), without skips. Node passed 69 tests; diff check passed.
The failure module covers initial and retained results for the six dependency
failures and non-JSON incompatible output. Catalog sequence and history app cover
retained catalog-state mismatch; history app also covers initial history failure.

The added conditional-basis test changes the real catalog only at resolve admission.
Status and endpoints remain successful, and agreement stays unchanged. Both initial
and retained basis failures report requested retained/reported working state. The
malformed index stays unchanged until fixture restoration; only explicit Inspect
recovers. Repository bytes, index, and HEAD match the original state after restoration.
No response is substituted. Initial catalog failures in the remaining regions still
need reconciliation; this run does not complete the whole failure checklist item.

## Regional catalog failure reconciliation

`test_systura_viewer_browser_failures` now covers initial and retained catalog
failures for model, detail, history, historical text, and evidence (nine subcases).
Each failed region reports working state; retained provenance remains separate,
and recovery needs an explicit action. Conditional basis catalog failures and the
integrated catalog sequence also pass. These checks complete regional failure
coverage, not the remaining safety, accessibility, or mutation obligations.

## Safety and provenance reconciliation — 2026-11-17

The observations, history, hostile-content, HTTP-policy, and browser-policy modules
passed together: 11 tests (16.211 seconds), no skips. Node passed 69 tests;
`git diff --check` passed. Observation disclosures now compare exact repository,
HEAD, scope, pending, load time, diagnostics, and visible state against eight real
reads: working/HEAD graph, validate, status-all, status-ID, HEAD node, history,
and resolve. History checks retain complete ordered commit lists and exact metadata.

Safety evidence is complementary: the hostile-content module checks literal history
and evidence text, exact large numbers, loaded controls, and GET-only read requests;
the policy modules check the live HTTP/browser boundary. The prior new-read HTTP
checks cover rejection before process admission and absent write routes. Failure
reconciliation separately covers failed and retained provenance without borrowed
observations. No response is replaced. Repository/index/HEAD preservation is checked
by the executed fixtures; linked-worktree and offline acceptance remain separate.

Together with slice-3 semantic and cross-representation checks, these results close
the outstanding acceptance-6–7 reconciliation item and the slice-8 safety item.
They do not complete accessibility, targeted mutations, full regression, or handoff.
The unavailable-occurrence and ambiguous-status evidence limits above still apply.

## Full regression — 2026-11-17

- `python3 -m unittest discover -s tests -p 'test_systura*.py'`: 412 tests
  passed in 759.327 seconds, no skips. Run in the foreground: a shell background
  launch inherits ignored SIGINT and invalidates launcher shutdown checks.
- `node --test viewer/tests/*.test.mjs`: 69 tests passed, no skips.
- Versions: Python 3.14.6, Node v26.12.0, Git 2.56.0, Google Chrome
  157.0.8103.79 on macOS.
- The first run exposed a stale renderer fixture without `pending_states`.
  The fixture now supplies the node contract's pending fields. Production is unchanged.

Acceptance 1–9 has feature and integrated evidence in this map and the completed
slice checklists: state/provenance, exploration, relationships, findings, history,
evidence, semantic presentation, failure/ordering, and safety. Acceptance 10 remains
open for native-select keyboard activation and final accessibility reconciliation.
Acceptance 11 has separate ordinary/linked-worktree and bounded OS-isolated offline
evidence in implementation.md. This full run supplies the regression part of
acceptance 12, not its Systura and documentation handoff. Renderer-only unavailable
occurrence evidence and browser non-JSON versus pure malformed-envelope evidence
retain the limits stated above. No full viewer conformance is claimed.


## Native selector keyboard activation — 2026-11-17

Keyboard and observations passed 2 tests (14.988 seconds); Node passed 69 tests,
without skips. Real key/character events select Working tree and Committed (HEAD),
then entity, type, and lifecycle facets. Facet changes preserve observations;
keyboard Clear all filters resets them. Type-ahead uses displayed labels, not
internal option values. No DOM change events or read substitutions are used.
This closes native-select activation. Final acceptance-10 reconciliation and the
Systura handoff remain open.


## Evidence source keyboard navigation — 2026-11-17

The keyboard scenario now activates Select source from target detail, verifies a
new source detail observation while evidence stays open, and checks Close focus
and Back traversal. The target-detail Close check remains in place. Keyboard and
observations passed 2 tests (16.451 s); Node passed 69 tests without skips. This
closes the source-button activation gap, not all of acceptance 10. Occurrence-choice
keyboard coverage still needs reconciliation.


## Model-summary keyboard controls — 2026-11-17

Reconciliation found no keyboard activation check for model-summary buttons.
The real Chromium test now checks names in the accessibility tree, visible focus,
and activation for entity, type, and lifecycle counts. Each applies its facet;
list totals and all five model observations stay unchanged. Keyboard reset follows.
Keyboard (including retained occurrence choice) and observations passed 3 tests
(19.344 s); Node passed 69 tests without skips. Repository/index/HEAD preservation
remains checked. Final acceptance-10 reconciliation and Systura handoff remain open.


## Narrow occurrence choices — 2026-11-17

The real keyboard occurrence scenario now uses a 320 CSS pixel viewport. Both
choices remain keyboard-operable with accessible names and visible focus. The page
and evidence controls fit before selection and after each choice with expanded
commit lists; distinct exact text and Close focus remain checked. Keyboard and
layout passed 3 tests (18.673 s); Node passed 69 tests without skips. This closes
the multiple-choice narrow-layout gap, not final acceptance-10 reconciliation.


## Narrow completed findings — 2026-11-17

The 320 CSS pixel layout check now waits for detail freshness and findings to
complete before measuring controls and page width. It expands provenance for all
five model regions and checks that the long source identity and findings Inspect
control are present. This removes a timing gap in the earlier layout evidence;
it does not complete the remaining acceptance-10 reconciliation. Layout and keyboard
passed 3 tests (19.320 s); Node passed 69 tests without skips. Repository/index/HEAD
preservation remains checked through real Chromium/HTTP/CLI reads without mocks.


## Narrow structural findings — 2026-11-17

The structural keyboard scenario now runs at 320 CSS pixels. It waits for both
findings streams, checks page width and control bounds, activates severity/reset
and both endpoint controls, and opens structural provenance by keyboard with
visible focus. A second layout check includes the selected endpoint detail and
expanded provenance. This fills the structural-diagnostic narrow-layout gap; it
does not close the final acceptance-10 reconciliation.

Verification: `python3 -m unittest tests.test_systura_viewer_browser_keyboard
tests.test_systura_viewer_browser_layout tests.test_systura_viewer_browser_observations`
passed 5 tests (26.739 s). `node --test viewer/tests/*.test.mjs` passed 69 tests
without skips. These checks use real Chromium, HTTP, CLI, and temporary Git
repositories, with repository/index/HEAD preservation checks.


## Acceptance 10 reconciliation — 2026-11-17

The following map closes basic accessibility for this prototype. It does not
claim WCAG conformance or spoken screen-reader verification.

| Clause | Executed evidence |
|---|---|
| Keyboard, labels, visible focus | `browser_keyboard`: real key events activate both state options, all facets, reset, model-summary facets, history/revision/disclosure controls, findings category/severity/reset/endpoints, Inspect, evidence endpoints, occurrence choices, and Close. The keyboard helpers check visible focus; Chromium's accessibility tree supplies control names. |
| States as text | `browser_observations`: waiting, loading, stale, failed, unavailable, empty, and completed regional displays retain explicit text. `browser_empty` checks empty model and no-match results. `browser_keyboard` checks loading and disconnection text in the accessibility tree, including polite status semantics. Earlier regional failure tests supply real dependency-failure evidence; direct renderer inputs are not substituted CLI responses. |
| Close focus | `browser_keyboard`: original detail opener, same-edge replacement in target detail, findings opener, and findings-stream fallback after category filtering. Occurrence choice also returns to its detail opener. |
| Narrow information and controls | `browser_layout`: 320 CSS pixels, long IDs and exact large revisions, completed freshness findings, expanded model provenance, history/full commits, historical text, and all evidence panes. Keyboard occurrence and structural scenarios add multiple exact choices, expanded commits, structural diagnostics, and endpoint details at the same width. Page overflow and visible control bounds are checked. |

Verification: `python3 -m unittest tests.test_systura_viewer_browser_keyboard
 tests.test_systura_viewer_browser_layout tests.test_systura_viewer_browser_observations
 tests.test_systura_viewer_browser_empty` passed 6 tests (27.868 s), no skips.
`node --test viewer/tests/*.test.mjs` passed 69 tests, no skips. These tests use
real Chromium, HTTP, CLI, and temporary repositories, with preservation checks.
No missing acceptance-10 case was found in this reconciliation; no production
change or additional test was needed. Slice 8 is complete. Acceptance 12 still
needs Systura decision reconciliation and final record/link validation.

## Final handoff validation — 2026-11-17

Acceptance 1–12 is complete at the prototype evidence level specified by the
design. The dated sections above describe earlier coverage limits at each run;
the later accessibility reconciliation and this handoff close their open items.
The full regression remains the recorded 412 Python / 69 Node run, not a claim
that full Python discovery was repeated for this documentation-only slice.

Final checks:

- `python3 scripts/systura_review.py validate --state working`: exit 0;
  140 nodes, 362 edges, 94 incomplete links. These links are unassessed, not approved.
- `python3 scripts/systura_relationships.py check`: exit 0; derived index matches.
- Relative file-link check across the task, viewer model, README, architecture,
  working state, and Munera plan: 80 documents, 298 links, no missing file targets.
  This checks file existence, not Markdown fragment anchors or external URLs.
- `python3 -m unittest tests.test_systura_catalog tests.test_systura_viewer_launcher`:
  32 tests pass (6.824 s), no skips; real repositories and processes, no mocks.
- `node --test viewer/tests/*.test.mjs`: 69 tests pass, no skips.
- `git diff --check`: passes.

VIEW-D13–VIEW-D20 record all eight project choices; VIEW-D16 depends on unchanged
VIEW-D8. No reviewed pins or approval claims were added. Usage and derived status
text now match the completed implementation. The task stays open for review.

Deferred work remains exactly the design's exclusions: review judgments and writes,
write-token lifetime/delivery and public-interface publication binding, general
spatial layout, computed paths/diffs, Markdown rendering, imports, watching,
preferences, performance targets, and CLI changes. Other browsers, spoken
screen-reader checks, and browser-wide network silence remain outside scope.
Unavailable occurrence content retains renderer-only evidence; browser non-JSON
failure checks do not replace pure malformed-envelope tests. Preservation compares
worktree bytes, index bytes/entries, and HEAD, not all Git metadata. No full viewer
conformance, production readiness, or acceptance of CLI tasks 012/013 is claimed.
