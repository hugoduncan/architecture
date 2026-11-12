# EventStorming terminology mappings

Apply the [shared vocabulary](../terminology.md). The following are local
cross-method mappings, not additional ISO definitions.

| Method term | Meaning and mapping |
| --- | --- |
| Domain event | A domain fact that occurred, not a requirement or necessarily a software message. Proposed events describe hypothetical behavior, not observed facts. |
| Actor | A person or role initiating a command or decision. Identify stakeholder interests separately; not every stakeholder acts in the modeled process. |
| Policy | An event-triggered reaction rule, not automatically an externally imposed constraint or architecture principle. Record whether it is observed, proposed, or required. |
| Read model | Decision information in this method; not automatically an architecture view or database view. |
| Aggregate / bounded context | Candidate consistency / model-and-language boundaries. A bounded context is not ISO's environment-relevance meaning of context. Neither proves an architecture boundary. |
| Software Design | The name of a workshop format. Its outputs can inform architecture design or solution design; the format name does not establish their sufficiency. |
| Perspective / view | Qualify informal participant perspectives and board projections. Call a projection an architecture view only when its architectural concerns and governing conventions are explicit. |

Domain models and timelines support requirements elicitation. When handing off a
proposed obligation, state the need, conditions, constraints, source, and status;
do not relabel every event or command as a requirement. Preserve links to the
source model as project evidence links.

Checking a model's notation and internal consistency is a model check. Reviewing
its correspondence to domain evidence and intended use can support model
validation. Neither activity by itself verifies an implemented system or validates
a derived requirements set. Name the object and reference in the report.
