# KAOS view of the KAOS skill

**Draft.** This is an independent, goal-oriented architectural description view
of the KAOS-assisted modeling process. It addresses stakeholder concerns about
purpose, responsibility, observable behavior, failure, and justified conclusions.
It is not a complete architecture description or a claim of ISO conformance.

## View conventions and boundary

The requester needs useful, honest analysis; domain reviewers need defensible
allocations; maintainers and future readers need clear evidence and source limits.
The software boundary contains the executing assistant. The human requester and
domain reviewers are outside that software boundary but inside the wider process.
The skill text is passive input, not an agent. This analytical boundary remains a
proposal; the user has confirmed output independence, not all allocations.

Use controlled prose and local IDs: G for goals, RF for refinement groups, A for
agents, OP for operations, EH for external interactions, O for obstacles, CF for
conflicts, and F for findings. AND children are jointly required; alternative groups
would each need independent sufficiency arguments. Source, evidence, agreement,
and approval are distinct. The description supplies its own meanings; no external
model is needed to interpret an ID or fill a missing goal statement.

## Read the description

- [Scope and domain](scope-and-domain.md): sources, assumptions, agents, objects,
  and time semantics.
- [Goals G1–G6](goals-analysis.md): purpose, scope, provenance, capability,
  refinement, and risk obligations.
- [Goals G7–G12](goals-delivery.md): operations, review, delivery, scope limits,
  and environmental expectations.
- [Refinements](refinements.md): conjunctive group, argument status, allocation,
  constraints, and alternatives.
- [Operations](operations.md): triggering conditions, inputs, outputs, and effects.
- [Obstacles and conflicts](obstacles-and-conflicts.md): witnesses, responses,
  residual exposure, and open choices.
- [Evaluation](evaluation.md): local checks, quality methods, evidence, and limits.
- [Findings](findings.md): conclusions and candidate improvements for later review.

## Authority and intended use

This view is for evaluating the skill and informing a subsequent reconciliation
pass. It neither replaces nor extends the authoritative development model. Its
findings are not adopted obligations merely because they are written or committed.
It can disagree with that model without changing it. Cross-model mappings belong
in a separate reconciliation record, not in the definitions of this view.

The description was re-expressed from the earlier coupled analysis, not produced
by an independent reviewer. It is now independently readable, not independent
evidence of correctness. Current instructions are described as intended behavior,
not proof of runtime compliance. The subsequent reconciliation has not occurred.

Delivery: this view is available for review. Requirements verification: limited
argument and structural checks only. Intent validation: output separation is
confirmed; the operational boundary remains unconfirmed. External agreement:
reviewer identities and expectation agreements remain open.

**Next decision:** confirm the assistant-mediated boundary before accepting its
allocations. Meanwhile this draft can support review and a separately requested
comparison with the authoritative model.
