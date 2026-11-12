# Quality attribute terminology mappings

Apply the [shared vocabulary](../terminology.md). The six-part scenario format,
tactics, and QAW terminology are method vocabulary, not additional ISO definitions.

| Method term | Meaning and mapping |
| --- | --- |
| Quality attribute | A system property such as availability or modifiability. It can be an attribute in the shared vocabulary, but a category label alone is neither a requirement nor an acceptance criterion. |
| Quality concern / goal | What matters to a stakeholder / a desired outcome. Refine into explicit candidate requirements without inventing or implying approval of targets. |
| Quality attribute scenario | A structured way to express stimulus, conditions, affected entity, response, and measure. It can express a candidate requirement; record associated constraints, source, scope, and approval status. |
| Environment (scenario field) | Conditions under which the stimulus occurs, including internal state and load. This is not limited to the external environment in the architecture vocabulary. Keep the method field name with this qualifier. |
| Artifact (scenario field) | The affected system, element, data, interface, or work product. This field is not limited to documents or architecture descriptions. |
| Architectural driver | A method grouping of influential goals, requirements, constraints, and concerns, not a synonym for requirement. Retain each driver's kind. |
| Tactic | A candidate design decision intended to affect a response. Its scope determines whether it informs architecture design or solution design; it is not automatically an imposed constraint. |
| Trade-off point | A property or decision affecting multiple quality attributes. Identifying it is analysis; a trade-off decision additionally requires comparing alternatives and recording the choice and rationale. |

Do not use “non-functional” as a precise complement of functionality. Identify
required behavior, performance, quality properties, and imposed restrictions
explicitly. Security and availability scenarios can include several of these.

QAW can precede architecture-design work; it does not require an existing
architecture description. An existing entity can have architecture even when
no description is available. Refined or prioritized scenarios do not establish
that its architecture satisfies them.

Separate requirements verification (scenario well-formedness), requirements
validation (stakeholder intent), system verification (specified scenario criteria),
and intended-use validation. A usability study or benchmark can support different
claims; identify the object, reference, and evidence rather than classifying the
activity solely by its name. Stakeholder acceptance is a separate decision status.
