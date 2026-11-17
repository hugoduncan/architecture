# Design follow-ups

- [ ] Compare the source head node's pin in the link-evidence agreement check.
  VIEW-R4 and VIEW-D2 require evidence to agree on the existing pin. The current
  "Pin: status entry vs requested basis revision" row is circular, because the
  basis read is requested with the status pin. The working-state status entry and
  the committed source definition can have different pins when the source is
  pending. Add a row that compares the status entry pin with the pin of the same
  edge key in the `node --state head` source read. Keep the resolve-result check
  as contract validation. Do not add reads or change scope.
- [ ] Correct the traceability of project decision 8 (known-conflict files).
  VIEW-R6 requires known identity conflicts to block confirmation, not evidence.
  In this read-only viewer, the conflict is shown as an evidence error. State this
  in the rationale. Add the consequence that a matching conflict makes a whole
  `status` stream unavailable, as for `revision-unavailable` in decision 5, and
  relate it to VIEW-R4 ("blocks confirmation, not all exploration"). The design
  keeps the startup option; this only corrects the Systura handoff record.
- [ ] Name the derived descriptions that the handoff must update.
  Acceptance item 12 names the README and Systura decisions only. These texts state
  the task-014 read subset and become stale: `ramora/systura-viewer.md`, the status
  text in `systura/systura-viewer/INDEX.md`, the "Implemented read boundary" and
  "Remaining decisions" sections of `systura/systura-viewer/INDEX/integration-boundary.md`
  (comparison layout and occurrence selection become decided), and `mementum/state.md`.
  Add them to the handoff so the derived descriptions match the authoritative model.
