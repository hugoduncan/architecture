# VIEW-D14 Require explicit choice among same-revision occurrences

Revision: 1

## Subject

Retained basis when `ID@N` has several exact states.
## Alternatives

Explicit user choice with commit provenance; newest occurrence
by default; show all occurrences without a choice.
## Chosen alternative

List occurrences with commit count and commits. Show no
basis text until the developer selects one. Never select a default.
## Rationale

VIEW-R6 forbids an arbitrary historical file. Commit sets have no
defined order.
## Consequences

One more step when a revision is ambiguous. The later write task
can reuse the selected occurrence as review context.

## Evidence and review limits

Implemented in task 015. See the [acceptance evidence](../../../../munera/closed/015-systura-viewer-read-only-inspection/evidence-acceptance.md).
Expected benefits are not measured outcomes. Reviewable links remain unassessed
and unpinned; implementation and tests do not establish approval or satisfaction.

## Relationships

- Addresses: [VIEW-R6 — Inspect the Evidence for a Local Link Review](../requirements/VIEW-R6-inspect-the-evidence-for-a-local-link-review.md)
