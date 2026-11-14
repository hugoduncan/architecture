# CLI-R9 Retrieve Revision History Without Guessing Exact Content

Revision: 1

## Subject

Material revision lookup and exact historical state selection.

## Required outcome or constraint

Resolve an ID/revision reference to its retained occurrences with Git provenance,
historical metadata, and available content. When several exact states share a material
revision, expose them rather than arbitrarily selecting one. Accept an explicit full
commit selector for exact retrieval, validate the ID/revision there, and derive its
path from that historical state. Do not substitute current content for missing history.

## Rationale/source

Historical occurrences and explicit exact selection refine the historical-context part of information access.
The user requested a small lower-level set for the CLI goals. This is a product
obligation, not a task-012 allocation or a claim of current tool support.

## Satisfaction criterion

- Retrieve both states after a non-material pin edit retains the source revision;
  an exact commit selects the corresponding old or new basis.
- Retrieve a historical definition after a move. Reject absent revisions, unavailable
  commits, and ID/revision mismatches explicitly; ancestry-only rewriting does not
  itself change the numbered identity.

These are proposed checks, not recorded implementation evidence or complete coverage
of the parent goal.

## Relationships

- Refines: [CLI-R2 — Make Relevant Model Information Accessible](CLI-R2-make-relevant-model-information-accessible.md)
