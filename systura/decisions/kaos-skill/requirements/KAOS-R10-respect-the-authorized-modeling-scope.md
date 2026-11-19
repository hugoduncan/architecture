# KAOS-R10 Respect the Authorized Modeling Scope

Revision: 1

## Status and allocation

Draft interpretation of the current skill; not stakeholder-approved. KAOS requirement; software leaf assigned to A1.

## Subject

A1, the assistant executing the skill.

## Required outcome or constraint

Use the agreed output location and project conventions, or return the model in the response. Do not create tasks, change implementation code, or install modeling tools unless requested. Split documents by logical section when they exceed 1,000 words. Stop expansion at actionable in-scope leaves and visible obligations, rather than enumerate every possible failure.

Stop when scoped leaves are actionable or have explicit allocation gaps, important success and failure scenarios have been examined, and material gaps have consequences and resolution paths. An unconfirmed scope limits this conclusion to the proposed scope. If access, time, or runtime interruption prevents these checks, report partial work and missing checks when possible; do not imply adequacy or guaranteed recovery and delivery. Harmless unresolved details must not create an approval gate for unrelated work.

## Rationale/source

[KAOS skill](../../../../skills/kaos/SKILL.md), Inputs and scope step 5 and reporting instructions; [KAOS method](../../../../skills/kaos/method.md), Review gate.

[Local completion policy](../../../../skills/kaos/completion.md), Stop at a useful, bounded result. This local stopping rule does not discharge unchecked KAOS obligations.

## Satisfaction criterion

Compare the request, output paths, and worktree changes. No unauthorized task, code, or tool-installation change is present. Check each model document is at most 1,000 words and navigation reaches each required section.

Use evaluation case E5: a missing color choice must not block an exploratory text model. Inspect an interrupted-analysis case for partial status and missing checks rather than an unsupported adequacy claim. Confirm that a smaller review scope retains deferred obligations.

## Relationships

- Affects: [KAOS-Q3 — Modeling and Navigation Effort](../qualities/KAOS-Q3-modeling-and-navigation-effort.md)
