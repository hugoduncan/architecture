# Scope and domain

## Subject, stakeholders, and life cycle

The system-of-interest is the **KAOS-assisted modeling process**: the skill
package, the assistant that follows it, the requester, and the relevant domain
reviewers. Its purpose is to turn available stakeholder concerns into a reviewable,
explicitly qualified goal model.

The software boundary contains A1, the executing assistant. The Markdown skill
is passive input, not an agent. The host runtime, file access, and source providers
are environmental services. Human roles A2 and A3 are inside the wider process
but outside its software boundary. This is a proposed boundary, pending confirmation.

Stakeholders are the requester, who needs useful requirements; domain and external
responsibility owners, who need accurate allocations; and skill maintainers and
future model readers, who need clear method and evidence limits. The requester
owns scope and priority decisions. Each external responsibility needs its own owner.
No named reviewer has agreed to the proposed expectations.

The modeled execution starts when the skill is invoked and ends with delivery of
a model or explicit unresolved questions. Skill maintenance spans authoring,
revision, use, and review. Tool training, runtime implementation, autonomous
follow-up, and deployment of a modeled system are outside this application.

## Sources and status

This view describes the written skill and its intended execution, not measured
assistant behavior. Source meanings used here are stated in the goal and operation
records. Sources are the skill entry point, method, templates, terminology, source
limits, completion policy, and reasoning checks under `skills/kaos/`. The inspected
committed source state is repository commit
`c5b042d` (before the independent-output clarification). The current user
clarification supplies the separation between analysis and authoritative-model
updates. It is a workflow constraint, not a new KAOS semantic rule.

The original analysis was coupled to the governing model. This view re-expresses
that analysis using local definitions and IDs; it is not a fresh, blind, or
independently reviewed analysis. Historical origin does not make its claims true.

The cited KAOS papers were not read in full during this work. The skill's source
file reports metadata checks and limited abstract access only. Local completion
and challenge procedures are not attributed to those papers. No formal or ISO
conformance claim is made.

## Domain properties and assumptions

| ID | Statement and source | Limit |
|---|---|---|
| DP1 | The inspected skill package is Markdown instructions with linked method and template files. | It has no independently executing controller; compliance depends on A1. |
| DP2 | The method defines software leaves as requirements and environment leaves as expectations. | This is a KAOS classification, not a universal requirement level. |
| DP3 | Written instructions do not themselves schedule execution or obtain human consent. | A1 requires runtime access; A2/A3 retain control of their responses. |
| U1 | A1 can read the skill and available sources and deliver text. | Demonstrated for these local files only; not for every future invocation. |
| U2 | A2 and A3 can provide authoritative, timely responses. | Unverified; no response deadline or service agreement exists. |
| U3 | The chosen boundary matches intended use. | Requires requester confirmation. |

DP1–DP3 describe the inspected representation and vocabulary, not desired behavior.
U1–U3 are assumptions, not hidden domain laws or accepted expectations.

## Agent capabilities

| Agent | Observes | Controls | Capability and agreement limit |
|---|---|---|---|
| A1 Assistant; inside software | Available requests, source files, responses, tool results | Its questions, analysis, output, authorized file changes | Cannot observe unavailable facts, force replies, or grant human approval |
| A2 Requester/decision owner; environment | Questions, goals, proposed priorities | Its scope and intent decisions | Availability and authority for all stakeholders unconfirmed |
| A3 Domain/responsibility reviewer; environment | Assigned claims, external capabilities, evidence | Its judgments and responsibility agreement | Role must resolve to one owner for each expectation instance |
| A4 Host/source services; environment | Access requests | Delivery or rejection of data and tool actions | No guaranteed availability or completeness; no accepted leaf allocation |

A2 and A3 can be the same person but remain distinct responsibilities. Where
several external owners exist, instantiate separate A3 expectations; do not assign
one indivisible leaf to a group.

## Objects and time

| Object | Identity, attributes, and states |
|---|---|
| Invocation | Request and scope; initiated → scoped → modeled → reported; may pause for input |
| Source claim | Source path/link, assertion, evidence limit; observed, proposed, unknown, or challenged |
| Goal | Stable ID, statement, source, scope, kind, owner, status; proposed or accepted, with unresolved obligations tracked separately |
| Refinement group | Group ID, parent, jointly required children, alternative set, selection, three proof obligations |
| Assignment | Leaf ID, one agent, classification, capability evidence, agreement status |
| Operation/check | ID, applicable goals, inputs, conditions, outputs, result and evidence reference |
| Issue/decision | Obstacle or conflict witness, owner, options, status, residual exposure |
| Report | Model snapshot and evidence status; draft until material gaps are resolved |

“Before reporting” is an ordering constraint, not an elapsed-time guarantee.
No skill response deadline, latency target, or token budget is accepted. Quality
assessment methods and units are stated in [evaluation](evaluation.md). Paper-specific temporal semantics and
formal executable notation are outside this draft.
