# Implementation plan

## Basis and scope

[design.md](design.md) and its linked design files are authoritative. Extend the
closed task-014 implementation, not a replacement viewer. Keep its behavior except
for explicit task-015 changes. Implement no CLI changes, writes, confirmation,
automatic retries, computed diffs, or general context framework.

The design is ready: all design follow-ups are resolved. The queue, same-ID
selection, and repeated Inspect behavior are settled by task decisions 8–10.
[steps.md](steps.md) is the execution checklist. Record dated evidence and
unexpected CLI limits in implementation.md; do not use mementum/state.md as a log.
Commit each completed implementation slice with its tests and task evidence.

## Approach

### Public read boundary

Extend scripts/systura_viewer.py, systura_viewer_process.py,
systura_viewer_contract.py, and systura_viewer_http.py. Keep the bounded serialized
runner and HTTP admission policy. Add only the operations in the
[read table](design/read-boundary.md#allowed-cli-reads). Validate operation-specific
parameters before process execution; construct argument arrays, never shell text.
Use fixed GET routes for graph, node, validate, status, history, and resolve.
Status selects either one ID or all entries, never both; resolve takes an ID and
revision, never a path or commit selector. Preserve existing graph/node requests
with working-state defaults. New browser model requests send their selected state
explicitly; retained requests have no state parameter.

Resolve repeatable conflict-file paths against startup cwd and forward them as
ordered global CLI options. Do not inspect those files in the service. Validate
successful identity, revision, state, scope, and required fields before decimal
string conversion. Preserve error envelopes and their reported state, including
working-state catalog errors returned for requested HEAD or retained reads. Service
failures carry no fabricated CLI provenance.

### Browser observations and scheduling

Extend viewer/reads.mjs and app.mjs with one browser read queue and the eleven
regions in the [region table](design/read-boundary.md#refresh-regions). Keep each
region's request identity, generation, last good result, failure, and load state
separate. Queue change-table reads in order; drop superseded unsent reads and
ignore obsolete responses. Continue after errors. Never cancel sent requests or
add service scheduling or cancellation endpoints.

Keep result provenance with that result. Apply retention by proposition, historical
revision, or edge key. Separate requested state from reported state. Implement
waiting, loading, failed, stale, ready, and no-read displays exactly as specified;
`data-state` carries only the four load frames, not read state. Refresh marks
history stale, including queued history reads; state changes leave history and
evidence untouched. Same-ID selection keeps history and adds no Back entry.

### Presentation and features

Extend presentation.mjs, render.mjs, index.html, and viewer.css with direct semantic
inputs. Keep pure representation selection, priority mapping, and comparison logic
separate from DOM rendering and scheduling. Add small feature modules only where
needed; register any new packaged modules in the fixed asset allowlist.

Graph supplies list facets and summary counts. Node supplies detail, relationships,
and the deterministic neighborhood diagram. Validate and status supply separate
findings streams; detail status has its own observation. History and resolve supply
retained content on demand. Never borrow graph fields for node endpoints or turn
missing graph membership into a structural judgment.

Evidence uses working status, two HEAD nodes, and conditional retained resolve.
Compare only the design's four agreement rows. Resolve is contract-checked, not an
agreement row. Preserve explicit occurrence choice by commit list when the
occurrence set is unchanged. Keep basis and current text in labeled literal panes.
Close removes evidence generations and restores focus by edge key and location.

## Slice order

Each slice includes focused tests before the next slice starts. Acceptance numbers
refer to [acceptance](design/acceptance.md).

| Slice | Deliverable | Acceptance |
|---|---|---|
| 1 | Real repository fixtures, CLI contract coverage, argument-aware entry barriers | Foundation for 1–12 |
| 2 | Validated service reads, startup conflict options, fixed HTTP routes | 8–9 |
| 3 | Browser queue, regional observations, state selection, semantic rendering foundation | 1, 7–8 |
| 4 | Facets, model summary, relationship labels, neighborhood diagram | 2–3 |
| 5 | Separate findings streams and detail freshness | 4–5 |
| 6 | On-demand retained history and literal historical text | 5, 7–8 |
| 7 | Link evidence, agreement, occurrence selection, Close focus | 6–7, 10 |
| 8 | Integrated ordering, failure, safety, accessibility, preservation, offline checks | 1–11 |
| 9 | Full regression evidence, Systura reconciliation, documentation handoff | 12 |

## Verification strategy

Use temporary Git repositories, real CLI processes, HTTP, and Chromium without
mocks. Extend the task-014 harness, including tests/systura_viewer_barriers.py, to
identify CLI arguments before running the real CLI. Use barriers, not timing
sleeps, to place commits and overlapping actions. Prove new observations by request
progress and provenance; release obsolete responses and verify their consumption.
Use targeted mutations to prove ordering and refresh tests detect missing behavior.

Run focused Python modules and Node presentation tests per slice. Run complete Python
regression in the foreground so launcher subprocesses do not inherit ignored SIGINT
from a background shell job. The complete 412-test Python and 69-test Node run now
passes; evidence-acceptance.md records versions and remaining acceptance gaps. The combined
slice-7 results and remaining acceptance-6–7 obligations are mapped in
[evidence-acceptance.md](evidence-acceptance.md). The map also records cross-representation checks in both selected states and the
focused slice-3 regression run and completed slice-5 findings integration.
The findings run verifies Inspect from stale stream entries without reusing their
status as current evidence. The slice-8 ordering reconciliation maps the combined
app, history, evidence-barrier, and same-ID history run to acceptance 8; it does not
complete failure-code or mutation-detection verification. The updated browser failure
suite checks retained results and explicit recovery in the five model regions for
busy/recovery CLI errors, timeout, missing CLI, disconnection, and a removed startup
conflict file. Initial graph/findings failures now cover the same six dependency failures, with no invented retained results and recovery only on explicit Refresh. Initial detail-node/status failures also cover these six cases, with unchanged graph/findings observations and explicit Refresh recovery. Initial and retained history-list failures now cover the same six dependency failures, with unchanged model observations and explicit Load recovery. Initial and retained historical-text failures cover the same six failures, with unchanged model/history observations and explicit revision-selection recovery. Initial and retained evidence status/source/target failures cover the same six dependency failures, with unchanged model observations, skipped-basis provenance, incomplete agreement, and explicit Inspect recovery. Conditional basis disconnection now has initial and retained-result browser coverage, with successful agreement inputs, unchanged model observations, and explicit Inspect recovery. Conditional basis writer-busy also has initial and retained-result coverage: the test acquires the real operation lock only when resolve reaches HTTP admission. The CLI reports null state and scope for this pre-read failure; the viewer must not invent retained-state provenance. Conditional basis recovery-required now has the same initial and retained-result coverage, with an unfinished journal created at resolve admission and checked unchanged before fixture cleanup. Conditional basis unavailable-CLI and timeout failures now also have initial and retained-result coverage: the dependency changes only at resolve admission, successful agreement inputs stay ready, and service failures add no CLI provenance. Conditional basis invalid-conflict now has initial and retained-result coverage: the startup conflict file is removed only at resolve admission, successful evidence inputs remain ready, and the CLI failure reports null state. Pure contract tests now reject incompatible error envelopes for every read shape using real invalid-conflict results, including mixed success/error fields and exit-status mismatch. Browser incompatible-output coverage now runs the real CLI with --help through a test-owned entry point: successful non-JSON output reaches the production decoder and HTTP boundary. Initial and retained model, history, historical-text, evidence, and conditional-basis regions show failure and recover only on explicit action. This covers non-JSON rejection, not every malformed envelope shape in the browser. Conditional basis catalog mismatch now has initial and retained-result coverage: a malformed index is introduced at resolve admission, the failure reports working state for a retained request, and explicit Inspect recovers. The combined failure, catalog-sequence, and history-app run passed 20 tests. Initial and retained catalog failures now cover the remaining model, detail, history, historical-text, and evidence regions. The focused nine-case browser run verifies working-state catalog failure provenance and explicit recovery; conditional basis and integrated retained catalog checks also pass. Regional failure reconciliation is complete. The hostile-content browser scenario now includes retained history and resolve, exact large historical identity, inert literal markup, and page-request monitoring across failure and reload. Its old task-014 failure assertions now check separate regional stale provenance. The same hostile-content scenario now covers source, current target, and retained basis evidence panes, exact large pins and revisions, and agreement. Page-request monitoring includes both evidence endpoint reads and the basis read. New-read injection checks now cover invalid IDs, revisions, states, and extra parameters with a closed real runner as the process-admission sentinel. Write-route attempts are rejected; live HTTP and browser-policy regression passes. The loaded hostile-content scenario now checks for judgment/write controls and confirmation inputs, and monitors all API requests for GET-only fixed read routes without write payloads. This is bounded browser evidence, not proof over every possible UI state. Complete provenance reconciliation now checks exact repository, HEAD, scope, pending, load time, diagnostics, and visible state for eight real read shapes. History tests check full occurrence commit lists. This completes the safety reconciliation and slice-7 boundary checks; existing keyboard exploration now passes with regional loading/failure text and retained detail in the actual accessibility tree. Real keyboard activation now covers history Load, revision selection, full commit disclosure, evidence Inspect, target selection, and Close focus to original and replacement detail controls. Actual accessibility-tree names now cover state/facet selectors, clear filters, history Load/revision, Inspect, and evidence endpoint/Close buttons; selectors and endpoint controls have visible keyboard focus. Keyboard findings Inspect, category activation/reset, and Close focus to the current opener or filtered findings fallback now pass with real reads. Keyboard Clear all filters also clears active search and restores the full list without changing model observations. Native-select keyboard activation now passes with DevTools key and character events matching visible option labels (Committed (HEAD), not the internal value head). The test changes both model states, activates all three facets without new observations, and clears the facets through the keyboard. Earlier popup experiments remain unsuccessful investigations, not acceptance evidence. The 320 CSS pixel real-browser check now includes selects, expanded history commit lists, historical text, and loaded evidence with long values. It exposed overflowing commit-list text; wrapping now covers list items, disclosure labels, and evidence headings. Selects use the existing control width constraint. All read shapes now have real HTTP/CLI preservation checks in ordinary and linked worktrees with staged, unstaged, and untracked bytes; the oracle compares worktree bytes, index bytes/entries, and HEAD, not all Git metadata. Bounded macOS-isolated offline exploration now covers working/HEAD model reads, history, historical text, and pinned evidence through real CLI reads. Page requests stay local and repository bytes, index, and HEAD remain unchanged; browser-wide silence is not claimed. Targeted mutations now detect ignored Refresh, an omitted freshness read, and obsolete successful detail responses. All production files were restored byte-for-byte before the passing regression run. The omitted-read browser check detects a barrier timeout; pure change-table assertions also identify the missing freshness entry directly. Keyboard Select source now returns from target detail with a new detail observation and keeps evidence open; Close and Back remain keyboard-operable. Real keyboard occurrence-choice coverage now checks both same-revision choices, accessible names, visible focus, exclusive pressed state, distinct literal content, full commit disclosure, unchanged basis provenance, and Close focus. Model-summary buttons now have real keyboard activation, accessible-name, visible-focus, and unchanged-observation checks for all three facets. Multiple retained occurrence choices now also run at 320 CSS pixels with real keyboard input; unselected choices and each selected occurrence with expanded commits fit without page overflow or clipped evidence controls. The narrow-layout test now waits for completed detail freshness and findings, expands all model provenance disclosures, and checks the long finding identity and Inspect control. Freshness finding source and target buttons now have real keyboard activation, accessible-name, visible-focus, and new-detail observation checks without rereading findings. Structural finding severity/reset and endpoint controls now have focused real keyboard coverage with accessible names, visible focus, new detail observations, and unchanged stream provenance. Structural keyboard coverage also runs at 320 CSS pixels and checks completed findings, endpoint detail, and keyboard-expanded provenance for page overflow and clipped controls. Final accessibility reconciliation is complete; the acceptance-10 clause-to-evidence map is in evidence-acceptance.md. Task-014 empty-model and external-change tests now use regional observations and explicit-state barriers. Empty-model Refresh requires a changed observation; external-change checks wait for the new detail provenance and final findings completion. Native-select coverage is now recorded in the keyboard test. Task-014 ordering tests now use explicit state URLs
and release held responses before waiting for queued replacement reads.
A passing feature run does not complete the separate safety and cross-representation checks. Finish with
`python3 -m unittest discover -s tests -p 'test_systura*.py'` and
`node --test viewer/tests/*.test.mjs`. Record actual versions, commands, results,
and acceptance coverage, including manual or OS-isolated evidence.

## Risks and limits

- One unavailable/conflicting edge fails a whole status read; malformed working
  catalogs fail all read states. These are explicit CLI limits, not plan blockers.
- Duplicate edge keys fail catalog validation before status can return ambiguous
  entries. Verify that real failure in the app and retain pure ambiguous-entry
  tests; do not claim successful ambiguous-status browser evidence.
- Successful retained CLI occurrences always supply exact content. Unavailable-content
  occurrence choices have direct Chromium renderer evidence, not substituted CLI
  responses or app/CLI acceptance evidence. Keep this limit in the final report.
- Sequential history reads delay later actions. Keep the existing process deadline;
  claim no latency target and add no parallel bypass.
- Generation, stale-content, and no-read transitions can misattribute evidence.
  Test every change-table transition and keep last good data separate from failures.
- Large numeric values and commit lists can be damaged in transport. Preserve
  decimal strings and full lists; disclose rather than truncate provenance.
- Chromium or OS isolation may be unavailable. Report missing evidence explicitly;
  do not replace required integration evidence with mocks or widen offline scope.
- Handoff must not imply approval. Reconcile all eight project choices, allocate
  IDs only after discovery, and leave candidate reviewable links unassessed.

No unresolved design ambiguity blocks execution. Full viewer conformance, write
binding, whole-model spatial layout, and browser-wide network silence remain outside
this task. The viewer README, architecture, viewer-model status, integration boundary, and
working-state snapshot describe the implemented read-only features. Basic
accessibility and the eight-choice Systura handoff are complete. Remaining product
work is deferred as listed in design.md, not an implementation blocker.

## Decision handoff result

The eight implemented project choices are now VIEW-D13–VIEW-D20, revision 1.
VIEW-D16 depends on VIEW-D8 without changing it. All reviewable links remain
unassessed and unpinned. The project-decisions mapping gives canonical paths.
Relationship build/apply, check, and CLI validation pass. Final record, index, documentation-link, and task-evidence reconciliation is complete.
Design is unchanged. See evidence-acceptance.md for final checks and evidence limits.

## Test-review follow-ups

Remove fixture-only acceptance tests; retain unique assertions at the viewer
contract boundary. Check neighborhood invariants rather than coordinates. Inject
ReadTransport and clock into ReadDriver, with explicit null infrastructure state
(VIEW-D22). Add narrow state-based driver checks without replacing real transport
or entry-barrier acceptance tests. Null-mode evidence does not cover successful
reads or in-flight ordering.
