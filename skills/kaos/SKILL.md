---
name: kaos
description: Apply Knowledge Acquisition in Automated Specification (KAOS) goal-oriented requirements engineering to a new or existing system. Use to elicit goals, refine requirements, assign agent responsibilities, model domain objects and operations, analyze obstacles and conflicts, or review requirement completeness and traceability.
---

# Apply KAOS to a system

Read [shared terminology](../terminology.md) for ISO-aligned vocabulary and
[method mappings](terminology.md) for terms specific to this skill.

## Purpose

Build a requirements model that connects stakeholder goals to responsibilities,
operations, and verification evidence. State the system-of-interest boundary,
including relevant human, device, and organizational elements; distinguish it
from the software boundary. Do not start with a feature list.

Read [method.md](method.md) for model semantics and analysis checks. Use
[templates.md](templates.md) for output records and a small example. Consult
[sources.md](sources.md) for the two requested references and source limits.
These files define a practical workflow, not a new formal KAOS notation.
Apply the [local completion policy](completion.md) to set the intended use, scope,
critical concerns, evidence needs, and decision owner. Mark missing agreement
explicitly; exploratory work need not wait for a separate approval exchange.

## Inputs and scope

1. Identify the system-of-interest, purpose, stakeholders, boundary, and life cycle.
   State what is inside the software boundary and what belongs to its environment.
2. Read the available request, domain documents, requirements, incidents, tests,
   and relevant code. Record paths or source links. Do not treat current code as
   the authority for stakeholder intent.
3. Ask focused questions when missing facts change the boundary, top-level goals,
   or responsibility assignments. Otherwise proceed with explicit assumptions.
4. Separate current behavior, desired behavior, domain facts, proposed decisions,
   and unknowns. Do not silently turn a proposal into an accepted requirement.
5. Agree on an output location, or return the model in the response. Use existing
   project document conventions. Do not create tasks, change code, or install
   modeling tools unless requested.

## Workflow

### 1. Elicit goals

Ask **why** for each requested feature or constraint to find its parent goal.
Ask **how** for each goal to find candidate refinements. Use stakeholder concerns,
normal scenarios, failure scenarios, regulations, and system boundaries as input.

Give each goal a stable ID, a source, and a statement about a desired condition
or behavior. Include functional goals and quality goals. Replace vague terms
such as “fast” with proposed measures, thresholds, and measurement conditions;
mark them unresolved until accepted. Retain competing stakeholder goals.

### 2. Build the domain and agent models

Define objects, relationships, states, events, units, and relevant time bounds.
Record domain properties separately from goals and environmental expectations.
Identify each software, human, device, or external-service agent. Record what
each agent can observe and control. Use these models to expose goals that no
agent can enforce.

### 3. Refine and allocate goals

Build explicit AND-refinement groups and OR alternatives. For each group, check
that the child goals and domain properties are sufficient for the parent,
consistent together, and not redundant. Do not represent an AND group as several
independent alternatives.

Refine until each leaf can be assigned to one responsible agent with suitable
capabilities. In KAOS, a software-agent leaf is a KAOS requirement; an
environment-agent leaf is a KAOS expectation. These are method classifications,
not universal requirement levels. Split joint responsibilities rather than
assigning an indivisible leaf to “everyone.” Record unresolved assignments as gaps.

### 4. Analyze obstacles and conflicts

For each important goal, ask what could prevent it, including false assumptions,
missing observations, timing faults, resource limits, human errors, and external
failures. Link each obstacle to the goal it obstructs and give a plausible witness.
Refine obstacles when needed to identify actionable causes.

Check for goals that cannot hold together under a feasible boundary condition.
Keep conflicts distinct from obstacles. Compare alternative resolutions by
stakeholder value, cost, risk, and effects on other goals. Do not silently weaken
a goal. Record the decision owner, selected resolution, and residual exposure.
Repeat refinement and allocation after each accepted change.

### 5. Operationalize requirements

For each software requirement, identify responsible operations, triggering
conditions, inputs, outputs, preconditions, postconditions, and state changes.
Separate domain behavior from conditions required to satisfy a goal. Check that
the assigned agent has the required observations and controls.

Link each requirement to acceptance scenarios or analysis obligations, including
normal behavior, boundaries, and relevant failures. Tests provide evidence;
they do not prove all temporal or environmental properties.

### 6. Verify requirements, validate intent, and report

Check requirements for well-formedness and consistency (requirements verification).
Check them against stakeholder intent (requirements validation), recording evidence
and missing stakeholder input. Walk through success and failure scenarios.
Review coverage in both directions: every operation must serve a goal, and every
selected leaf requirement must have an owner and a verification method. Review
environmental expectations with their owners; assignment alone is not agreement.

Apply the [reasoning challenges](reasoning-checks.md) to important refinements,
operations, and expectations. Record concrete arguments, counterexamples, and
unchecked obligations, not only trace links. These are informal ways to apply
KAOS obligations; review selection and reporting are local policy.

Return:

- Scope, sources, glossary, domain properties, and open assumptions.
- Goal graph with refinement groups, alternatives, and decision status.
- Objects, agents, responsibilities, operations, and trace links.
- Obstacles, conflicts, resolutions, and residual risks.
- Verification checks, their actual results, and unresolved obligations.
- Questions and decisions that need stakeholder approval.

Use tables or linked records as the canonical model. A diagram is optional and
must agree with the records. For a small system, one document is sufficient.
Split documents by logical section when they exceed 1,000 words.

## Completion rule

Call the result a **draft** while material goals, refinements, expectations,
assignments, or conflicts remain unresolved. Distinguish checks performed from
checks proposed. Never claim completeness, stakeholder approval, consistency,
or formal proof without the corresponding evidence. Use the local
[completion records](review-records.md) to separate delivery, requirements
verification, intent validation, and external agreement. State each material gap’s
blocked conclusion, permitted work, and resolution path. Apply the bounded stopping
rule in [completion.md](completion.md); end with the most important remaining decision.
