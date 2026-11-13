# KAOS analysis: inspection and authoritative approval

> **Superseded historical model.** [S7](../requirements.md) excludes approval; below is not an active contract.

**Draft, 2026-11-12.** Applies the [KAOS skill](../../../skills/kaos/SKILL.md) to
desired behavior of the existing viewer. The system-of-interest includes the
viewer, reviewers, review policy, browser, and file handoff. Only the viewer is
software under design. Board editing, collaboration, and business execution are
excluded. Approval is authoritative without authentication or identity verification;
this is a confirmed constraint, not an alternative to reconsider.

## Sources and authority

[S1–S6 and R1–R8](../requirements.md), [R9–R13](approval.md), and the
[Problem Frames context](context.md) remain authoritative input records. This model
refines them rather than replacing their IDs. S5 confirms inspection plus approval;
S6 confirms authority without identity checks. Neither approves every refinement.
Existing [design](../../event-storming-viewer.md), [model code](../../../skills/event-storming/viewer/model.js),
and [interaction code](../../../skills/event-storming/viewer/viewer.js) describe
current behavior, not stakeholder intent. Approval is not implemented.

Method semantics come from the local skill; its [source limits](../../../skills/kaos/sources.md)
apply. No primary KAOS full text or formal proof tool was consulted.

## Canonical model records

- [Domain and agents](kaos/domain-and-agents.md): objects, domain properties,
  assumptions, single-agent allocations, and environmental expectations.
- [Operations and evidence](kaos/operations-and-evidence.md): operationalization
  and acceptance checks for each software leaf, with existing evidence limits.
- [Obstacles and decisions](kaos/obstacles-and-decisions.md): witnesses, conflicts,
  policy alternatives, and unresolved refinement obligations.

Prefixes `KG`, `KE`, `RF`, `ALT`, `AG`, `OBJ`, `DP`, `KA`, `OP`, `V`, `OB`, `CF`,
and `DEC` identify KAOS records; PF domain IDs retain their existing meanings.

## Goal graph

All statements below are **proposed refinements** of the cited sources, except
that no board editing and authoritative/no-authentication scope are confirmed.
The product owner is the proposed policy decision owner, not an assigned software
agent. Core goals KG0–KG3 take priority over optional layout sophistication.
No stakeholder priority ranking beyond the confirmed scope has been elicited.

| ID | Goal statement | Kind / source |
| --- | --- | --- |
| KG0 | Each completed inspection/approval handoff preserves board meaning, scoped authoritative decisions, and recoverable artifacts under the agreed operating conditions. | Achievement; S1–S6 |
| KG1 | Throughout a supported inspection, the available presentation corresponds to the accepted snapshot and supports review without altering its assertions. | Maintenance; R1–R4, R6–R8 |
| KG2 | Each confirmed review decision has authoritative effect only for its stated snapshot/scope, with intelligible history and no identity-check prerequisite. | Maintenance/achievement; R9–R12, S5/S6 |
| KG3 | Each successfully completed handoff preserves the board and review records; users are not told that merely requested saving is durable. | Achievement/avoidance; R5, R8, R13 |
| KG4 | For every accepted board, emit a presentation preserving identities, full text, types, ordering, explicit links/conditions, provenance, missing-data markers, and source/example review limits. | Maintenance; R1/R2/R8 |
| KG5 | After each delivered navigation/filter command, expose corresponding selection, matches, and keyboard-reachable full details without mutating board values or inferring approval scope. | Achievement; R3/R10 |
| KG6 | For every import, reject read/schema failures without replacing accepted state; accept only the latest non-superseded request and prevent stale selection/approval context. | Maintenance; R4/R10 |
| KG7 | During supported use, require only local assets, treat imported strings as data, and initiate no board transmission or identity-verification workflow. | Avoidance; R6/R7/R9, S6 |
| KG8 | For every explicit, valid confirmation, record snapshot, scope, meaning, declared reviewer, and time provenance without board mutation; never approve through inspection alone. | Achievement; R9/R10 |
| KG9 | Always distinguish applicable authoritative approval from absent, withdrawn, mismatched, or conflicting records, without claiming verified identity, consensus, or scope beyond the decision. | Maintenance; R10/R11 |
| KG10 | For every policy-permitted withdrawal/replacement, preserve prior records and attribution; unresolved conflicting records must not become silent approval. | Maintenance/achievement; R12 |
| KG11 | For every export command, supply complete snapshot/review payloads independent of filters; reload supported records without losing values, bindings, or history. | Achievement; R5/R13 |
| KG12 | Throughout review, distinguish pending local changes, download requests, and available save evidence; communicate nonpersistence without claiming unobserved durability. | Maintenance; R8/R13 |

KG4–KG12 are leaf requirements assigned to AG1. Environmental leaves KE1–KE4
are defined separately, not hidden inside these software promises. Achievement
means after the triggering interaction settles in a responsive environment;
no response-time SLA is approved. Safety properties apply during transitions too.

## Refinement groups

Each row is one AND group, not a list of alternatives. `KE` leaves are essential
dependencies. No group is formally proved.

| ID | Parent | Children, jointly required | Check status |
| --- | --- | --- | --- |
| RF0 | KG0 | KG1, KG2, KG3 | Informal coverage argument; completion and policy conditions need agreement |
| RF1 | KG1 | KG4, KG5, KG6, KG7, KE1 | Argued correspondence under DP1/DP2 and KA1; accessibility coverage unresolved |
| RF2 | KG2 | KG6, KG8, KG9, KG10, KE2, KE4 | Conditional argument; authority policy comes from S6, lifecycle details unresolved |
| RF3 | KG3 | KG11, KG12, KE1, KE3 | Conditional on successful permitted saving; no crash-durability guarantee |

Shared KG6 is deliberate: stale imports threaten both inspection and approval.
The groups are acyclic and each child has a distinct role; formal sufficiency,
consistency, and minimality remain open. [ALT1](kaos/obstacles-and-decisions.md)
contains explicit OR candidates for KG8's approval-scope operationalization.

## Checks performed

AI review and a local structural check found definitions for KG0–KG12 and KE1–KE4,
operation/check links for every software leaf, and trace coverage for R1–R13.
All local Markdown links resolved; every viewer document remains below 1,000 words.
These are document/model checks, not proof of refinement correctness, stakeholder
validation, or implementation compliance. No new runtime tests ran; detailed
approval policies and environmental expectations remain unagreed.

**First decision:** whole-board approval only, or explicit partial scopes? Both
retain full snapshot binding. This determines what confirmation, applicability,
and acceptance tests must mean; neither is silently selected here.
