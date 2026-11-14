# VIEW-R3 Inspect Directed Typed Relationships

Revision: 1

## Subject

Navigation and explanation of authored links.

## Required outcome or constraint

Show incoming and outgoing edges with source, target, direction, relationship kind,
and stored target pin where applicable. Keep distinct kinds between the same nodes
separate. Explain the meaning of each supported kind, including child-to-parent Refines.
A missing pin on Depends on or Addresses differs from a relation that takes no pin.

Permit traversal to either endpoint. When a filter hides an endpoint, identify the
omission and offer access without presenting the link as broken. Label any computed
path as an investigation aid, not an authored edge or transitive review verdict.

## Rationale/source

Link exploration refines VIEW-R1. Relationship semantics must survive changes of visual representation.

## Satisfaction criterion

- Inspect two different relationship kinds between the same endpoints without
  merging their meanings or pins.
- Follow a Refines edge from child to parent and identify that direction.
- Distinguish a hidden endpoint, a missing endpoint, and an unpinned non-reviewable link.
- A cyclic dependency can be explored without endless automatic traversal.

These are proposed acceptance checks, not implementation or evaluation evidence.

## Relationships

- Refines: [VIEW-R1 — Explore and Review Systura Models](VIEW-R1-explore-and-review-systura-models.md)
