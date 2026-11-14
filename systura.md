# Systura protocol

Systura records development requirements, qualities, and decisions as individually
identified propositions. It specifies their storage, retrieval, relationships,
versions, lifecycle, and explicit reviews. It governs recorded information, not
capture of every development concern, semantic truth, or consistent decisions.

## Scope and prerequisites

This file and `systura-protocol/` are the complete protocol representation. They
may be copied together and used without the originating repository. Follow the
[standalone specification rules](systura-protocol/standalone-specification.md).

An adopting repository is the Git repository containing the propositions managed
under this protocol. Unless a document link says otherwise, prescribed data paths
are relative to that repository's root. `systura/` denotes its proposition data,
not an external source of protocol rules. Markdown document links within this
representation are relative to their containing document.

Use UTF-8 Markdown definitions, tab-separated indexes, JSON review events, and
Git-retained history. Version and assessment operations require an initialized Git
worktree with a HEAD commit and complete relevant history. Reject shallow or grafted
history; ignore Git replacement objects when resolving provenance. Publication and
maintenance require a stable worktree and the locking and atomic-write facilities
specified in their operation contracts. No particular script distribution or
implementation language is required.

## Document authority

Individually authored Markdown definitions govern proposition content and declared
relationships. Graph representations, relationship indexes, and generated navigation
views are derived. Do not independently author competing graph records, synchronize
them bidirectionally, or let generated views change proposition meaning.

Retain historical definition states in Git. Explicit review outcomes are separate
authored records under `systura/assessments/`; retain them unchanged, not as caches
reconstructible from current definitions. Follow the [review operations](systura-protocol/revision-tooling.md).

## Records and indexes

Types are `requirements`, `decisions`, and `qualities`. An entity of interest is the
system or other subject area to which a proposition belongs. A logical ID identifies
a continuing proposition; a version identifies a retained state of that proposition.

For each type in use, keep `systura/<type>-index.tsv` with four nonempty fields:

```text
id\tentity\ttitle\tpath
```

Use literal tabs, no header, and no tabs or newlines within fields. Each active
proposition has exactly one entry. ID, entity, and title must match its definition;
`path` is its repository-root-relative file path. Empty indexes contain no rows.

Store one definition per file:

`systura/<entity>/<type>/<ID>-<title-slug>.md`

Use the [required fields](systura-protocol/definition-fields.md). Entity is one
path component, not `.` or `..`; paths must not escape the repository. Paths must
not contain spaces, parentheses, query strings, or fragments. The title slug is a
readable filename label, not an identity field; no title-to-slug conversion is prescribed.
Titles describe content for search. Use ordinary regular files, not symlinks, for
indexes and definitions.

IDs are unique across all types, entities, and active/archived records in the
adopting repository. Never reassign an ID to a different proposition.

For discovery, search index IDs, entities, and titles, then retrieve selected
definitions by their indexed paths. Read the generated relationship index for
incoming/outgoing discovery; use authored definitions when validating or reviewing.

## Retirement, restoration, and replacement

Location determines lifecycle; do not store a separate active flag. Active means
not retired, not settled, applicable, or satisfied. To retire a proposition, move
its definition and index entry to:

- `systura/<entity>/<type>/archived/<ID>-<title-slug>.md`
- `systura/archived/<type>-index.tsv`

Archived indexes use the same four-column schema. Require exactly one definition
and one entry per ID across active and archived locations. Archives retain editable
retired records; Git retains historical states.

Restore the same proposition under its original ID by reversing those moves.
Commit retirement and restoration as separate transitions, including when restored
text is identical. Restoration does not retire a replacement; explicitly review
conflicting active propositions and applicability.

A replacement has a new unused ID and declares **Replaces** relationships to its
predecessors. Repair navigation paths when moving records, but preserve intended
logical targets. Redirect references to replacements only after explicit semantic
review. Exact-version citations keep their commit identity and use historical indexes.

## Relationships and versions

Author optional typed **Addresses**, **Affects**, **Depends on**, **Replaces**, and
**Related to** links using the [relationship specification](systura-protocol/relationships.md).
Generate `systura/relationships-index.tsv`; do not author duplicate backlinks.

Follow the [version procedure](systura-protocol/versioning.md). Every requirement
content change and every Unknown resolution requires a recorded version. Continuing
requirements retain logical IDs. Material established decision-choice or quality-
assessment changes require new-ID replacements. Cite versions as `<ID>@<commit-prefix>`;
reject missing or ambiguous identities. Do not embed a commit's own SHA in its definition.

[Evidence attachments](systura-protocol/attachments.md) do not supply governing
meaning and do not participate in proposition version identity.

## Review and maintenance

Follow the [currency and maintenance rules](systura-protocol/evolution-requirements.md),
[typed review rules](systura-protocol/relation-aware-reviews.md), and
[preview-first maintenance operations](systura-protocol/navigation-maintenance.md).
Review Depends on validity separately from Addresses appropriateness whenever either
endpoint changes. Missing review is unassessed; neither judgment proves satisfaction.

The [report contract](systura-protocol/review-reporting.md) distinguishes pending
changes, outstanding reviews, adverse judgments, conflicts, and non-durable evidence.
Dependency check is scoped, not governance approval. Unknown: whether outstanding
retired-source reviews block a combined governance verdict. Automatic tracking of
normative supporting-file changes and recovery of ambiguous abbreviations are not
specified. Semantic validation and judgments remain explicit human or agent work.
