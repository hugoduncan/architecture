# Project decision 3: Compare basis and current target as labeled literal panes

Part of the [project decisions](../project-decisions.md) for Systura handoff.

- **Subject:** Comparison layout for link evidence.
- **Alternatives:** Side-by-side literal panes, stacked when narrow; computed line
  diff; single pane with a toggle.
- **Chosen alternative:** Two labeled literal panes with role hooks: side by side
  when wide, stacked when narrow. No computed diff.
- **Rationale:** Keeps historical and current content distinct (VIEW-R6), keeps the
  literal rendering boundary (VIEW-D9), and leaves exact diffs to Git (VIEW-R1).
- **Consequences:** Long definitions need manual comparison. A computed diff needs a
  new decision.
- **Candidate links:** Addresses VIEW-R6/R11; Related to VIEW-D9.
