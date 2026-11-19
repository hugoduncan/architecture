# D36 Store Decision Indexes in the Family Decisions Branch

Revision: 1

## Subject

Serialization and canonical locations of Systura Decisions proposition indexes.

## Alternatives

Keep the existing family-root TSV indexes; move TSV indexes into the Decisions
branch; change serialization to CSV, EDN, JSON, or YAML.

## Chosen alternative

Use headerless TSV with literal tabs separating four columns in order: ID, model,
title, and repository-root-relative definition path. Fields contain no tabs or
newlines. Maintain `systura/decisions/<type>-index.tsv` for each type in use:
`requirements`, `decisions`, and `qualities`. Archived indexes live under
`systura/decisions/archived/`. Preserve existing empty indexes as empty files.

Each proposition has exactly one entry, active or archived, matching its definition's
ID, model, title, and path. IDs remain unique across all Decisions models, types,
and lifecycle states. Indexes are derived from authoritative definitions, not a
second source of governing meaning. Sort rows by ID.

Store the derived relationship index at `systura/decisions/relationships-index.tsv`:
headerless, three literal-tab-separated fields `source-id`, `relation`, `target-id`,
sorted lexicographically. Include active and archived sources and targets, retain
logical IDs without pins, and store an empty graph as no rows. Definitions supply
pins and judgments; index generation must not manufacture either.

Retained reads use each commit's original indexed locations and metadata. Do not
combine simultaneously populated old and new Decisions layouts or silently choose
one. Current writes use the Decisions branch. The family directory does not supply
Entities indexes or shared cross-protocol identity.

## Rationale

The user selected `systura/decisions/` rather than a separate top-level Decisions
directory. A protocol-specific branch makes the storage owner explicit. TSV retains
selective retrieval and ordinary line-based tooling without changing the schema.

## Consequences

D1's storage locations are replaced; its TSV schema is retained. Tools, documentation,
and active/archived indexes require coordinated migration. Historical indexed paths
remain necessary for exact retrieval. No performance or context-use improvement has
been measured. Structural validity does not establish relationship approval.

## Relationships

- Replaces: [D1 — Use TSV for index files](archived/D1-use-TSV-for-index-files.md)
- Related to: [D38 — Separate Protocol Paths Within the Systura Family](D38-separate-protocol-paths-within-the-systura-family.md)
- Addresses: [R1 — Relevant Propositions are Discoverable](../requirements/R1-relevant-propositions-are-discoverable.md)
- Affects: [Q1 — LLM Context Usage](../qualities/Q1-llm-context-usage.md)
- Affects: [Q2 — Maintenance Cost](../qualities/Q2-maintenance-cost.md)
