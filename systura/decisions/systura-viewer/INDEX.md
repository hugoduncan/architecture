# Systura viewer product model

## Purpose and status

Proposed requirements for `systura-viewer`: explore a Systura model, its links, and
its consistency findings; explicitly reconcile an outdated reviewable link when
no source change is needed. The user requested this model and use of the
[semantic-UI skill](../../../.psi/skills/semantic-ui/SKILL.md) to propose requirements.
Browser-based local delivery is selected in VIEW-D1 below. Task 014 supplies the
[read-only prototype](../../../viewer/README.md); task 015 extends it with Working/HEAD
selection, facets, a summary and neighborhood diagram, separate findings streams,
retained history, and link evidence from separately attributed reads. Review
judgments and writes are not implemented. Multiple retained occurrences require
explicit choice; agreement of revision and pin values is not approval.

The [task-015 evidence map](../../../munera/closed/015-systura-viewer-read-only-inspection/evidence-acceptance.md)
records regression, bounded offline, and ordinary/linked-worktree preservation
checks. Basic accessibility reconciliation is complete. VIEW-D13–VIEW-D20 record the
implemented task-015 choices; task handoff validation is complete. VIEW-D12 requires basic accessibility checks,
not spoken screen-reader checks. Offline evidence covers packaged assets and local
CLI reads with external networking unavailable, not browser background silence.
No full product conformance, approval, or measured benefit is claimed.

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
reconstruct the authoritative graph from repository files. VIEW-D5 selects same-origin HTTP/JSON transport; graph output alone is not complete
review evidence.

## Architecture decisions

- [VIEW-D1 — Use Browser-based Local Delivery](decisions/VIEW-D1-use-browser-based-local-delivery.md)
  — browser UI connected to a service on the same machine; local assets and public
  CLI operations, without a hosted service. VIEW-D4 selects the stack and VIEW-D5
  selects the connection protocol.

- [VIEW-D2 — Check Material Revisions and Pins Before Confirmation](decisions/VIEW-D2-check-material-revisions-and-pins-before-confirmation.md)
  — compare the reviewed edge, stored pin, and endpoint material revisions; require
  committed non-pending endpoints. No general evidence-session mechanism. Keep the
  CLI's exact-input safeguards within publication, not across the full review interval.

- [VIEW-D3 — Use a Request Token and Localhost by Default](decisions/VIEW-D3-use-a-request-token-and-localhost-by-default.md)
  — protect repository writes with a secret request token; listen only on localhost
  by default. Token delivery and lifetime remain open. This resolves the mechanism
  left open in VIEW-D1 without changing its browser/local-service delivery choice.

- [VIEW-D4 — Use a Dependency-light Python and Browser Stack](decisions/VIEW-D4-use-a-dependency-light-python-and-browser-stack.md)
  — Python 3.10+ standard library and locally packaged plain HTML/CSS/JavaScript,
  without frontend build or extra runtime packages. Resolves the stack choice
  left open in VIEW-D1; its Addresses links remain unassessed.

- [VIEW-D5 — Use Same-origin HTTP and JSON](decisions/VIEW-D5-use-same-origin-http-and-json.md)
- [VIEW-D6 — Bind One Foreground Service to One Worktree](decisions/VIEW-D6-bind-one-foreground-service-to-one-worktree.md)
- [VIEW-D7 — Invoke a Same-checkout CLI Through Bounded Subprocesses](decisions/archived/VIEW-D7-invoke-a-same-checkout-cli-through-bounded-subprocesses.md)
- [VIEW-D8 — Use Direct Semantic Inputs Before a Context Framework](decisions/VIEW-D8-use-direct-semantic-inputs-before-a-context-framework.md)
- [VIEW-D9 — Display Definition Content as Literal Text](decisions/VIEW-D9-display-definition-content-as-literal-text.md)
- [VIEW-D10 — Restrict Service Resources and Origins](decisions/VIEW-D10-restrict-service-resources-and-origins.md)
- [VIEW-D12 — Use Desktop Chromium with Basic Accessibility Checks](decisions/VIEW-D12-use-desktop-chromium-with-basic-accessibility-checks.md)
  — replaces retired [VIEW-D11](decisions/archived/VIEW-D11-start-with-desktop-chromium-support.md);
  screen-reader and spoken-output checks are not required.

VIEW-D4–D10 and VIEW-D12 record the current choices for task 014. Their Addresses links remain unassessed
and unpinned; implementation and passing tests do not establish approval.

The original task-015 handoff adds these eight decisions. Reviewable links remain
unassessed and unpinned.

