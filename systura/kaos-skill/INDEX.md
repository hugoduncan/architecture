# KAOS skill model

**Draft — 2026-11-13.** This is a model of the KAOS skill itself, not a model
of a system supplied to that skill. It describes intended execution of the
current instructions. It does not establish that an assistant always follows them.

## Read by concern

- [Scope and domain](scope-and-domain.md): boundary, sources, objects, agents,
  assumptions, and time semantics.
- [Goal model](goal-model.md): root goal, refinement groups, alternatives,
  allocation, and refinement arguments.
- [Operations](operations.md): triggers, inputs, outputs, and required effects.
- [Obstacles and conflicts](obstacles-and-conflicts.md): failure witnesses,
  possible responses, and unresolved decisions.
- [Verification](verification.md): checks performed and remaining obligations.
- [Skill update review](attachments/skill-update-review.md): current change scope,
  checks, and remaining evaluation needs.
- [Source observation](attachments/source-snapshot.md): original inspected source bytes
  and source limits; evidence only.

## Systura propositions

Search the repository-wide [requirements](../requirements-index.tsv),
[decisions](../decisions-index.tsv), and [qualities](../qualities-index.tsv)
indexes for entity `kaos-skill`. Each row gives the authoritative definition path.
Filter the [relationship index](../relationships-index.tsv) by a `KAOS-` source
or target ID for outgoing or incoming links.

| IDs | Meaning |
|---|---|
| KAOS-R1 | Composite goal: provide a reviewable goal-oriented model |
| KAOS-R2–R10 | Software-leaf obligations assigned to the assistant |
| KAOS-R11–R12 | Environment expectations for intent and domain review |
| KAOS-D1 | Current instruction: explicit goal groups and single-agent leaves |
| KAOS-D2 | Current instruction: unresolved models remain draft |
| KAOS-D3 | Local choice: retain KAOS semantics beside Systura records |
| KAOS-Q1–Q3 | Evaluation of claim transparency, traceability, and effort |

The Systura definitions contain each proposition's required meaning. These
supporting documents carry KAOS constructs that Systura does not natively type.
They are model specifications, not evidence attachments. Do not treat `Related to`
as AND refinement, OR selection, obstacle obstruction, or satisfaction.
A Systura requirement record can hold a composite goal or environment expectation;
only explicitly classified software leaves are KAOS requirements.

## State and limits

The obligations are draft interpretations of the skill. D1 and D2 describe its
current instructions; they are not evidence of an approved historical decision.
D3 records the representation choice for this request. No stakeholder acceptance,
formal proof, measured quality result, or reviewed Systura relationship is claimed.

R2, R8, R9, and R10 are revised for the requested skill improvements.
They add a completion target, substantive reasoning checks, separate maturity
statuses, and bounded stopping. Existing decisions remain unchanged; their
appropriateness is not inferred from the requirement edits.

Proposition versions derive from commits that change their states;
resolve them with the Systura current operation rather than embedding a self-reference.
No relationship review events have been recorded.
The user’s existing skill and `AGENTS.md` edits are preserved. No task, runtime
implementation, or modeling-tool installation is part of this work.

**Most important remaining decision:** confirm that the intended subject is the
assistant-mediated modeling process, with the human requester and domain reviewers
outside the software boundary. A document-only scope would replace operational
assistant obligations with obligations on the skill text and change allocation.
