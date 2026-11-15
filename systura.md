# Systura

Data paths are relative to this Git repository's root. Definitions are authoritative;
indexes and navigation are derived. Do not infer satisfaction or approval from record
presence, structural validity, or pin freshness.

## Operating context

Use by one developer on a non-shared computer; no multi-user writes are expected.
Editors, Git, and local automation may access the repository. The protocol specifies
record meaning and valid operations, not concurrency behavior. Implementations choose
operation coordination, input-capture checks, atomic file updates, and crash recovery.
No locking, serialization, or shared-session mechanism is mandated here.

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

Types: `requirements`, `decisions`, `qualities`. Store one UTF-8 Markdown definition:

`systura/<entity>/<type>/<ID>-<title-slug>.md`

Entity is one path component, not `.` or `..`. Use regular files, not symlinks;
paths must not escape the repository or contain spaces, parentheses, `?`, or `#`.
Each definition has `Revision: N` below its heading; see [fields](systura-protocol/definition-fields.md).
Depends on and Addresses links pin target revisions; see [relationships](systura-protocol/relationships.md).
The slug is descriptive, not identity. IDs are unique repository-wide across all
entities, types, and lifecycle states; never reassign an ID to another proposition.

Each type in use has `systura/<type>-index.tsv`: no header; four nonempty fields
separated by literal tabs: `id`, `entity`, `title`, `path`. No tabs/newlines within
fields. Path is root-relative; all fields must match the definition. Require exactly
one definition and one index entry per ID across active and archived locations.
Empty indexes have no rows. Titles describe content for search.

Search indexes first; retrieve selected definitions by indexed path. For incoming
or outgoing discovery, filter `systura/relationships-index.tsv` by target or source ID.
Validate and review against authored definitions, not cached relationships.

Location determines active/retired status; active means only not retired. Retired
records remain discoverable in `systura/archived/<type>-index.tsv`; their definitions
are under `systura/<entity>/<type>/archived/`. Follow lifecycle rules before moving them.
