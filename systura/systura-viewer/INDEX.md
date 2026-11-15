# Systura viewer product model

## Purpose and status

Proposed requirements for `systura-viewer`: explore a Systura model, its links, and
its consistency findings; explicitly reconcile an outdated reviewable link when
no source change is needed. The user requested this model and use of the
[semantic-UI skill](../../.psi/skills/semantic-ui/SKILL.md) to propose requirements.
Browser-based local delivery is selected in VIEW-D1 below. No viewer implementation,
complete approved design, satisfaction, or measured benefit is claimed.

This is separate from the [CLI product model](../systura-cli/INDEX.md), task-012
implementation model, and EventStorming viewer. In particular, the EventStorming
viewer’s read-only product scope does not apply to this new product.

## Operating scope

A local development tool used by a developer on their working repository, with
existing operating-system and repository permissions. No viewer-managed users,
login, roles, or access grants. Remote access and shared multi-user service operation
are outside scope.

One explicit link confirmation requests the pin update. The viewer shows the
repository, edge, and old-to-new revision, not a required file-diff preview or a
second approval step. File diffs, staging, and commits belong in normal Git tooling.
Local execution safety, stale-input checks, and data preservation remain required.

[VIEW-R15 — Use the Systura CLI as the Graph Provider](requirements/VIEW-R15-use-the-systura-cli-as-the-graph-provider.md)
defines the operating context: the CLI provides the graph through its public
machine-readable output; the viewer presents and navigates it. The viewer does not
reconstruct the authoritative graph from repository files. Local transport remains
undecided; graph output alone is not complete review evidence.

## Architecture decisions

- [VIEW-D1 — Use Browser-based Local Delivery](decisions/VIEW-D1-use-browser-based-local-delivery.md)
  — browser UI connected to a service on the same machine; local assets and public
  CLI operations, without a hosted service. Frameworks and connection protocol remain open.

## Product maturity

[VIEW-R14 — Maintain Prototype Maturity](requirements/VIEW-R14-maintain-prototype-maturity.md)
sets the viewer's maturity to **prototype** for controlled use and evaluation, not
production readiness or a stable public interface guarantee. Passing tests or task
acceptance does not advance this maturity. Local execution safety and explicit link-confirmation obligations
remain in force. This constraint does not claim that a viewer implementation exists.

## Requirement map

- [VIEW-R1 — Explore and Review Systura Models](requirements/VIEW-R1-explore-and-review-systura-models.md)
- [VIEW-R2 — Explore Propositions Without Losing Context](requirements/VIEW-R2-explore-propositions-without-losing-context.md)
- [VIEW-R3 — Inspect Directed Typed Relationships](requirements/VIEW-R3-inspect-directed-typed-relationships.md)
- [VIEW-R4 — Identify Model State and Evidence Scope](requirements/VIEW-R4-identify-model-state-and-evidence-scope.md)
- [VIEW-R5 — Distinguish Consistency Findings from Review Judgments](requirements/VIEW-R5-distinguish-consistency-findings-from-review-judgments.md)
- [VIEW-R6 — Inspect the Evidence for a Local Link Review](requirements/VIEW-R6-inspect-the-evidence-for-a-local-link-review.md)
- [VIEW-R7 — Confirm No Source Change for One Outdated Link](requirements/VIEW-R7-confirm-no-source-change-for-one-outdated-link.md)
- [VIEW-R8 — Apply Review Updates to the Working Repository](requirements/VIEW-R8-apply-review-updates-to-the-working-repository.md)
- [VIEW-R9 — Adapt Representation to Semantic Context](requirements/VIEW-R9-adapt-representation-to-semantic-context.md)
- [VIEW-R10 — Prioritize Findings Without Hiding Their Meaning](requirements/VIEW-R10-prioritize-findings-without-hiding-their-meaning.md)
- [VIEW-R11 — Support Accessible Exploration and Review](requirements/VIEW-R11-support-accessible-exploration-and-review.md)
- [VIEW-R12 — Make Loading and Failure States Explicit](requirements/VIEW-R12-make-loading-and-failure-states-explicit.md)
- [VIEW-R13 — Keep Local Repository Operations Safe](requirements/VIEW-R13-keep-local-repository-operations-safe.md)

- [VIEW-R14 — Maintain Prototype Maturity](requirements/VIEW-R14-maintain-prototype-maturity.md)
- [VIEW-R15 — Use the Systura CLI as the Graph Provider](requirements/VIEW-R15-use-the-systura-cli-as-the-graph-provider.md)
- [VIEW-R16 — Use the Systura CLI for Model Operations](requirements/VIEW-R16-use-the-systura-cli-for-model-operations.md)
- [VIEW-R17 — Keep the Repository Authoritative](requirements/VIEW-R17-keep-the-repository-authoritative.md)
- [VIEW-R18 — Coexist with Editors and Git Operations](requirements/VIEW-R18-coexist-with-editors-and-git-operations.md)
- [VIEW-R19 — Make CLI Compatibility and Availability Explicit](requirements/VIEW-R19-make-cli-compatibility-and-availability-explicit.md)
- [VIEW-R20 — Operate Locally Without Hosted Dependencies](requirements/VIEW-R20-operate-locally-without-hosted-dependencies.md)

VIEW-R2–R7, VIEW-R9–R13, and VIEW-R15–R20 contribute to VIEW-R1. VIEW-R8
refines VIEW-R7's publication obligation. VIEW-R14 relates to VIEW-R1, and VIEW-R15
relates to CLI-R15. These are partial contributions, not proof of complete coverage,
AND/OR grouping, or satisfaction. No reviewed dependency pins are implied.

VIEW-R1 is at revision 3; VIEW-R8 and VIEW-R13 are at revision 2. Other viewer
requirements are at revision 1. The delivery decision changes no requirement or pin.

## Additional operating context

Following the [context guide](../../ramora/system-design/context.md), the model separates:

- **Human environment:** the developer supplies code and domain knowledge and uses
  the viewer alongside an editor, terminal, and Git. The viewer does not replace
  semantic judgment or require source editing and Git work to move into it.
- **Interacting systems:** the CLI provides graph data and model operations. Repository
  definitions remain authoritative, Git retains history, and editors and Git tools
  may change the worktree while the viewer is open. Caches are disposable.
- **Constraints:** a compatible local CLI is required. After installation, normal use
  works without Internet access or hosted services and keeps repository content local.
  Manual refresh and one documented compatible CLI version can suffice for the prototype.

These constraints do not select a delivery framework, automatic file watcher, separate
model database, or broad compatibility policy.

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
Applied updates remain pending until the developer commits them with normal Git tooling.

## Semantic-UI application

| Skill principle | Proposed obligation |
|---|---|
| Intent and stable domain identity | VIEW-R2/R3/R9: shared identities across graph, list, detail, and review |
| Set context high; select representation locally | VIEW-R9: inherited defaults, explicit overrides, bounded vocabulary |
| Separate representation and emphasis | VIEW-R9/R10: layout and priority do not change domain meaning |
| Adapt to device, permissions, loading, workflow | VIEW-R11/R12/R13: accessible alternatives, explicit states, actual local capabilities |
| Simple mechanisms and visible fallbacks | VIEW-R9/R12: no unnecessary context machinery or silent blank states |

These principles constrain behavior and composition. They do not select React,
CSS conventions, a component library, a graph layout engine, or a server framework.

## Integration boundary and open design questions

See [integration boundary and open design questions](INDEX/integration-boundary.md)
for CLI/protocol boundaries, evidence coherence, local delivery, supported versions,
and remaining implementation choices. No implementation or satisfaction is claimed.
