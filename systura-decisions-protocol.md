# Systura Decisions

Systura is the protocol family. Systura Decisions records requirements, decisions,
qualities, and reasoning relationships. Systura Entities describes entities and
relationships in independently maintained models. Each protocol has independent
authority and lifecycle; the family is not a third governing protocol.

This file is the Decisions protocol entry point; its details are under
`systura-decisions-protocol/`. Store Decisions data under `systura/decisions/`.
Systura Entities is being designed separately; this file does not specify its
storage or imply support in Decisions tools.

Data paths are relative to this Git repository's root. Definitions are authoritative;
indexes and navigation are derived. Do not infer satisfaction or approval from record
presence, structural validity, or pin freshness.

## Authorization policy

The adopting workflow or tool determines who may edit or review, required
confirmation steps, permission for automation, and permission to stage or commit.
This protocol requires no separate approval exchange or preview/apply gate and does
not prohibit automatic staging or commits. It grants no repository, operating-system,
or agent permissions; applicable local policies and permissions still govern actions.

Explicit semantic judgments and mechanical validity remain required. Reviewer
selection does not change materiality, replacement, or relationship-review obligations.
A commit records durable state, not approval or correctness. A matching pin records
revision agreement, not proof of completed review.

## Read only what the operation needs

| Operation | Required detail |
|---|---|
| Discover/read | Search type indexes below; follow selected definitions and relationship-index rows |
| Create/edit a definition | [Fields](systura-decisions-protocol/definition-fields.md), [versions](systura-decisions-protocol/versioning.md), [recording operations](systura-decisions-protocol/revision-tooling.md) |
| Author/validate relationships | [Relationships](systura-decisions-protocol/relationships.md) |
| Cite/retrieve historical state | [Versions](systura-decisions-protocol/versioning.md), [read operations](systura-decisions-protocol/revision-tooling.md) |
| Review validity/appropriateness | [Reviews](systura-decisions-protocol/relation-aware-reviews.md), [pin publication](systura-decisions-protocol/revision-tooling.md) |
| Inspect target-pin freshness | [Reports](systura-decisions-protocol/review-reporting.md) |
| Rename/move/retire/restore/reindex | [Maintenance](systura-decisions-protocol/navigation-maintenance.md), [lifecycle](systura-decisions-protocol/lifecycle.md) |
| Attach evidence | [Attachments](systura-decisions-protocol/attachments.md) |

Follow referenced rules when applicable; selective loading does not make them optional.

## Records

A Decisions model groups propositions. It is distinct from each proposition's
Subject. Equal model names in Systura Decisions and Systura Entities establish no
identity, linkage, containment, or shared lifecycle between the protocols.

Types: `requirements`, `decisions`, `qualities`. Store one UTF-8 Markdown definition:

`systura/decisions/<model>/<type>/<ID>-<title-slug>.md`

Model is one path component, not `.` or `..`. Use regular files, not symlinks;
paths must not escape the repository or contain spaces, parentheses, `?`, or `#`.
Each definition has `Revision: N` below its heading; see [fields](systura-decisions-protocol/definition-fields.md).
Depends on and Addresses links pin target revisions; see [relationships](systura-decisions-protocol/relationships.md).
The slug is descriptive, not identity. IDs are unique repository-wide across all
models, types, and lifecycle states; never reassign an ID to another proposition.

Each type in use has `systura/decisions/<type>-index.tsv`: no header; four nonempty fields
separated by literal tabs: `id`, `model`, `title`, `path`. No tabs/newlines within
fields. Path is root-relative; all fields must match the definition. Require exactly
one definition and one index entry per ID across active and archived locations.
Empty indexes have no rows. Titles describe content for search.

Search indexes first; retrieve selected definitions by indexed path. For incoming
or outgoing discovery, filter `systura/decisions/relationships-index.tsv` by target or source ID.
Validate and review against authored definitions, not cached relationships.

Location determines active/retired status; active means only not retired. Retired
records remain discoverable in `systura/decisions/archived/<type>-index.tsv`; their definitions
are under `systura/decisions/<model>/<type>/archived/`. Follow lifecycle rules before moving them.

## Storage boundary

Create and update Decisions records and derived indexes only under
`systura/decisions/`. Do not discover Decisions records from other family branches.
Reject malformed or unsafe catalogs and states with two populated Decisions layouts;
never silently select one layout or merge their records.

Read each retained commit, HEAD, and Git index using that state's own catalog layout.
Legacy catalogs under `systura/` remain readable at their indexed original paths,
with original model metadata and exact content. A legacy Decisions index can
explicitly own records in a model named `entities`; preserve those retained records
without treating unrelated Entities-branch content as Decisions data. An old HEAD or index can coexist
with a migrated working tree; validate the states separately. Do not reinterpret
old occurrences using today's paths or model names. Historical layout support is
read support, not an alternative write location. See [pending state and historical
retrieval](systura-decisions-protocol/versioning.md).
