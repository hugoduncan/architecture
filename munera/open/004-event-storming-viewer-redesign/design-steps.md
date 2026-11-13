# Design follow-ups

- [ ] Clarify G5's blocking milestone: must agreement on supported environments,
  representative workloads, usability study coverage, and acceptance targets
  precede inspection implementation, formal acceptance evaluation, or another
  explicit milestone? State what inspection/prototype work and provisional checks
  may proceed while agreement is pending, and how provisional results are treated
  after agreement. G1–G4 have explicit implementation gates; G5 currently leaves
  the next step's permission to proceed unclear. Preserve the frozen scope and
  the requirement for agreed targets and evidence before claiming completion.

- [ ] Align the referenced approval/state proposal's board-model responsibility
  with the frozen task boundary: `design.md` excludes “automatic semantic
  validation,” while `ramora/event-storming-viewer/design/approval-and-state.md`
  assigns “semantic validation” to the board model. Replace that responsibility
  with structural/schema and explicit-reference validation consistent with R4
  and the vocabulary's “Accepted board” definition. Preserve those import checks;
  do not introduce business-truth validation or change the task's scope.
