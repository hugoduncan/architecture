# VIEW-R10 Prioritize Findings Without Hiding Their Meaning

Revision: 1

## Subject

Visual emphasis and disclosure during exploration and review.

## Required outcome or constraint

Prioritize blocking failures, pending evidence, and the active review action in their
workflow context. Keep normal navigation and supporting detail available without
competing equally with the current task. Do not encode severity solely through layout,
color, icon, or position; supply explicit status and reason text.

Show summaries with access to the underlying findings and definitions. Keep filter
scope and omitted findings visible. A high-priority presentation must not change
freshness, authority, review outcome, or action eligibility.

## Rationale/source

The semantic-UI skill separates priority from representation. This refines VIEW-R1 by directing attention without turning styling into domain truth.

## Satisfaction criterion

- A blocked confirmation states its reason and leads to the relevant evidence.
- A summary count can be traced to individual findings, including hidden-by-filter counts.
- Remove color cues or change layout; status, provenance, and action consequences
  remain understandable.

These are proposed acceptance checks, not implementation or evaluation evidence.

## Relationships

- Refines: [VIEW-R1 — Explore and Review Systura Models](VIEW-R1-explore-and-review-systura-models.md)
