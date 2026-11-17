# Project decision 7: Use one global state selector for model reads

Part of the [project decisions](../project-decisions.md) for Systura handoff.

- **Subject:** Committed or working state selection.
- **Alternatives:** One global selector; per-region selectors; working state only.
- **Chosen alternative:** One selector (working default, HEAD) for graph, validate,
  status, and node reads. History and evidence reads have fixed states and say so.
- **Rationale:** VIEW-R4 requires the choice. One selector keeps observations
  consistent in state and simple to explain.
- **Consequences:** Working and committed views cannot be shown side by side.
  A working-tree catalog error also fails `head` reads
  ([decision 5](5-keep-structural-and-freshness-findings-as-separate-streams.md)).
- **Candidate links:** Addresses VIEW-R4.
