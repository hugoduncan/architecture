---
name: problem-frames
description: Apply Michael Jackson's Problem Frames to a new or existing system. Use to define the machine and its environment, identify domains and shared phenomena, separate requirements from specifications, match problem frames, decompose a complex problem, and examine correctness and composition concerns before choosing solutions.
---

# Apply Problem Frames to a system

Read [shared terminology](../terminology.md) for ISO-aligned vocabulary and
[method mappings](terminology.md) for terms specific to this skill.

## Purpose

Identify the structure of a software problem before choosing its solution. Start
with the world in which the software must produce an effect, not with services,
classes, APIs, or a preferred architecture.

Use Michael Jackson's *Problem Frames: Analysing and Structuring Software
Development Problems* (2001) as the method reference. Read [method.md](method.md)
for concepts and the five basic frames. Use [templates.md](templates.md) for
records and an example. Read [sources.md](sources.md) for attribution and limits.
The records and workflow are practical adaptations, not official book notation.

## Inputs and scope

1. Identify the system-of-interest, stakeholder purpose, life cycle stage, and
   analysis question.
   State whether the analysis describes current or desired behavior.
2. Read the request and relevant domain documents, contracts, incidents, tests,
   and code. Record sources. Code shows implementation behavior, not necessarily
   the required effect in the world.
3. Identify the **machine**: the software to build or change. State what is outside
   that boundary. External software can be part of the problem world.
4. Ask focused questions when missing facts change the boundary or required
   outcome. Otherwise proceed with labeled assumptions and open questions.
5. Use the requested output location, or return the analysis in the response.
   Follow project document rules. Do not create tasks, modify code, or install
   modeling tools unless requested.

## Workflow

### 1. Draw the context

List the relevant people, devices, physical processes, external systems, and
information artifacts as domains. Give each a stable ID. Mark domains as given
or designed where this distinction matters. A designed domain is not necessarily
part of the machine.

Record each domain's relevant causal, lexical, or biddable properties. Explain
uncertain classifications. Do not model every noun: include a domain when it
helps explain the required effect, available observations, or available control.

Connect domains that share phenomena. For each event, state, command, or value,
record its meaning, controlling domain, and the domains that observe or take part
in it. Separate a physical condition from a sensor report about that condition.
Include relevant phenomena that the machine cannot observe.

### 2. State requirements in the problem world

Give each requirement an ID, source, and desired condition or relationship in the
world. Identify the domains it references and those whose behavior or properties
it constrains. A reference supplies information; it does not itself impose a duty.

Record domain facts and assumptions separately. Define units, deadlines, identity,
and failure scope where relevant. Mark proposed targets as proposals. Do not
replace a world requirement with an interface command or a feature list.

### 3. Decompose and match frames

Separate concerns into subproblems, each with a requirement, relevant domains,
shared phenomena, and a machine role. Try the five basic frames in
[method.md](method.md). For each candidate, map the frame roles to actual domains
and explain why it fits. Record mismatches and competing interpretations.

A complex system can contain several frames, including several views of the same
domain. Do not force a match. Keep an unmatched subproblem explicit when no basic
frame fits. Subproblem machines express responsibilities, not final deployment
units or classes.

### 4. Examine the frame concerns

For each subproblem, explain how behavior at the machine interface could produce
the required world effect under the domain assumptions. State the candidate
specification only in terms available at that interface; do not design internals.

Check observation accuracy, control limits, timing, initialization, failures,
human discretion, and data meaning as applicable. Look for a concrete trace in
which the machine meets its specification but the world requirement fails.
Treat such a trace as a gap in the argument, not automatically as a coding defect.

Record each gap, its affected requirement, evidence needed, possible responses,
and decision owner. Do not silently weaken a requirement or assume a domain
property to make the argument work.

### 5. Check composition

Recombine the subproblems. Find shared domains and phenomena, competing control,
ordering dependencies, inconsistent assumptions, and interference. Examine startup,
shutdown, mode changes, and failures across subproblem boundaries where relevant.

Explain why local specifications can hold together and satisfy the combined
requirements. Record unresolved conflicts and any required coordination as
obligations. A set of plausible frame matches is not a complete system argument.
Do not infer one service per frame.

### 6. Check the model, validate requirements, and report

Walk through normal, boundary, and failure scenarios. Check requirements against
stakeholder intent (requirements validation), and model claims against domain
evidence with experts when available. Record who reviewed what; an AI-only analysis is a draft,
not stakeholder agreement.

Return:

- Scope, machine boundary, sources, glossary, and evidence limits.
- Context model, domain properties, and shared-phenomena records.
- World requirements with Problem Frames reference and constraint links.
- Subproblems, frame matches, mismatches, and interface specifications.
- Correctness arguments, counterexamples, and composition concerns.
- Checks performed, checks still needed, and prioritized questions with owners.

Use linked records as the authoritative model. Diagrams are optional and must
agree with those records. Define their notation. Split documents by logical
section if they exceed 1,000 words.

## Completion rule

Call the analysis a **draft** while material requirements, domain assumptions,
frame concerns, or composition obligations remain unresolved. Separate an informal
argument from a formal proof, and proposed tests from tests actually run. Never
claim completeness or approval without evidence. End with the most important
remaining decision and its effect on the problem boundary or requirements.
