# Implementation approach

Follow [design.md](design.md). This plan precedes execution under the new scope;
existing inspection implementation is input, not proof of completion.

## Assess before changing

Read the current code, contracts, read-only design, and task 004 evidence. Map each
AC to existing behavior/tests and record concrete gaps. Inspect for residual approval
UI or semantics; do not invent an approval subsystem just to remove it. Keep the
board model, ephemeral view controller, shared projections, and staged file adapter
as the only state responsibilities. No review model is required.

## Complete independent inspection work

Exercise deliberate startup, results, shared selection, full detail and relationships,
history, viewport controls, reset independence, keyboard access, and narrow-screen
navigation with empty, long-text, branching, repeated, dense, malformed, and unsafe
fixtures. Fix demonstrated gaps incrementally with focused tests. Preserve immutable
values, structural/reference checks, latest-read ordering, renderer recovery, and
full custom-field export. Clarify source-review labels and reload/download notices.
No cross-reload persistence is planned.

## Verify the read-only boundary

Check navigation never changes board content; approval-like imported fields remain
uninterpreted. Confirm no approval actions, computed status, records, or review
package paths exist. Run model and actual `file://` browser regressions. Record
versions, fixtures, script/network errors, and unsupported environments. No new
runtime dependencies are needed; optional browser tooling stays outside the app.

## Gather acceptance evidence

Agree G5 targets/support coverage and gather concrete failed tasks. Reuse historical
results only when they test the current scope and agreed conditions. Run missing
U1–U6 checks, including representative-user/accessibility trials and dense-workload
measurements; report failures, assistance, and limitations. Do not claim stakeholder
comprehension from DOM assertions.

## Handoff

Update usage, architecture, format/evidence references, and working state to match
verified behavior. Append dated discoveries to implementation.md and annotate
steps with evidence. Request human review; keep missing acceptance evidence visible.

## Risks

Synchronized views can disagree unless selectors/state are shared. Focus and history
restoration need browser evidence. Dense graphs can be structurally correct but
unusable. Source claims may be mistaken for endorsement despite labels. Downloads
cannot establish durable storage. The removal of approval reduces lifecycle
complexity but does not resolve these usability and environment risks.
