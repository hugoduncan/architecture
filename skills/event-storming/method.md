# Notation and modeling checks

## Working legend

Agree on the legend with participants. These are common conventions, not a
mandatory universal palette. Always include a text type; color is optional.
Introduce each type only when it helps the selected format.

| Type | Common color | Meaning and check |
| --- | --- | --- |
| Domain event | Orange | A domain-relevant fact that occurred. Use past tense and business language. |
| Command | Blue | An intent or request. Use an imperative verb. It can fail or be rejected. |
| Actor | Yellow | A person or role that initiates a command or makes a decision. |
| Policy | Lilac | A reaction: “Whenever event X occurs, if condition Y holds, request Z.” |
| Read model / information | Green | Information an actor or policy needs to decide. Not necessarily a database view. |
| External system | Pink | A dependency outside the chosen boundary. Record what is known about its behavior. |
| Aggregate | Pale yellow | A candidate consistency boundary that enforces business invariants when handling commands. |
| Hot spot | Red | A question, conflict, risk, or missing fact. Keep it visible and actionable. |

Business facts can occur outside software. Do not discard them because no
application emits a message for them. A domain event is not necessarily a log
entry, message, persisted event, or event-sourcing record.

## Connections

A useful detailed pattern is:

`actor + decision information → command → rule enforcement → event`

A reaction can continue the flow:

`event → policy [condition] → command`

These are thinking aids, not required shapes for all behavior. An external
system or elapsed deadline can start a flow. A command can produce several
outcomes. Model relevant rejection outcomes as facts in domain language, rather
than assuming that every command yields its intended success event.

Label connections by meaning: precedes, requests, reacts to, produces, reads,
or crosses a boundary. Do not use one unlabeled arrow to mean both temporal
order and causation. Identify branch conditions, joins, and repeated occurrences.
Use a stable event type with scenario-specific occurrences when necessary.

For a policy, identify its responsible person or mechanism. Record any delay,
condition, retry, or escalation that changes the story. A policy is not merely
a general business constraint: invariants constrain valid changes; policies
initiate reactions. Record both where needed.

## Scale-specific checks

### Big Picture

- Does the timeline tell a business story across teams and systems?
- Are major alternative perspectives and disagreements still visible?
- Are important delays, handoffs, problems, and opportunities represented?
- Do candidate boundaries follow differences in language and responsibility,
  rather than only the existing organization chart?

Do not require commands, aggregates, or complete exception detail at this scale.
Pivotal events can reveal a change in process segment, responsibility, or business meaning.
They suggest questions about boundaries; they do not prove boundaries.

### Process Modelling

- Is the scenario concrete enough to follow from trigger to outcome?
- Can each decision-maker obtain the information they need?
- Are human actions distinct from automated reactions?
- Are rejection, interruption, recovery, and external dependencies covered where
  they change the outcome?
- Are waiting periods and deadlines explicit when they matter?

Use examples to test general statements. “Payment always succeeds” requires
challenge, not silent acceptance.

### Software Design

- Which invariant must hold when a command completes?
- Which state must be checked and changed together to enforce it?
- Which outcomes can arrive later, and what happens if they do not arrive?
- What happens when commands compete, repeat, or arrive out of order?
- Does a proposed aggregate have a business reason, rather than merely matching
  an entity, table, or large graph of related objects?
- Do proposed bounded contexts have coherent language, responsibilities, and
  explicit interactions?

Distinguish an aggregate's consistency boundary from a bounded context's model
and language boundary. Neither is automatically a deployment boundary. Consider
multiple designs if the evidence does not support one. Move implementation
choices into a separate design decision after the domain model is reviewed.

## Facilitation safeguards

Give each perspective room to contribute. Ask for concrete cases when an abstract
debate stalls. Timebox a dispute, retain its alternatives, and identify the next
source of evidence. Do not let the assistant replace a domain expert's account
with a plausible invented rule.

Keep unknown facts separate from proposed improvements. Preserve minority
accounts until evidence or an explicit decision resolves them. Participant
agreement is evidence of shared understanding, not proof of operational truth.
