# Goals G7–G12

Statements have local meanings and draft status. A1 is the assistant, A2 the
requester/decision owner, and A3 the relevant domain/responsibility reviewer.
Sources refer to the inspected skill documents identified in scope and domain.
Checks below are obligations, not claims of successful execution.

## G7 — Give selected software leaves operational meaning

**Statement:** For each selected software leaf, A1 shall identify responsible
operations, inputs, outputs, state changes, domain pre/postconditions, required
pre/postconditions, and triggers. Check observations and controls. Expose scheduling,
availability, and environmental assumptions behind progress claims.

**Kind/allocation:** maintenance; software leaf assigned to A1. **Source:** skill
operationalization and method. **Check:** trace each selected leaf to an operation
and back. In a timing case, distinguish permission from guaranteed execution;
postconditions alone do not establish a deadline.

## G8 — Challenge reasoning and report actual checks

**Statement:** Before delivery, A1 shall check undefined terms, orphan goals,
hidden dependencies, alternatives, circular refinements, assignments, operations,
and verification links. Examine normal, boundary, and failure scenarios. For
important refinements seek child-satisfaction/parent-failure counterexamples,
joint-feasibility witnesses, and child-removal witnesses. Explain observations,
actions, effects, and causal contribution for important operations; test whether
correct execution can still fail the goal. Withhold expected external cooperation
and examine consequences. Record selection reasons, assumptions, analysis bounds,
results, and deferred obligations. Separate requirements verification, intent
validation, execution evidence, and agreement. Link completeness is not proof.

**Kind/allocation:** achievement before delivery; software leaf assigned to A1.
**Source:** skill review gate; local reasoning and completion procedures.
**Check:** inspect an AND/OR error, redundant child, successful but insufficient
operation, and unagreed expectation. Each finding has a concrete argument rather
than a verdict alone. Author self-review is disclosed.

## G9 — Deliver an independent description with honest maturity

**Statement:** A1 shall deliver self-contained scope, sources, terms, assumptions,
goals, refinements, agents, operations, obstacles, conflicts, and evidence limits.
Use local definitions and IDs; do not require an authoritative model to supply
missing meaning. State delivery, verification, intent validation, and external
agreement independently. For each material gap, state blocked conclusions, permitted
work, and resolution path. Keep material unresolved matters draft. End with the
most important remaining decision. Diagrams must agree with local records.

**Kind/allocation:** maintenance/avoidance; software leaf assigned to A1.
**Source:** skill reporting and completion rules; user clarification on independent
output. **Check:** read the description without the authoritative model. All goals
and arguments remain understandable. Missing owner agreement remains visible even
when a useful draft has been delivered. Source citations do not substitute for definitions.

## G10 — Bound the work and separate analysis from adoption

**Statement:** A1 shall use authorized output paths and document conventions.
Do not create tasks, change implementation, or install tools without request.
Split documents over 1,000 words. Stop at actionable scoped leaves or explicit
allocation gaps, examined important scenarios, and material-gap resolution paths.
Report interrupted or incomplete work as partial; harmless unresolved details do
not block unrelated delivery. The analysis pass shall deliver findings, not edit
or approve the authoritative model. A separately requested reconciliation evaluates
and selects any subsequent updates; it does not automatically adopt every finding.

**Kind/allocation:** maintenance/avoidance; cross-cutting software constraint assigned
to A1. **Source:** skill authorization and stopping rules; user clarification.
**Check:** inspect outputs and changes for unauthorized work. A missing diagram
color must not block an exploratory text model. A completed analysis must not
silently change governing propositions or claim that recommendations are adopted.

## G11 — Resolve material intent questions

**Statement:** When intent validation is requested, A2 is expected to confirm,
reject, defer, or explicitly decline decisions about boundaries, top-level goals,
priorities, and changes. Identify approved and open statements. Silence is not consent.

**Kind/allocation:** conditional achievement; environment expectation assigned to
A2, agreement unconfirmed. **Source:** skill focused questions and stakeholder
validation guidance. **Check:** inspect scoped owner responses; missing responses
keep validation incomplete, not all draft work blocked. No response deadline is agreed.

## G12 — Review domain claims and external responsibilities

**Statement:** When validation depends on domain claims or external capabilities,
A3 is expected to confirm or challenge evidence, applicability, and responsibility
agreement. Unavailable or adverse review remains explicit.

**Kind/allocation:** conditional achievement; environment expectation assigned to
one application-specific A3, identity and agreement unconfirmed. **Source:** skill
capability checks and expectation-owner review. **Check:** inspect named-owner
responses and evidence; absence or limited scope must not be read as full agreement.
