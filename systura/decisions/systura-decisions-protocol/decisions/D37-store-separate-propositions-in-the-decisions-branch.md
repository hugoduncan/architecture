# D37 Store Separate Propositions in the Decisions Branch

Revision: 1

## Subject

The retrieval unit and canonical location for Systura Decisions definitions.

## Alternatives

Keep definitions directly below the family root; use a separate top-level Decisions
store; use one definition per file under a protocol-specific family branch; combine
multiple propositions in each file.

## Chosen alternative

Use one UTF-8 Markdown definition per proposition at
`systura/decisions/<model>/<type>/<ID>-<title-slug>.md`, where type is `requirements`,
`decisions`, or `qualities`. Retired definitions live in an `archived/` directory
within that type directory. Each proposition has exactly one definition and one
matching active or archived type-index entry.

Model is one path component, not `.` or `..`. The slug is a readable label, not
identity; no exact title-to-slug conversion is required. Paths are repository-root
relative, must not escape the repository, and contain no spaces, parentheses, query
strings, or fragments. Use regular files, not symlinks. IDs are unique across all
Decisions models, types, and lifecycle states and must never be reassigned.

The directory determines model membership. Optional Model or legacy Entity
declarations must match that membership; a proposition's Subject remains distinct.
The Decisions protocol's own development model is `systura-decisions-protocol`.
Other model names do not change. Decisions records about Entities remain here;
this directory is not an Entities store.

Retained occurrences keep their original paths, model values, and exact content.
A move does not itself change proposition identity or allocate a material revision.
Any governing change or lifecycle transition still requires the selected revision
or replacement action. Moving links does not redirect their logical targets or
advance their pins.

## Rationale

The user selected a protocol-specific family branch and an explicit name for the
Decisions protocol model. Separate files preserve R2's selective retrieval while
making the governing storage protocol visible.

## Consequences

D2's location choice is replaced; its independent retrieval unit and path safety
rules remain. Tools and navigation require migration. Old and new exact states can
share a material revision when only location and navigation change. Incoming D2
relationships still name D2 and need explicit review; they do not automatically
follow this replacement. No measured maintenance or context savings are claimed.

## Relationships

- Replaces: [D2 — Use Separate File for each Proposition](archived/D2-use-separate-file-for-each-item.md)
- Related to: [D38 — Separate Protocol Paths Within the Systura Family](D38-separate-protocol-paths-within-the-systura-family.md)
- Addresses: [R2 — Sip Decision and Requirement Details](../requirements/R2-sip-proposition-details.md)
- Affects: [Q1 — LLM Context Usage](../qualities/Q1-llm-context-usage.md)
- Affects: [Q2 — Maintenance Cost](../qualities/Q2-maintenance-cost.md)
