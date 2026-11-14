# CLI-R8 Retrieve Selected Propositions and Their Neighbors

Revision: 1

## Subject

Proposition selection and declared relationship discovery.

## Required outcome or constraint

Given a proposition ID or a literal title search, return matching indexed records
with ID, entity, type, title, revision, lifecycle, and definition location. Permit
retrieval of a selected definition and its explicit incoming/outgoing relationships,
including relation kind and target pin when present. Include isolated and retired
records. Do not infer semantic matches, backlinks, or undeclared edges.

## Rationale/source

Concrete selection and adjacency retrieval make relevant model information accessible without exhaustive caller scans.
The user requested a small lower-level set for the CLI goals. This is a product
obligation, not a task-012 allocation or a claim of current tool support.

## Satisfaction criterion

- Locate active, retired, and isolated records by ID; distinguish no search matches
  from an invalid/unavailable catalog.
- Retrieve a chosen definition and both directions of declared adjacency, preserving
  distinct relation kinds and missing pins without caller-side Markdown parsing.

These are proposed checks, not recorded implementation evidence or complete coverage
of the parent goal.

## Relationships

- Refines: [CLI-R2 — Make Relevant Model Information Accessible](CLI-R2-make-relevant-model-information-accessible.md)
