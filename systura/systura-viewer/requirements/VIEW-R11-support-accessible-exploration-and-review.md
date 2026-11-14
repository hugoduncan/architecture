# VIEW-R11 Support Accessible Exploration and Review

Revision: 1

## Subject

Use across interaction modes and available display space.

## Required outcome or constraint

Make search, filters, relationship traversal, definition inspection, comparison,
preview, confirmation, and cancellation operable by keyboard with visible focus.
Provide meaningful accessible names, structure, and status announcements.
Offer a non-spatial list/detail route with equivalent model and review information;
graph position, hover, and dragging must not be the only ways to reach content.

Adapt layout to available space while preserving selected identity, provenance,
review question, old/new pin values, and confirmation controls. Layout changes
must not reset a judgment silently or trigger publication.

## Rationale/source

Context-driven adaptability from the semantic-UI skill refines VIEW-R1. Exploration and consequential review must not depend on one device or spatial graph interaction.

## Satisfaction criterion

- Complete the exploration and no-change review flow using keyboard-only input
  and, separately, a screen reader through the non-spatial route.
- At a narrow viewport, inspect both endpoint definitions and old/new pins before apply.
- Resize during review; preserve selection and evidence or explicitly invalidate
  the review, without publishing or losing the reason for invalidation.

These are proposed acceptance checks, not implementation or evaluation evidence.

## Relationships

- Refines: [VIEW-R1 — Explore and Review Systura Models](VIEW-R1-explore-and-review-systura-models.md)
