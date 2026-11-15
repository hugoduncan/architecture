# Systura viewer product model

## Purpose and status

Proposed requirements for `systura-viewer`: explore a Systura model, its links, and
its consistency findings; explicitly reconcile an outdated reviewable link when
no source change is needed. The user requested this model and use of the
[semantic-UI skill](../../.psi/skills/semantic-ui/SKILL.md) to propose requirements.
No viewer implementation, approved design, satisfaction, or measured benefit is claimed.

This is separate from the [CLI product model](../systura-cli/INDEX.md), task-012
implementation model, and EventStorming viewer. In particular, the EventStorming
viewer’s read-only product scope does not apply to this new product.

## Product maturity

[VIEW-R14 — Maintain Prototype Maturity](requirements/VIEW-R14-maintain-prototype-maturity.md)
sets the viewer's maturity to **prototype** for controlled use and evaluation, not
production readiness or a stable public interface guarantee. Passing tests or task
acceptance does not advance this maturity. Existing safety and authorization obligations
remain in force. This constraint does not claim that a viewer implementation exists.

## Requirement map

- [VIEW-R1 — Explore and Review Systura Models](requirements/VIEW-R1-explore-and-review-systura-models.md)
- [VIEW-R2 — Explore Propositions Without Losing Context](requirements/VIEW-R2-explore-propositions-without-losing-context.md)
- [VIEW-R3 — Inspect Directed Typed Relationships](requirements/VIEW-R3-inspect-directed-typed-relationships.md)
- [VIEW-R4 — Identify Model State and Evidence Scope](requirements/VIEW-R4-identify-model-state-and-evidence-scope.md)
- [VIEW-R5 — Distinguish Consistency Findings from Review Judgments](requirements/VIEW-R5-distinguish-consistency-findings-from-review-judgments.md)
- [VIEW-R6 — Inspect the Evidence for a Local Link Review](requirements/VIEW-R6-inspect-the-evidence-for-a-local-link-review.md)
- [VIEW-R7 — Confirm No Source Change for One Outdated Link](requirements/VIEW-R7-confirm-no-source-change-for-one-outdated-link.md)
- [VIEW-R8 — Publish Review Updates with Explicit Authorization](requirements/VIEW-R8-publish-review-updates-with-explicit-authorization.md)
- [VIEW-R9 — Adapt Representation to Semantic Context](requirements/VIEW-R9-adapt-representation-to-semantic-context.md)
- [VIEW-R10 — Prioritize Findings Without Hiding Their Meaning](requirements/VIEW-R10-prioritize-findings-without-hiding-their-meaning.md)
- [VIEW-R11 — Support Accessible Exploration and Review](requirements/VIEW-R11-support-accessible-exploration-and-review.md)
- [VIEW-R12 — Make Loading and Failure States Explicit](requirements/VIEW-R12-make-loading-and-failure-states-explicit.md)
- [VIEW-R13 — Separate Inspection Access from Repository Write Authority](requirements/VIEW-R13-separate-inspection-access-from-repository-write-authority.md)

VIEW-R2–R7 and VIEW-R9–R13 contribute to VIEW-R1. VIEW-R8 refines VIEW-R7’s
publication obligation. These are partial refinements, not proof of complete
coverage, AND/OR grouping, or satisfaction. New records start at revision 1.
No reviewed dependency pins or implementation decisions are invented.

## Meaning of consistency and confirmation

Consistency inspection separates structural diagnostics, direct target-pin freshness,
and human judgments about compatible meaning. It must not produce an unsupported
“model approved” verdict. Missing evidence is not consistency; matching revisions
are not approval. Semantic contradiction detection is not promised.

“No source change needed” is a local affirmative review of one stale Depends on or
Addresses edge. It advances that edge’s target pin, not the source’s material revision.
The initial workflow requires committed, non-pending endpoints. Source editing,
materiality changes, missing-basis initialization, and bulk confirmation are outside
this workflow. Unresolved findings retain the old basis and explicit review prose.
Applied updates remain pending until a separately authorized commit.

## Semantic-UI application

| Skill principle | Proposed obligation |
|---|---|
| Intent and stable domain identity | VIEW-R2/R3/R9: shared identities across graph, list, detail, and review |
| Set context high; select representation locally | VIEW-R9: inherited defaults, explicit overrides, bounded vocabulary |
| Separate representation and emphasis | VIEW-R9/R10: layout and priority do not change domain meaning |
| Adapt to device, permissions, loading, workflow | VIEW-R11/R12/R13: accessible alternatives, explicit states, real authorization |
| Simple mechanisms and visible fallbacks | VIEW-R9/R12: no unnecessary context machinery or silent blank states |

These principles constrain behavior and composition. They do not select React,
CSS conventions, a component library, a graph layout engine, or a server framework.

## Integration boundary and open design questions

The existing CLI exposes graph data, definitions/history, validation, direct freshness,
and preview/apply pin operations. Graph output alone has no freshness or definition
content. The viewer needs coherent review evidence, not just a graph visualization.
See [command documentation](../systura/revision-tooling.md) and the independent protocol’s
[local review](../../systura-protocol/relation-aware-reviews.md) and
[publication rules](../../systura-protocol/revision-tooling.md) for context. This
model states its own viewer obligations rather than claiming CLI features satisfy them.

Unknown decisions, to resolve before implementation:

- Delivery and connection: local application, browser with local service, or another
  arrangement; imported-snapshot support beyond read-only inspection.
- Coherent capture across graph, status, definitions, and history. Existing separate
  command results do not by themselves establish one shared working snapshot.
- Trusted write-service boundary, repository selection, authorization, and deployment.
- How unresolved/adverse review prose is authored and saved without becoming a second
  authoritative review ledger; read access must preserve existing prose regardless.
- Comparison layout and exact historical-occurrence selection when a revision has
  several retained states; no unique exact review basis is inferred from a pin alone.
- Supported browsers/devices, representative model sizes, latency targets, and user
  evaluation conditions. No performance or usability threshold is claimed yet.

A decisions/qualities set and implementation plan can follow requirement review.
No Munera implementation task or runtime change is included in this proposal.