- [VIEW-D13 — Compose link evidence from separate public reads with an agreement check](decisions/VIEW-D13-compose-link-evidence-from-separate-public-reads-with-an-agreement-check.md)
- [VIEW-D14 — Require explicit choice among same-revision occurrences](decisions/VIEW-D14-require-explicit-choice-among-same-revision-occurrences.md)
- [VIEW-D15 — Compare basis and current target as labeled literal panes](decisions/VIEW-D15-compare-basis-and-current-target-as-labeled-literal-panes.md)
- [VIEW-D16 — Resolve representation by override, region default, then fallback](decisions/VIEW-D16-resolve-representation-by-override-region-default-then-fallback.md)
- [VIEW-D17 — Keep structural and freshness findings as separate streams](decisions/VIEW-D17-keep-structural-and-freshness-findings-as-separate-streams.md)
- [VIEW-D18 — Provide a model summary and a neighborhood diagram as the overview](decisions/archived/VIEW-D18-provide-a-model-summary-and-a-neighborhood-diagram-as-the-overview.md)
- [VIEW-D19 — Use one global state selector for model reads](decisions/VIEW-D19-use-one-global-state-selector-for-model-reads.md)
- [VIEW-D20 — Accept known-conflict files only at startup](decisions/VIEW-D20-accept-known-conflict-files-only-at-startup.md)

A later task-015 test-review follow-up adds this implemented choice, separate
from the original eight-choice handoff:

- [VIEW-D22 — Inject nullable read infrastructure](decisions/VIEW-D22-inject-nullable-read-infrastructure.md)
  — ReadTransport owns Fetch access and response decoding; ReadDriver accepts
  transport and clock dependencies with explicit disabled states. Narrow checks
  supplement real transport and CLI entry-barrier tests. Implementation does not
  establish approval.

This decision applies to viewer tasks after task 015:

- [VIEW-D21 — Limit verification of prototype viewer tasks to a test budget](decisions/VIEW-D21-limit-verification-of-prototype-viewer-tasks-to-a-test-budget.md)
  — pure logic tests, contract and HTTP-policy tests, a small browser smoke set,
  and direct evidence for the obligations that VIEW-R14 does not waive. It does
  not remove the task-014 and task-015 tests.

## Layout redesign choices

Task 016 implements B2 panes, selectable neighborhoods, three graph modes, and
width rails. VIEW-D24 replaces retired VIEW-D18 (lifecycle revision 2), retaining
its model-summary filters. VIEW-D27 records the separate whole-model choice.
Reviewable links remain unassessed; recording does not establish approval.

- [VIEW-D23 Use a graph-first layout with a visible definition](decisions/VIEW-D23-use-a-graph-first-layout-with-a-visible-definition.md)
- [VIEW-D24 Keep model summary filters and make neighborhood nodes selectable](decisions/VIEW-D24-keep-model-summary-filters-and-make-neighborhood-nodes-selectable.md)
- [VIEW-D25 Annotate relationship titles from the graph observation](decisions/VIEW-D25-annotate-relationship-titles-from-the-graph-observation.md)
- [VIEW-D26 Derive link attention from separate freshness observations](decisions/VIEW-D26-derive-link-attention-from-separate-freshness-observations.md)
- [VIEW-D27 Provide three graph modes with fixed model-map coordinates](decisions/VIEW-D27-provide-three-graph-modes-with-fixed-model-map-coordinates.md)
- [VIEW-D28 Bundle and wrap large neighborhoods without hiding attention](decisions/VIEW-D28-bundle-and-wrap-large-neighborhoods-without-hiding-attention.md)
- [VIEW-D29 Use multi-select proposition type filters](decisions/VIEW-D29-use-multi-select-proposition-type-filters.md)

## Product maturity

[VIEW-R14 — Maintain Prototype Maturity](requirements/VIEW-R14-maintain-prototype-maturity.md)
sets the viewer's maturity to **prototype** for controlled use and evaluation, not
production readiness or a stable public interface guarantee. Passing tests or task
acceptance does not advance this maturity. Local execution safety and explicit link-confirmation obligations
remain in force. The read-only prototype does not complete the product obligations.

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

VIEW-R1 and VIEW-R8 are at revision 3. VIEW-R4, VIEW-R12, VIEW-R13, VIEW-R16,
VIEW-R11, and VIEW-R18 are at revision 2. Other viewer requirements are at revision 1.
VIEW-D1, VIEW-D2, and VIEW-D3 start at revision 1. VIEW-D2's and VIEW-D3's Addresses links remain unassessed;
committing their targets does not itself reconcile them or supply reviewed pins.

## Additional operating context

See [operating context](INDEX/operating-context.md) for the human environment,
interacting systems, and prototype constraints.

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

Confirmation checks the repository/worktree, source and target identities and material
revisions, relationship kind, and existing pin against those shown. Both endpoints
must remain committed and non-pending. Committed same-revision edits can pass: matching
numbers do not guarantee identical text. The viewer uses manual refresh and last-loaded
observations, not a general shared-snapshot session. CLI publication safeguards remain.
The protocol leaves concurrency behavior to implementations. See the integration
boundary for the remaining CLI expected-value binding work.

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
for CLI/protocol boundaries, revision-and-pin checks, local delivery, supported versions,
and remaining implementation choices. Partial implementation does not establish satisfaction.

Current CLI compatibility: [VIEW-D30 — Use the systura/2 Same-checkout CLI Contract](decisions/VIEW-D30-use-the-systura-2-same-checkout-cli-contract.md). VIEW-D7 is retired.
