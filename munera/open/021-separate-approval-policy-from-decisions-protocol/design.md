# Separate approval policy from the Decisions protocol

## Intent

Systura Decisions must support different authorization workflows without changing
what a valid record or review means. Remove protocol-mandated approval gates while
preserving explicit semantic judgments, valid-result rules, and durable history.

## Context and governing propositions

The user requested this task after selecting the recommendation to move permission
and confirmation rules out of the protocol, not to remove review meaning.

- [Protocol entry point](../../../systura-decisions-protocol.md) and
  [operation rules](../../../systura-decisions-protocol/revision-tooling.md) currently
  require explicit authorization, preview and explicit apply, and authorized commits.
- [R17](../../../systura/decisions/systura-decisions-protocol/requirements/R17-make-protocol-standalone-and-mechanistic.md)
  requires a standalone, mechanistic, concise protocol.
- [R28](../../../systura/decisions/systura-decisions-protocol/requirements/R28-scope-the-protocol-to-single-developer-use.md)
  defines single-developer use and retains explicit review judgments and valid-result rules.
- [D22](../../../systura/decisions/systura-decisions-protocol/decisions/D22-use-revision-pinned-links-for-local-review.md)
  and [D24](../../../systura/decisions/systura-decisions-protocol/decisions/D24-pin-reviewable-relationship-target-revisions.md)
  govern local review and pinned review bases.
- [Q1](../../../systura/decisions/systura-decisions-protocol/qualities/Q1-llm-context-usage.md)
  and [Q2](../../../systura/decisions/systura-decisions-protocol/qualities/Q2-maintenance-cost.md)
  frame context and maintenance costs. No measured improvement is assumed.

## Selected design

Separate three concerns:

1. **Authorization policy:** who may edit or commit, reviewer selection, required
   confirmation steps, and permission for automation belong to the adopting
   workflow or tool policy. The protocol does not require a separate approval
   exchange, mandatory preview/apply gate, or prohibition on automatic commits.
2. **Semantic judgment:** materiality, replacement identity, and source suitability
   for a target revision remain explicit review obligations. Moving permission
   rules does not permit mechanical checks to invent judgments.
3. **Mechanical validity:** identity, revision allocation, relationship syntax,
   retained history, pending state, and valid-result rules remain protocol rules.

A commit records a durable state, not approval or correctness. A matching pin
records revision agreement, not proof of completed review. Advancing a review pin
still requires an affirmative judgment about the selected relationship; copying
numbers from a freshness report is not reconciliation.

Keep one primary authorization-boundary rule and refer to it where needed. Describe
mechanisms and limits in the protocol; put rationale in the development model.

## Scope

- Revise the Decisions entry point and detail documents to establish this boundary
  and remove conflicting permission, confirmation, and automatic-commit restrictions.
- Preserve validation, semantic review, explicit unresolved/adverse issues, and the
  distinction between pending edits and committed reconciliation.
- Record the project choice in the existing Decisions development model. Review
  affected propositions for materiality, replacement, and conflicts; do not update
  pins merely to clear reports.
- Align maintained guidance that presents approval gates as protocol requirements.
  Identify current CLI, viewer, and workflow gates as local policy where applicable.
  Existing behavior may remain stricter than the protocol.

## Exclusions

No CLI or viewer behavior change, new approval service, role model, review ledger,
automatic-commit feature, record schema, or storage migration. Do not change
Systura Entities, task-lifecycle, or extract-task-decisions behavior. Do not relax
repository or agent permissions. Do not rewrite historical task evidence. Any
request to remove existing tool gates is separate work.

## Alternatives

- Retain all approval gates: preserves current wording but couples the protocol to
  one workflow.
- Move permission policy out and retain review meaning: selected; permits multiple
  workflows with the same record semantics.
- Remove review obligations as well: rejected; changes pins from reviewed bases
  into observed versions and weakens the intended model.

## Acceptance criteria

1. The standalone protocol assigns authorization, reviewer selection, confirmation,
   and permission to commit to adopting workflows or tools. It does not mandate a
   separate approval step, preview/apply gate, or ban automatic staging/committing.
2. Materiality and replacement judgments, affirmative pin reconciliation,
   source-edit review, and explicit adverse/unresolved issues remain required.
   Read operations and maintenance still cannot invent judgments or advance pins.
3. Identity, revision, history, pending-state, validation, and freshness semantics
   remain unchanged. Neither commits nor fresh pins establish approval or correctness.
4. A documented scenario review covers direct developer edits, automation under
   standing permission, and per-change confirmation. Each can conform with the
   same judgments and valid records; none requires a new protocol approval record.
5. The same review rejects copying current pin numbers without judgment and rejects
   treating pending changes or a successful validation as durable reconciliation.
6. Maintained guidance distinguishes protocol obligations from stricter local tool
   policy. Existing CLI/viewer/workflow gates and repository permissions are not
   silently removed or presented as changed behavior.
7. The project decision is modeled with traceable rationale and affected propositions
   reviewed. Relevant structural and link checks pass; verification evidence states
   its limits. No new software component is introduced.
