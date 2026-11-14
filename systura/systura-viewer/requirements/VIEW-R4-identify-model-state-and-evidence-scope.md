# VIEW-R4 Identify Model State and Evidence Scope

Revision: 1

## Subject

The provenance and coherence of displayed model data.

## Required outcome or constraint

Identify the repository, captured HEAD, selected committed or working state, and
complete or restricted scope. Distinguish pending definitions and pins from committed
ones; new uncommitted propositions have no committed reference.

Combine graph, definition, history, validation, and freshness results only when their
capture provenance is compatible. A shared HEAD alone does not prove that working
inputs agree. If coherence cannot be established, label separate observations, do not
claim a combined current result, and disable confirmation until a coherent review
context is obtained. Imported snapshots are not live repository state.

## Rationale/source

Trustworthy exploration and review refine VIEW-R1. CLI graph export omits freshness, so the viewer must not infer a coherent review context from graph data alone.

## Satisfaction criterion

- Load a snapshot and a live working model; each shows its origin and scope.
- Change working inputs between graph and report reads; the viewer does not combine
  them into an apparently current verdict or permit a stale confirmation.
- A staged-only change is visible as pending even when working content matches HEAD.

These are proposed acceptance checks, not implementation or evaluation evidence.

## Relationships

- Refines: [VIEW-R1 — Explore and Review Systura Models](VIEW-R1-explore-and-review-systura-models.md)
