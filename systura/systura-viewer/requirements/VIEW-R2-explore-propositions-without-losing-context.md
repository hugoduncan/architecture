# VIEW-R2 Explore Propositions Without Losing Context

Revision: 1

## Subject

Finding and navigating propositions in a loaded model.

## Required outcome or constraint

Provide a graph overview, a searchable list, and a proposition detail view.
Search by ID and title; filter by entity, proposition type, and lifecycle.
Include isolated and retired propositions in the available model. Show active
filters, visible and total counts, and a way to restore the full scope.

Preserve selected logical identity across views and support return to the prior
selection. Detail exposes ID, title, entity, type, revision, lifecycle, location,
and the selected definition content. Do not treat retired as deleted or approved.

## Rationale/source

Exploration refines VIEW-R1. The semantic-UI skill separates overview, list-item, and detail intent while preserving the domain identity.

## Satisfaction criterion

- Find an isolated proposition by ID and title, inspect it, and return to the
  prior selection after following a link.
- Select one proposition in each view; its identity and state agree in all views.
- Filter out retired records, observe the omitted count, then restore them.

These are proposed acceptance checks, not implementation or evaluation evidence.

## Relationships

- Refines: [VIEW-R1 — Explore and Review Systura Models](VIEW-R1-explore-and-review-systura-models.md)
