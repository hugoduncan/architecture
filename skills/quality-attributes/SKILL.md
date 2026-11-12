---
name: quality-attributes
description: Apply quality attribute analysis to a new or existing system using Software Architecture in Practice and Quality Attribute Workshops (QAWs). Use to discover architecture drivers, turn vague quality goals into measurable scenarios, facilitate or prepare a QAW, prioritize requirements, compare architectural tactics and trade-offs, and define verification evidence.
---

# Apply quality attribute analysis to a system

Read [shared terminology](../terminology.md) for ISO-aligned vocabulary and
[method mappings](terminology.md) for terms specific to this skill.

## Purpose

Turn quality goals into concrete scenarios that guide architecture decisions and
verification. Start with stakeholder outcomes, not a list of preferred technologies.
A label such as “fast,” “secure,” or “maintainable” is not a testable requirement.

Use Bass, Clements, and Kazman (2021) for quality attribute scenarios, tactics, and
architecture reasoning. Use Barbacci et al. (2003) for the Quality Attribute
Workshop (QAW). Read [method.md](method.md) for concepts and checks,
[templates.md](templates.md) for records and an example, and
[sources.md](sources.md) for attribution and evidence limits.

## Establish scope

1. Identify the system-of-interest, its boundary, life cycle stage, business or
   mission goals, and analysis question. Include relevant people and external dependencies.
2. Separate required behavior, current behavior, and candidate designs. Record
   constraints, available architecture information, and sources. Code and tests
   show implementation evidence; they do not establish stakeholder priorities.
3. Identify stakeholders who use, operate, develop, secure, fund, or regulate the
   system. Record missing perspectives and decision owners.
4. Choose a mode:
   - **Facilitated QAW:** stakeholders discover, prioritize, and refine scenarios.
     A detailed architecture description is not required.
   - **AI-assisted preparation:** derive candidate scenarios from available
     evidence. Label the result an unvalidated draft, not a completed workshop.
   - **Architecture follow-through:** use agreed scenarios to compare an existing
     or proposed architecture. Keep this separate from QAW results.
5. Ask focused questions when missing facts change scope or a major decision.
   Otherwise record assumptions and open questions. Use the requested output
   location, or return the analysis in the response. Do not create tasks, change
   code, install tools, or run costly experiments unless requested.

## Discover scenarios through QAW

Use these eight steps in a facilitated workshop. In preparation mode, keep the
same structure but mark absent stakeholder input and do not invent participation.

### 1. Present QAW and introduce participants

Explain the purpose, scenario format, session scope, and expected outputs.
Record participants and roles. Establish how decisions and disagreements will
be recorded.

### 2. Present business or mission goals

Ask the responsible stakeholders to explain the system's purpose, success
criteria, business pressures, and constraints. Give each driver an ID and source.
Do not silently convert a business preference into a mandatory threshold.

### 3. Present architectural plans

Describe the known system context, technical constraints, existing systems,
and any proposed architecture. Separate committed constraints from design options.
If architecture-design information or a description is unavailable, record the gap;
do not infer that the entity has no architecture.

### 4. Identify architectural drivers

Summarize the main business goals, requirements, constraints, and quality concerns.
Check the summary with participants before scenario generation. Preserve conflicts.
Use attribute categories as prompts, not as a mandatory coverage checklist.

### 5. Brainstorm scenarios

Invite contributions in round-robin form so each perspective can contribute.
Capture a concrete stimulus, environment, and desired response for each initial
scenario. Include normal operation, failures, attacks, deployment, and change
where relevant. Link scenarios to drivers. Keep solution suggestions separate.

### 6. Consolidate scenarios

Merge duplicates only with contributor agreement and only when their meanings
match. Preserve original IDs and sources. Similar attribute labels do not make
scenarios equivalent; different loads, failure scopes, or targets can matter.

### 7. Prioritize scenarios

Agree on a voting rule, apply it with participants, and record votes, ranks, ties,
and rationale. Preserve required legal or safety obligations regardless of votes.
Without participants, propose a ranking for review; do not fabricate votes or
consensus. Keep stakeholder importance separate from technical difficulty.

### 8. Refine the highest-priority scenarios

Work with scenario owners to fill all six fields in [method.md](method.md).
Record the business rationale, questions, assumptions, and measurable criteria.
Mark unrefined scenarios explicitly. Do not invent thresholds to make records
look complete. Assign unresolved targets to decision owners.

## Follow through into architecture

For the selected scenarios, when requested:

1. Trace each scenario to affected boundaries, responsibilities, dependencies,
   and existing evidence. State where analysis cannot yet be performed.
2. Compare candidate tactics or approaches, including the current design where
   available. Explain the causal mechanism, assumptions, costs, and effects on
   other scenarios. Do not choose a pattern solely from an attribute label.
3. Identify risks, sensitivity points, and trade-off points as defined in
   [method.md](method.md). Separate hypotheses from measured results.
4. Check scenario well-formedness (requirements verification) and fit to stakeholder
   intent (requirements validation). Plan system verification against specified
   scenario criteria: method, workload or change case, conditions, metric, acceptance
   rule, evidence location, and owner. Keep intended-use validation evidence separate.
5. Ask decision owners to accept priorities, targets, and trade-offs. Record
   actual decisions; unanswered proposals remain proposals.

## Report and completion rule

Return scope, sources, participant coverage, drivers, scenario records, ranking
method and results, unresolved questions, and owners. For architecture work, add
option comparisons, risks, trade-offs, decisions, and verification plans.

Use stable IDs and links from drivers to scenarios to decisions and checks.
Split documents by logical section if they exceed 1,000 words.

Call AI-only or materially unresolved work a **draft**. State which scenarios were
refined, reviewed, or tested and which were not. A QAW produces prioritized,
refined scenarios, not proof that an architecture satisfies them. Architecture
follow-through here is not a full ATAM evaluation. End with the most important
remaining decision and its effect.
