# VIEW-R9 Adapt Representation to Semantic Context

Revision: 1

## Subject

The viewer’s use of intent and context to select representations.

## Required outcome or constraint

Use a small explicit vocabulary for intent, priority, and context. Initial intents
are overview, list-item, detail, and review; context includes available space,
interaction mode, capabilities, loading state, and review step.

A containing view supplies defaults; nested views may override them explicitly.
Define and document precedence and fallback behavior. The proposition or relationship
view selects an appropriate representation without changing its identity or meaning.
Keep representation selection separate from visual emphasis. Do not require callers
to select combinations of cosmetic variants for each entity.

Use only context needed by actual workflows. Keep simple direct inputs where a
context mechanism adds no value. An unsupported context must have a safe fallback
and an inspectable diagnostic, not an unexplained blank view.

## Rationale/source

The requested semantic-UI skill supplies set-high/act-low composition, stable domain interfaces, separate representation and emphasis, and a bounded vocabulary. These constraints refine VIEW-R1 without selecting a UI framework or context-store implementation.

## Satisfaction criterion

- Present the same proposition as an overview item, list item, detail, and review
  subject with unchanged identity and consistent state.
- Override intent in a nested detail region without changing sibling views.
- Change priority without changing relationship meaning or action eligibility.
- Exercise unsupported context and inspect its fallback and diagnostic.

These are proposed acceptance checks, not implementation or evaluation evidence.

## Relationships

- Refines: [VIEW-R1 — Explore and Review Systura Models](VIEW-R1-explore-and-review-systura-models.md)
