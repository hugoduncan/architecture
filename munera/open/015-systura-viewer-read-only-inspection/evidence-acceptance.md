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
that boundary. Slice 3 still needs reconciliation of overview semantic inputs and
cross-representation identity checks in both selected states. Basic accessibility,
full failure coverage, offline operation, and full regressions remain separate
checklist obligations.

Successful CLI occurrences always contain exact text. False exact availability has
direct renderer evidence only. Duplicate edge keys fail catalog validation; a
successful ambiguous status entry has pure-test evidence only. These limits remain
as recorded in plan.md.
