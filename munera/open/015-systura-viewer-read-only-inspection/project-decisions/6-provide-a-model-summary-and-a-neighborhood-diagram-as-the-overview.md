# Project decision 6: Provide a model summary and a neighborhood diagram as the overview

Part of the [project decisions](../project-decisions.md) for Systura handoff.

- **Subject:** Graph overview representation.
- **Alternatives:** Model summary plus a deterministic neighborhood diagram;
  whole-model spatial layout; no overview.
- **Chosen alternative:** A model summary of entity, type, and lifecycle counts that
  apply filters, plus a non-interactive SVG of the selected proposition's direct
  relationships in a fixed three-column layout. Navigation stays in the lists.
- **Rationale:** Supplies overview intent without a layout engine (VIEW-D4) and
  keeps a non-spatial route (VIEW-R11).
- **Consequences:** VIEW-R2 overview coverage stays partial. A whole-model layout
  needs a separate decision.
- **Candidate links:** Addresses VIEW-R2/R9/R11.
