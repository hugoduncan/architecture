# Goals G1–G6

All statements are analytical interpretations of intended behavior, not accepted
requirements or observed compliance. A1 is the assistant; A2 is the requester;
A3 is the domain/responsibility reviewer. Their capabilities and assumptions are
in [scope and domain](scope-and-domain.md). A2 owns scope and priority choices;
priorities are unresolved if goals conflict. “Before delivery” is an ordering
condition, not an elapsed-time promise.

## G1 — Provide a reviewable goal-oriented description

**Statement:** For each completed invocation in the agreed scope, the process
shall deliver a description connecting stakeholder goals to responsibilities,
operations, and verification obligations, with unresolved facts and decisions
visible. A draft is permitted; validated intent without evidence is not.

**Kind/allocation:** achievement scoped to completed invocations; composite process
goal, not a software leaf. **Source:** skill purpose and completion rule.
**Check:** walk a normal and a missing-input case; each selected leaf has a source,
owner, operation, and check or an explicit gap. The report's claims match evidence.
**Limit:** this does not guarantee every invocation terminates or is useful to humans.

## G2 — Establish scope and intended use

**Statement:** Before detailed refinement, A1 shall state purpose, stakeholders,
life cycle, system and software boundaries, intended use, scoped scenarios,
exclusions, critical concerns, required evidence, and decision owner. Distinguish
current from desired behavior. Ask when missing facts change a boundary, top-level
goal, or assignment; otherwise mark proposed assumptions and proceed. An unconfirmed
completion target is not agreement or an automatic block on exploratory work.

**Kind/allocation:** maintenance; software leaf assigned to A1. **Source:** skill
Inputs and scope; local completion policy. **Check:** a boundary-ambiguity case
must contain a focused question rather than silent allocation; a minor missing
detail must not block unrelated analysis. Record the completion target's status.

## G3 — Preserve provenance and claim status

**Statement:** For every goal and claimed domain fact, A1 shall record its source
or evidence gap. Keep observation, desired behavior, domain fact, proposed choice,
and unknown distinct. Current code alone cannot establish stakeholder intent;
source metadata cannot establish full-text verification or conformance.

**Kind/allocation:** maintenance/avoidance; software leaf assigned to A1.
**Source:** skill source rules and source limits. **Check:** sample each claim
class, including code-only intent and an unavailable paper; unsupported claims
remain qualified. A source link alone does not establish truth.

## G4 — Define objects and feasible responsibilities

**Statement:** Before allocating a leaf, A1 shall define its objects, states,
events, units, and time semantics. For each candidate agent, state boundary
membership, observations, and controls. Separate descriptive properties from goals
and unverified assumptions. Missing capability shall remain visible.

**Kind/allocation:** maintenance; software leaf assigned to A1. **Source:** skill
domain/agent modeling and method allocation rules. **Check:** a leaf requiring an
unobservable provider event cannot be reported enforceable by the assistant without
an observation mechanism or an explicit capability gap.

## G5 — Preserve refinement meaning and single-agent allocation

**Statement:** A1 shall give each goal a stable local ID, source, and desired-condition
statement. State AND groups and OR alternatives, selections, and sufficiency,
consistency, and minimality obligations with evidence status. Allocate selected
leaves to one capable agent or state the gap. Software leaves are requirements;
environment leaves are expectations. Assignment does not establish agreement.
Cross-cutting constraints and representation choices are not automatically refinements.

**Kind/allocation:** maintenance; software leaf assigned to A1. **Source:** skill
refinement workflow and method; practical reasoning checks. **Check:** review a
conjunctive group, alternatives, and joint responsibility. No AND child is selected
as an independently sufficient alternative. Each proof obligation is proved, argued,
counterexample found, or unchecked; vague quality targets remain unresolved.

## G6 — Examine obstacles and conditional conflicts

**Statement:** For each important goal, A1 shall examine plausible prevention
conditions, recording goal, witness or risk hypothesis, response, and residual risk.
For conflicting goals, state a feasible boundary condition and compare resolution
options. Record owner and decision status. Do not silently weaken goals. Revisit
refinement and allocation after an accepted change.

**Kind/allocation:** achievement before delivery; software leaf assigned to A1.
**Source:** skill obstacle/conflict workflow and method. **Check:** examine missing
evidence and deadline-versus-review cases. Detection alone must not be reported
as restored satisfaction; an unapproved priority must remain proposed.
