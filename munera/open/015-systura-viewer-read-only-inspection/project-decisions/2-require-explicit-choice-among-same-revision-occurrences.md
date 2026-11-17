# Project decision 2: Require explicit choice among same-revision occurrences

Part of the [project decisions](../project-decisions.md) for Systura handoff.

- **Subject:** Retained basis when `ID@N` has several exact states.
- **Alternatives:** Explicit user choice with commit provenance; newest occurrence
  by default; show all occurrences without a choice.
- **Chosen alternative:** List occurrences with commit count and commits. Show no
  basis text until the developer selects one. Never select a default.
- **Rationale:** VIEW-R6 forbids an arbitrary historical file. Commit sets have no
  defined order.
- **Consequences:** One more step when a revision is ambiguous. The later write task
  can reuse the selected occurrence as review context.
- **Candidate links:** Addresses VIEW-R6.
