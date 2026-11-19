# KAOS-R4 Model Objects and Agent Capabilities

Revision: 1

## Status and allocation

Draft interpretation of the current skill; not stakeholder-approved. KAOS requirement; software leaf assigned to A1.

## Subject

A1, the assistant executing the skill.

## Required outcome or constraint

Before assigning a leaf, define the objects, states, events, units, and time semantics it uses. For each candidate responsible agent, state software-boundary membership and what it can observe and control. Keep descriptive domain properties separate from goals and unverified assumptions.

## Rationale/source

[KAOS skill](../../../../skills/kaos/SKILL.md), Build the domain and agent models; [KAOS method](../../../../skills/kaos/method.md), Assignment and operationalization.

## Satisfaction criterion

Review each selected leaf for defined terms and available observations and controls. Use a case where an assistant cannot observe a provider event: record the capability gap rather than assert enforceability.
