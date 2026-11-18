# Project decision 5: Keep structural and freshness findings as separate streams

Part of the [project decisions](../project-decisions.md) for Systura handoff.

- **Subject:** Presentation of consistency findings.
- **Alternatives:** Two streams from `validate` and `status --all`; one combined
  health status; freshness only.
- **Chosen alternative:** Show two streams with their own observations, category
  counts (severity, status) that apply filters, visible and hidden counts, and no
  combined verdict. A failed stream shows its attributed error, no counts of its
  own, and an earlier result only as stale.
- **Rationale:** VIEW-R5 requires the distinction and forbids an approval verdict.
  VIEW-R10 requires traceable summaries.
- **Consequences:** Under current CLI behavior, one edge with unavailable history
  makes the whole freshness stream unavailable. Detail status still works for other
  sources. A working-tree catalog error, for example an uncommitted malformed pin,
  fails every read in every state, because the CLI loads both catalogs for every
  read. It blocks all exploration, committed state included. The viewer shows the
  explicit failures (VIEW-R12, VIEW-R18). Both are CLI limits, not viewer choices.
  The catalog-error limit falls short of VIEW-R4, where unavailable evidence blocks
  confirmation, not all exploration.
- **Candidate links:** Addresses VIEW-R5/R10/R12; Related to VIEW-R4.
