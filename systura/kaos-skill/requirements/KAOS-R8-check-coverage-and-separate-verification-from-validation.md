# KAOS-R8 Check Coverage and Separate Verification from Validation

## Status and allocation

Draft interpretation of the current skill; not stakeholder-approved. KAOS requirement; software leaf assigned to A1.

## Subject

A1, the assistant executing the skill.

## Required outcome or constraint

Before reporting, check orphan goals, undefined terms, hidden dependencies, alternatives, circular refinements, unassigned leaves, missing operations, and verification links. Link software leaves to normal, boundary, and relevant failure checks. Distinguish requirements verification from stakeholder-intent validation and implementation evidence. Report actual results separately from proposed checks; report missing owner review of expectations.

## Rationale/source

[KAOS skill](../../../skills/kaos/SKILL.md), Verify requirements, validate intent, and report; [KAOS method](../../../skills/kaos/method.md), Review gate.

## Satisfaction criterion

Inspect forward and reverse trace coverage. A model with a missing operation or unconfirmed expectation must expose that gap. A structural check or test result must not be reported as stakeholder approval or proof of all temporal properties.

## Relationships

- Affects: [KAOS-Q2 — Traceability and Refinement Quality](../qualities/KAOS-Q2-traceability-and-refinement-quality.md)
