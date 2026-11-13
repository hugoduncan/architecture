---
name: event-storming
description: Apply EventStorming to a new or existing system. Use to explore a business domain, map events and workflows with domain experts, expose conflicts and unknowns, or examine commands, policies, responsibilities, and candidate domain boundaries through Big Picture, Process Modelling, or Software Design sessions.
---

# Apply EventStorming to a system

Read [shared terminology](../terminology.md) for ISO-aligned vocabulary and
[method mappings](terminology.md) for terms specific to this skill.

## Purpose

Build shared understanding through a visible model of domain events. Treat the
system as people, rules, software, and external systems. The main result is
collective learning, not a finished diagram or a complete architecture description.

Read [method.md](method.md) for notation and modeling checks. Use
[templates.md](templates.md) for records and an example. Read
[sources.md](sources.md) for the Brandolini reference and source limits.

For a local visual board, open [viewer/index.html](viewer/index.html) in a browser;
see [viewer usage](viewer/README.md). It supports typed notes, lanes, explicit
relationships, inspection, filtering, and JSON import/export without a server.
When a viewer-compatible artifact is requested, use the
[JSON format](viewer/data-format.md) alongside the report. The viewer does not
replace domain review or infer causality from layout.

## Start with scope

1. Identify the system-of-interest, business question, start and end points, and exclusions.
   Separate current behavior from proposed behavior. Do not mix them on one
   timeline without explicit labels.
2. Identify people who perform, own, support, or depend on the work. Include
   different perspectives, not only software developers. Record missing voices.
3. Choose a format:
   - **Big Picture:** explore the wider business flow, problems, opportunities,
     and possible boundaries. Start with events; avoid detailed software design.
   - **Process Modelling:** examine a selected end-to-end scenario, decisions,
     handoffs, information needs, and exceptions.
   - **Software Design:** examine a selected process through commands, policies,
     consistency rules, and candidate aggregates. Do not apply this detail to
     the whole business by default.
4. Read relevant domain documents, incidents, tests, and code. Record sources.
   Code is evidence of implementation, not proof of business intent.
5. Agree on a shared physical or digital workspace, notation, and output location.
   If no location is given, return the model in the response. Do not create tasks,
   change code, or install tools unless requested.

## Facilitate the exploration

### 1. Gather events

Invite participants to contribute domain events independently and in parallel
before organizing them. Use one business fact per note, named in the past tense:
“Order submitted,” not “Submit order” or “Order service.” Capture different
accounts without forcing an early agreement. Do not start from database tables,
API endpoints, or a prescribed architecture.

For an AI-only analysis, extract candidate events from available evidence and
label inferences. Call this a draft for a workshop, not a collaborative workshop
or stakeholder consensus. Ask focused questions when missing facts change scope
or a major flow; otherwise retain explicit unknowns.

### 2. Build and challenge the timeline

Arrange events from earlier to later. Keep branches, parallel work, repeated
steps, and delayed outcomes visible. Time order alone does not establish cause.
Use lanes only when they help explain perspectives or flows.

Ask participants to tell concrete stories through the timeline. Resolve duplicate
terms only when their meanings match. Mark conflicts and unanswered questions as
hot spots; do not let one dispute stop exploration. Record alternative accounts
and who can resolve them. Examine major changes in the business flow as candidate
pivotal events, not automatic service boundaries.

### 3. Add detail for the selected format

In Big Picture, identify actors, external systems, pain points, opportunities,
and possible business-area boundaries where useful. Keep the broad flow legible.

In Process Modelling, select a concrete scenario. Work backward from events to
commands and their actors. Add the information used to decide, policies that
react to events, and external dependencies. Explore rejection, cancellation,
timeouts, retries, and manual intervention where relevant. A command is a
request; success is not guaranteed.

In Software Design, examine the rules that accept or reject each command. Group
state and behavior only where a business invariant requires a consistency
boundary. Treat aggregates and bounded contexts as hypotheses. Use language,
ownership, rules, and change patterns to challenge them. Do not infer one service
per event, actor, aggregate, or lane.

### 4. Test the model through stories

Walk through a representative successful case and important alternatives. Ask:
Who acts? What do they know? What rule applies? What happens next? What if it does
not happen? Check handoffs, delays, competing actions, and external failures.
Distinguish observed behavior, stakeholder reports, proposals, and unknowns.

Invite domain experts to correct the model. Record actual review participants
and decisions. Do not claim approval from an unanswered question or an assigned
owner. Stop adding notation when it no longer helps answer the session question.

## Report and hand off

Return the scope and format, sources, participant coverage, glossary, timeline,
important branches, hot spots, and any detailed command/policy/boundary model.
Include agreed decisions, disputed interpretations, and prioritized next questions
with proposed owners and the evidence needed. Preserve links from summaries to
individual records. Use explicit type labels so color is never the only signal.

Call the model a **draft** while material facts or boundaries remain unvalidated.
State which stories were checked and which were only proposed. End with the most
important unresolved question and its effect. Do not claim that EventStorming
requires event sourcing, CQRS, microservices, or a particular implementation.
