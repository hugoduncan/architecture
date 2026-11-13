# Implementation approach

Follow [design.md](design.md) and its G1–G5 gates. Apply the system-design decision
model: record subject, alternatives, rationale, affected qualities, assumptions,
scope, and commitment before implementing a consequential choice. Preserve
traceability from UX1–UX5 and R1–R13 through responsibilities to checks. This plan
is written before execution; update it only when the approach changes.

## 1. Establish evidence and settle the inspection approach

Read linked architecture, requirements, and interaction documents. Reproduce the
current local-file workflow; run existing Node/model and optional Playwright/Chrome
tests, recording environment and failures. Gather concrete user friction examples.
Prepare immutable fixtures: example, empty, long text/missing evidence, branching
and repeated occurrences, invalid IDs/references, dense board, and imported markup.
Record before-change task paths and images as evidence, not proof of usability.

Prototype the synchronized results/list/board/inspector layout with representative
fixtures. Review find→inspect→follow→back and narrow-screen behavior. Keep approval
policy out of this first iteration. Do not replace a usable spatial story with a
table-only interface. Confirm G5 targets before claiming benchmark/study acceptance.
While G5 is pending, label all usability/performance results provisional and record
configurations, fixtures, methods, and limitations. After G5 agreement, reassess
prior provisional results against the agreed criteria: reuse only demonstrably
applicable evidence, rerun affected checks, and collect missing evidence before
claiming acceptance.

## 2. Separate responsibilities before growing interactions

Keep static deployment and classic-script compatibility unless an explicitly
reviewed alternative preserves direct disk startup. No framework is required.
Use boundaries below as responsibilities, not mandatory file/service counts.

| Boundary / state owner | Interface and dependency rule | Intended quality / enforcement |
| --- | --- | --- |
| Board model | Validate/read immutable snapshot; expose ID indexes and selectors; no DOM or review writes | Semantic fidelity; immutable-input and complete-export tests |
| View controller | Own selection, filters, zoom/scroll and history; consume board selectors | Consistency across views; pure transition tests |
| Presentation projections | Render controller state; emit commands; no independent authoritative snapshot | Readability/accessibility; cross-view and focus tests |
| Review model | Own decision history, confirmation binding, applicability, unsaved changes; read board only | Correct authority scope; binding/history tests after G1–G4 |
| File adapter | Own read generation and staged input/output; commit accepted state through explicit controller operation | Failure containment; overlapping-read and rollback/fallback tests |

Stage parse/validation/index construction before acceptance. Define UI commit and
render-failure fallback explicitly: invalid imports cannot disturb accepted state;
a renderer fault must not falsely report success or unchanged state. Keep selections
and confirmation contexts associated with their snapshot. Imported strings remain
text; unknown board fields survive round trips without becoming approval records.

## 3. Implement inspection in testable increments

Build deliberate start/open/example states and persistent context labels. Add
stable ordered result lists, type/evidence filters, selected-outside-filter states,
and zero-result recovery. Share selection across list/board/inspector. Keep full
labels, provenance, incoming/outgoing relationships, conditions, and hidden endpoints
available without hover.

Add back/forward, independent clear-filters/reset-viewport, fit/recenter controls,
and sticky coordinates. Preserve browser zoom and readable inspector text. Add
full-width Board/List/Details navigation, explicit focus behavior, skip links,
reduced motion, and keyboard equivalents. Route selected links away from note
interiors where feasible; do not spend the iteration on perfect graph layout.

## 4. Implement approval only after G1–G4

Record approved policies and chosen versioned review contract in the existing
Ramora documents. Specify exact snapshot identity, included values, serialization
equivalence, numeric limits, command IDs, and record references before tests.
Add fixtures for custom-field changes, same-file-name/different-content, mismatched
bindings, malformed/conflicting histories, duplicate commands, and withdrawals.

Implement explicit review summary/confirmation, unchanged-snapshot guard, separate
history/applicability, and declared attribution. Authentication is excluded; do not
substitute role checks for the confirmed trusted-process policy. Test filtered views
and pending imports during approval. Then implement agreed package export/reload,
unsaved-state guards, cancellation/discard, and honest download/readback reporting.
Keep version-1 board-only import/export valid; reject unsupported package versions
without losing existing review work.

## 5. Verify qualities and update embodiment documentation

Run unit/transition tests and real `file://` browser checks for AC1–AC6. Exercise
U1–U3 inspection and U4/U5 approval with human reviewers, keyboard-only navigation,
and agreed assistive technologies. Measure U6 with fixed versions/hardware/fixtures;
report errors and failures alongside timings. Compare against the original workflow
without fabricated participants or claimed accessibility certification.

Update usage, data contracts, tests, implemented architecture overview, and
requirement/evidence links. Keep unresolved design proposals labeled. Append
self-identifying discoveries and gate decisions to implementation.md; tick steps
with evidence references. Report unavailable environments and unfinished evidence
instead of implying full coverage.

## Risks and trade-offs

Dual views increase consistency work; use shared selectors. More navigation state
raises restoration/focus risks; model transitions first. Review identity is a data
contract, not just a hash; canonicalization mistakes can misapply authority.
Browser download APIs cannot prove retention; no UI state should pretend otherwise.
Dense boards can be correct yet unreadable; preserve list/detail fallback and measure
before optimizing. Human policy and browser capabilities remain environmental
responsibilities, not hidden software guarantees.
