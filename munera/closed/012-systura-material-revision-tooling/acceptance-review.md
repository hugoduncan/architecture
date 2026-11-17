# Bounded acceptance review

## Status and baseline

Implementation slices S1–S6 and the recorded R1–R33 follow-ups are complete.
S7 records the acceptance matrix, full suite, repository smoke checks, preservation
checks and successful implementation review. Human acceptance remains pending.
The latest recorded suite has 257 passing tests; this document does not claim a new run.

Use R19–R27, the frozen plan contracts and `acceptance-matrix.md` as the baseline.
Read `implementation.md` for verification evidence and its limits. Review counts
are not evidence of completeness: 33 implementation and 19 test reviews have
already occurred, including passes that produced no new work.

Review results: [completed three-pass review and handoff](acceptance-review-results.md).
All requested review passes are complete. The sole documentation blocker, B1,
is resolved; human acceptance remains pending.

## Review scope

Perform one pass for each concern:

1. Documentation: current commands, effects, supported inputs, limitations,
   acceptance claims, links and consistency of current status.
2. Test-shaper: clear behavioral assertions, independent verification,
   deterministic fixtures, useful failures and economical coverage.
3. Code-shaper: simplicity, consistent representations and responsibilities,
   locally understandable control flow and protection of existing invariants.

Review the current implementation, not just this documentation change. Do not
perform another unrestricted implementation review or search for exhaustive
Markdown coverage. Keep findings in this task; do not create implementation
steps automatically. Report evidence and files/lines for each concrete finding.
Do not modify production code or tests during these review passes.

## Finding classification

An acceptance blocker must identify an existing requirement or frozen contract,
a reproducible violation or demonstrably missing required evidence, and its
consequence for intended use. Include severity, verification and the smallest
bounded remedy. Data loss, wrong revision/pin behavior, unsafe publication and
false acceptance claims need explicit attention.

A quality concern without that evidence is non-blocking, not a new acceptance
criterion. Separate optional cleanup, additional coverage, uncommon-input
hardening and proposed scope changes. An uncommon input is not automatically
exempt from an existing requirement. Do not silently waive a confirmed violation.
A style preference or a larger test count alone does not reopen implementation.

## Markdown decision boundary

Keep the existing supported-input and rejection contract. R23 requires example
preservation and explicit refusal of unsupported affected syntax; the design
excludes a general Markdown parser. Recent reviews expose tension at this boundary.
Do not resolve it by adding syntax support or weakening rejection silently.
If a concrete blocker requires a different boundary, present that decision to the
user for explicit requirement/protocol reconciliation before implementation.

## Stopping rule and handoff

After these three passes, consolidate delivered capabilities, known limitations,
blockers, non-blocking findings and evidence in one acceptance summary. Then stop
for human decision. Do not automatically implement findings or restart reviews.
If fixes are authorized, verify those specific fixes and affected regressions;
a further general review requires separate authorization.

No blocker found means these bounded reviews found none, not proof of perfect
correctness. Leave the task open and retain acceptance-pending claims until the
user accepts it. Do not clear unresolved relationship bases as task closure work.
