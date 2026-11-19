# VIEW-D17 Keep structural and freshness findings as separate streams

Revision: 1

## Subject

Presentation of consistency findings.
## Alternatives

Two streams from `validate` and `status --all`; one combined
health status; freshness only.
## Chosen alternative

Show two streams with their own observations, category
counts (severity, status) that apply filters, visible and hidden counts, and no
combined verdict. A failed stream shows its attributed error, no counts of its
own, and an earlier result only as stale.
## Rationale

VIEW-R5 requires the distinction and forbids an approval verdict.
VIEW-R10 requires traceable summaries.
## Consequences

Under current CLI behavior, one edge with unavailable history
makes the whole freshness stream unavailable. Detail status still works for other
sources. A working-tree catalog error, for example an uncommitted malformed pin,
fails every read in every state, because the CLI loads both catalogs for every
read. It blocks all exploration, committed state included. The viewer shows the
explicit failures (VIEW-R12, VIEW-R18). Both are CLI limits, not viewer choices.
The catalog-error limit falls short of VIEW-R4, where unavailable evidence blocks
confirmation, not all exploration.

## Evidence and review limits

Implemented in task 015. See the [acceptance evidence](../../../../munera/closed/015-systura-viewer-read-only-inspection/evidence-acceptance.md).
Expected benefits are not measured outcomes. Reviewable links remain unassessed
and unpinned; implementation and tests do not establish approval or satisfaction.

## Relationships

- Addresses: [VIEW-R5 — Distinguish Consistency Findings from Review Judgments](../requirements/VIEW-R5-distinguish-consistency-findings-from-review-judgments.md)
- Addresses: [VIEW-R10 — Prioritize Findings Without Hiding Their Meaning](../requirements/VIEW-R10-prioritize-findings-without-hiding-their-meaning.md)
- Addresses: [VIEW-R12 — Make Loading and Failure States Explicit](../requirements/VIEW-R12-make-loading-and-failure-states-explicit.md)
- Related to: [VIEW-R4 — Identify Model State and Evidence Scope](../requirements/VIEW-R4-identify-model-state-and-evidence-scope.md)
