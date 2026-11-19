# Systura Decisions

Systura is the protocol family. Systura Decisions records requirements, decisions,
qualities, and reasoning relationships. Systura Entities describes entities and
relationships in independently maintained models. Each protocol has independent
authority and lifecycle; the family is not a third governing protocol.

This file remains the existing Decisions protocol entry point. Paths, record IDs,
and commands are unchanged. Systura Entities is being designed separately; this
file does not specify its storage or imply support in current tools.

Data paths are relative to this Git repository's root. Definitions are authoritative;
indexes and navigation are derived. Do not infer satisfaction or approval from record
presence, structural validity, or pin freshness.

## Read only what the operation needs

| Operation | Required detail |
|---|---|
| Discover/read | Search type indexes below; follow selected definitions and relationship-index rows |
| Create/edit a definition | [Fields](systura-protocol/definition-fields.md), [versions](systura-protocol/versioning.md), [recording operations](systura-protocol/revision-tooling.md) |
| Author/validate relationships | [Relationships](systura-protocol/relationships.md) |
| Cite/retrieve historical state | [Versions](systura-protocol/versioning.md), [read operations](systura-protocol/revision-tooling.md) |
| Review validity/appropriateness | [Reviews](systura-protocol/relation-aware-reviews.md), [pin publication](systura-protocol/revision-tooling.md) |
| Inspect target-pin freshness | [Reports](systura-protocol/review-reporting.md) |
| Rename/move/retire/restore/reindex | [Maintenance](systura-protocol/navigation-maintenance.md), [lifecycle](systura-protocol/lifecycle.md) |
| Attach evidence | [Attachments](systura-protocol/attachments.md) |

Follow referenced rules when applicable; selective loading does not make them optional.

## Records

A Decisions model groups propositions. It is distinct from each proposition's
Subject. Equal model names in Systura Decisions and Systura Entities establish no
identity, linkage, containment, or shared lifecycle between the protocols.

Types: `requirements`, `decisions`, `qualities`. Store one UTF-8 Markdown definition:

`systura/<model>/<type>/<ID>-<title-slug>.md`

Model is one path component, not `.` or `..`. Use regular files, not symlinks;
paths must not escape the repository or contain spaces, parentheses, `?`, or `#`.
Each definition has `Revision: N` below its heading; see [fields](systura-protocol/definition-fields.md).
Depends on and Addresses links pin target revisions; see [relationships](systura-protocol/relationships.md).
The slug is descriptive, not identity. IDs are unique repository-wide across all
models, types, and lifecycle states; never reassign an ID to another proposition.

Each type in use has `systura/<type>-index.tsv`: no header; four nonempty fields
separated by literal tabs: `id`, `model`, `title`, `path`. No tabs/newlines within
fields. Path is root-relative; all fields must match the definition. Require exactly
one definition and one index entry per ID across active and archived locations.
Empty indexes have no rows. Titles describe content for search.

Search indexes first; retrieve selected definitions by indexed path. For incoming
or outgoing discovery, filter `systura/relationships-index.tsv` by target or source ID.
Validate and review against authored definitions, not cached relationships.

Location determines active/retired status; active means only not retired. Retired
records remain discoverable in `systura/archived/<type>-index.tsv`; their definitions
are under `systura/<model>/<type>/archived/`. Follow lifecycle rules before moving them.
