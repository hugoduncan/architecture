# Revision baseline and tooling context

At adoption baseline `33f57a7`, all 63 indexed definitions carried `Revision: 1`,
including archives and task-010/KAOS models. That baseline records meanings at
adoption, not reconstructed earlier history. Following explicit review and target
rechecks, 90 reviewable links received `@1`; 22 unresolved/adverse links remained
unassessed without pins. These are historical adoption counts, not current totals.
[Baseline adoption and scoped review](../baseline-adoption/INDEX.md) retain the reasons.
Basis-only edits retain source revision 1; pin publication is recorded separately from
the baseline. Matching pins are not approval, satisfaction, or archived reactivation.

Task-012 Python tools implement numbered revisions, pinned links and freshness; old
SHA/assessment-event commands are removed. Human acceptance remains pending.
Existing evidence is unchanged. Current use is internal: no compatibility adapter or
general migration path is needed. Do not treat old tool output as numbered-revision
conformance evidence or feed pinned syntax to the old parser.

Concurrent material identity conflicts still need explicit review; automatic semantic
classification is not promised. The CLI serializes operations and rechecks publication
inputs; D33 leaves concurrency policy outside the protocol. Non-material exact states can share a revision; exact audit retrieval needs
occurrence/provenance rather than an arbitrary representative. Required history must
remain retained in Git. D5/D10's original D4 dependencies and D14's D12 dependency
remain explicit pending parser/maintenance reconciliation, not automatic redirection.

Read the [revision design guide](../systura/working-with-versions.md) for the selected
behavior and the separately labelled [existing commands](../systura/revision-tooling.md)
for the task-012 commands. No new runtime verification or maintenance saving is claimed.
