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

Primary instructions: [SKILL.md](../../skills/kaos/SKILL.md),
[method](../../skills/kaos/method.md), [templates](../../skills/kaos/templates.md),
[source limits](../../skills/kaos/sources.md), [method vocabulary](../../skills/kaos/terminology.md),
and [shared vocabulary](../../skills/terminology.md). The
[source observation](attachments/source-snapshot.md) records the inspected state.
The user's request selects KAOS analysis and Systura storage.
The revised skill adds [local completion policy](../../skills/kaos/completion.md),
[reasoning procedures](../../skills/kaos/reasoning-checks.md), and
[review records](../../skills/kaos/review-records.md). These procedures do not extend
KAOS semantics; their exact form is not attributed to the cited papers. Existing code is
not used as authority for desired stakeholder behavior.

Current observations concern the written instructions. Requirement statements
express intended execution. The proposed boundary, human expectations, inferred
failure conditions, and comparison alternatives are not observed runtime facts.

## Domain properties and assumptions

| ID | Statement and source | Limit |
|---|---|---|
| DP1 | The inspected skill package is Markdown instructions with linked method and template files. | It has no independently executing controller; compliance depends on A1. |
| DP2 | The method defines software leaves as requirements and environment leaves as expectations. | This is a KAOS classification, not a universal requirement level. |
| DP3 | The current Systura relationship grammar has no refinement-group or obstacle relation. | Applies to the inspected local protocol. |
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
measurements specify units in KAOS-Q1–Q3. Paper-specific temporal semantics and
formal executable notation are outside this draft.
