# Concepts and analysis checks

## Quality attribute scenarios

A quality attribute describes a property of the system, such as availability,
performance, security, or modifiability. Its name alone does not specify the
required behavior. Use a concrete scenario with six parts:

| Part | Question | Check |
| --- | --- | --- |
| Source of stimulus | Who or what causes the event? | Identify the actor or originating system; do not confuse it with the event. |
| Stimulus | What occurs? | State a request, fault, attack, change request, or other event. |
| Environment | Under what conditions does it occur? | Define operating mode, load, system state, and relevant constraints. |
| Artifact | What is affected? | Name the system, component, data, interface, or development artifact. |
| Response | What must happen? | Describe observable behavior, including rejection or recovery where needed. |
| Response measure | How will success be judged? | State a metric, unit, bound, and measurement conditions. |

General scenarios describe a class of situations. Concrete scenarios bind the
parts to a particular system. Initial QAW scenarios can be brief; refine the
selected ones into all six parts before using them as acceptance criteria.

Measures need not be runtime timings. Examples include engineer-hours for a
specified change, number of affected modules, recovery time, lost records, and
user task completion rate. Define what counts and how it will be observed.
“Easy to change” and “zero security risk” are not sufficient measures.

## Discovery prompts

Use only the prompts relevant to the system. This list is not exhaustive and is
not a claim that each attribute needs equal priority.

| Concern | Questions to ask |
| --- | --- |
| Performance | Which workload, arrival rate, concurrency, payload, percentile, throughput, and resource limits matter? |
| Availability | Which faults must be tolerated? How are detection, recovery time, degraded service, and data loss bounded? |
| Security | Which assets, threat actors, privileges, attacks, detection, and audit outcomes matter? |
| Modifiability | Who makes which change? Under what tools and constraints? What effort, scope, and regression limits apply? |
| Testability | What must be controlled or observed? What effort and fault-detection criteria apply? |
| Usability | Which users perform which tasks? What completion time, error rate, recovery, or accessibility criteria apply? |
| Interoperability | Which systems exchange which information? What semantic, protocol, and failure-handling obligations apply? |
| Deployability | Which release or configuration change occurs? What interruption, rollback, and recovery limits apply? |
| Safety | Which hazards and operating conditions matter? Which specialist review and assurance obligations remain? |

Check interactions across life cycle stages and system boundaries. A fast isolated
component does not establish acceptable end-to-end latency. A passing attack test
does not establish security against every attack. Scenario analysis does not
replace a required safety or regulatory assessment.

## Prioritization

Stakeholder importance expresses value or harm. Technical difficulty expresses
implementation or analysis uncertainty. Record them separately with rationale.
An optional utility tree can group quality concerns, refinements, and scenarios;
it is not required by the eight-step QAW process. Do not substitute a numeric
score for an unresolved stakeholder conflict.

Record the actual voting rule. If using a modified workshop process, name the
adaptation. Keep low-ranked scenarios and dissent visible; prioritization selects
where to spend effort, not which obligations cease to exist.

## Tactics and trade-offs

A **tactic** is a design decision intended to influence a quality attribute
response. A pattern can combine several tactics and can introduce costs or
constraints. Neither is evidence of satisfaction by itself.

For each candidate, explain:

- Which scenario response it changes and by what mechanism.
- The assumptions on which that mechanism depends.
- Which boundaries, resources, or responsibilities change.
- Benefits, costs, failure modes, and effects on other scenarios.
- Evidence available and the next check that could disprove the claim.

For example, replication can improve service continuity but can add consistency,
latency, and operating costs. Caching can reduce some response times while adding
freshness and invalidation obligations. These are possibilities, not universal
recommendations.

An architectural **risk** is a decision or gap that could prevent a scenario
from being met. A **sensitivity point** is a property or decision whose variation
has a significant effect on a quality response. A **trade-off point** affects
more than one quality attribute. Explain each effect; do not label every decision
a trade-off without identifying the affected scenarios.

## Verification, validation, and evidence

Name the object and reference: scenario well-formedness, stakeholder intent,
specified system criteria, or intended use. Do not treat verification against a
latency target as validation of user needs. Match the check to the claim: analysis,
simulation, prototype, benchmark, fault injection, security assessment, usability study, or controlled change
exercise. Record prerequisites and limits. Do not run disruptive tests against
production without explicit authorization.

For runtime measurements, define versions, hardware, data, load generation,
measurement boundary, warm-up, duration, repetitions, and aggregation as relevant.
For change scenarios, define the change, starting code, engineer assumptions,
tools, completion criteria, and effort accounting.

Keep separate statuses for requirement approval and verification. An accepted
target can be untested. A measured result can meet a proposed target that no
stakeholder has accepted. Link actual results to the scenario version and tested
configuration; do not generalize beyond the evidence.
