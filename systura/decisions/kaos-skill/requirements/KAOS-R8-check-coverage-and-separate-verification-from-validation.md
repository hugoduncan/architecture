# KAOS-R8 Check Coverage and Separate Verification from Validation

Revision: 1

## Status and allocation

Draft interpretation of the current skill; not stakeholder-approved. KAOS requirement; software leaf assigned to A1.

## Subject

A1, the assistant executing the skill.

## Required outcome or constraint

Before reporting, check orphan goals, undefined terms, hidden dependencies, alternatives, circular refinements, unassigned leaves, missing operations, and verification links. Link software leaves to normal, boundary, and relevant failure checks. Distinguish requirements verification from stakeholder-intent validation and implementation evidence. Report actual results separately from proposed checks; report missing owner review of expectations.

Challenge important refinements, operation contributions, and environmental dependencies with concrete scenarios. For refinements, seek child-satisfaction/parent-failure counterexamples, joint feasibility witnesses, and child-removal witnesses for minimality. For operations, explain observations, actions, effects, causal contribution, and external or scheduling assumptions; test whether correct execution can still fail the goal. Withhold environmental cooperation to identify what remains achievable. Record selection reasons, assumptions, evidence, analysis bounds, and deferred obligations. Prioritize top-level refinements, high-impact failures, uncertain capability, timing or progress, and disputed goals. Separate KAOS obligations from the local review procedure; a bounded search or complete trace links do not prove adequacy.

## Rationale/source

[KAOS skill](../../../../skills/kaos/SKILL.md), Verify requirements, validate intent, and report; [KAOS method](../../../../skills/kaos/method.md), Review gate.

[Reasoning checks](../../../../skills/kaos/reasoning-checks.md) and [local completion policy](../../../../skills/kaos/completion.md). The user requested practical checks with an explicit method/policy boundary.

## Satisfaction criterion

Inspect forward and reverse trace coverage. A model with a missing operation or unconfirmed expectation must expose that gap. A structural check or test result must not be reported as stakeholder approval or proof of all temporal properties.

Use evaluation cases E1–E4 in the [skill evaluation](../../../../skills/kaos/evaluation.md). Inspect concrete arguments, not just verdicts. Verify that a redundant child, a causal gap, AND/OR confusion, and an unagreed expectation remain visible. Record actual case execution separately from the existence of the case set.

## Relationships

- Affects: [KAOS-Q2 — Traceability and Refinement Quality](../qualities/KAOS-Q2-traceability-and-refinement-quality.md)
