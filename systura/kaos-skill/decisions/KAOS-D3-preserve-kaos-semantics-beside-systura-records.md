# KAOS-D3 Preserve KAOS Semantics Beside Systura Records

Revision: 1

## Status

Recorded current instruction or local representation choice, as stated below. No claim of stakeholder acceptance or assessed appropriateness.

## Subject

This model’s storage and semantic mapping.

## Alternatives

Use only a standalone KAOS report; force all KAOS constructs into Systura relationships; keep Systura propositions and separate linked KAOS tables.

## Chosen alternative

For this requested model, use Systura definitions and indexes under entity kaos-skill. Keep refinement groups, agents, operations, obstacles, and conflicts in supporting model documents. Use Related to only for discovery, not as refinement or obstruction semantics.

## Rationale

The user requested a Systura model using the KAOS skill. Systura has three proposition types and no native refinement-group relation. Keeping the native KAOS tables avoids false dependency meanings.

## Consequences

Systura requirements include a composite goal and environment expectations as explicitly classified records; not every requirement record is a KAOS software leaf. Qualities define evaluation, not achieved scores. Supporting model tables are not evidence attachments; changes need explicit semantic review because Systura does not version them as proposition endpoints. Cross-representation consistency requires checks.

## Baseline review status

Initial numbered baseline, not historical renumbering. Links are unassessed without
pins pending committed targets. See [review findings](../../baseline-adoption/INDEX.md).
No approval or current support is inferred, including for archived assertions.

## Relationships

- Addresses: [KAOS-R5 — Refine and Allocate Goals Explicitly](../requirements/KAOS-R5-refine-and-allocate-goals-explicitly.md)
- Addresses: [KAOS-R9 — Report Maturity and the Remaining Decision](../requirements/KAOS-R9-report-maturity-and-the-remaining-decision.md)
- Addresses: [KAOS-R10 — Respect the Authorized Modeling Scope](../requirements/KAOS-R10-respect-the-authorized-modeling-scope.md)
- Affects: [KAOS-Q3 — Modeling and Navigation Effort](../qualities/KAOS-Q3-modeling-and-navigation-effort.md)
