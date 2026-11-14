# Systura protocol

Persist development requirements, qualities and decisions (propositions) as
selectively retrievable records. This protocol governs
recorded propositions; it does not guarantee capture of every development concern,
semantic relevance, or consistent decisions across sessions.

This document and `systura-protocol/` form the protocol, complete without the
independent development description in `systura/`.
Neither representation incorporates the other by reference or takes precedence
over it; discrepancies require explicit reconciliation.

Follow the [standalone mechanistic specification constraint](systura-protocol/standalone-specification.md).

## Document Authority

Maintain individually authored Markdown proposition definitions as the authority
for proposition content and declared relationships. Graph representations,
relationship indexes, and generated navigation views are derived from documents,
not separately authored competing authorities. Do not introduce bidirectional
synchronization or let generated views silently change proposition meaning.

Retain historical definition states in Git using the version procedure below.
Explicit assessment outcomes are separate authored records, not reconstructible
from current definitions or generated views. Store assessment events using the
[revision tooling](systura-protocol/revision-tooling.md); history and review outcomes
are retained records, not disposable caches.

The version policy governs identity, not prototype ledgers. No universal satisfaction
or measured maintenance savings are claimed.

## Record all Propositions

Keep a `systura/<proposition-type>-index.tsv` with four columns in this order:

``` text
id\tentity\ttitle\tpath
```

Index files have no header row. Fields are separated by literal tabs and must
not contain tabs or newlines. `entity` identifies the entity of interest;
`path` is the definition's repository-root-relative file path.

Each active proposition must have exactly one entry in its type's index.
The entry's ID, entity and title must match its definition, and its path must
resolve to that definition.

Keep a definition of each proposition:

`systura/<entity-of-interest>/<proposition-type>/<proposition-id>-<title-slug>.md`

Types are `requirements`, `decisions`, and `qualities`. The title slug is a
readable filename label, not an identity field; no exact title-to-slug conversion
is required. Use plain paths without spaces, parentheses, query strings, or
fragments so definitions can be relationship targets.

Proposition IDs are unique across all propositions in a single Git repository,
including all types, entities of interest, and active and archived records.
An ID must not be reassigned to a different proposition. Restoring the same
retired proposition under its original ID is permitted.

Titles should describe content for search.

## Retiring and Restoring Propositions

A proposition's location determines whether it is active or retired; do not
store a separate `active?` field. Active means only not retired, not settled,
applicable, or satisfied. Archives retain retired propositions, not immutable
text snapshots; Git preserves historical text.

To retire a proposition, move its definition and index entry to:

- `systura/archived/<proposition-type>-index.tsv`
- `systura/<entity-of-interest>/<proposition-type>/archived/<proposition-id>-<title-slug>.md`

Archived indexes use the same four-column schema as active indexes. Update the
entry's path to the archived definition. A proposition must have exactly one
definition and one index entry, either active or archived, not both.

A replacement must identify the propositions it replaces using **Replaces**
relationships. Replacement does not reuse their IDs.

When archiving a definition, update ordinary navigation references in repository
documents and indexes to its new path. Exact-version citations retain their commit
identity; derive paths from indexes at that commit, never from current locations. References intended to identify the retired proposition
must keep identifying it, not silently switch to its replacement. References that
need the current governing proposition must be reviewed and explicitly changed
to the replacement where appropriate.

A retired proposition may be restored under its original ID by moving its
definition and index entry back to their active locations and updating paths and
references. Restoration does not automatically retire any replacement; review
those relationships, applicability conditions, and any conflicting active
propositions explicitly. Commit retirement and restoration as separate transitions;
otherwise identical restored text would hide the intervening lifecycle change.

## Relationships

Record explicit typed links in an optional `## Relationships` section of each
proposition definition. Supported labels are **Addresses**, **Affects**,
**Depends on**, **Replaces**, and **Related to**. Definitions are authoritative;
`systura/relationships-index.tsv` is a generated index of `source-id`, `relation`,
and `target-id` for incoming and outgoing discovery, including archived records.
Do not maintain duplicate backlinks. Regenerate and check the index after edits.

See [relationship syntax, semantics, and commands](systura-protocol/relationships.md).

## Definition Fields

Use the mandatory identity and type-specific fields in
[proposition definition fields](systura-protocol/definition-fields.md).

## Versions, Identity, and Replacement

Require a new recorded version for every requirement-definition content change
and every resolution of an Unknown in any proposition type. A continuing
requirement or completed Unknown retains its logical ID, not its version.

Follow [version rules and the change procedure](systura-protocol/versioning.md):
classify the change, update authoritative definitions and indexes, validate, commit
the reviewable state, resolve its compact reference through Git, then review affected
dependencies. Do not insert a commit's own SHA into the definition being committed.
Material changes to established decision choices or quality assessment meanings
still require new-ID replacements. A changed continuing requirement does not.

[Attachments](systura-protocol/attachments.md) are supporting evidence only.
Attachment-only changes do not revise propositions; definition edits still do.

## Compact References

Keep authored references compact without sacrificing unambiguous historical retrieval.
Do not require repeated metadata derivable from the referenced state. Use
`<ID>@<commit-prefix>` for version citations: unique SHA abbreviations are allowed,
full SHAs remain permitted, and historical paths come from indexes at the resolved
commit. Missing or ambiguous references are errors, never grounds for guessing.
See the version procedure for resolution and repository-growth handling. Existing
navigation-link syntax still duplicates metadata; maintenance now automates bounded repairs.

Use [navigation/index maintenance](systura-protocol/navigation-maintenance.md) for
preview-first title/path changes, retirement/restoration, and index regeneration.
Explicit apply repairs supported navigation and derives indexes from definitions;
it never redirects replacements or records assessments. Unsupported syntax needs review.

## Remaining Implementation Gaps

[Currency and mechanical-maintenance requirements](systura-protocol/evolution-requirements.md)
require dependency reassessment, reconsideration of every Addresses relationship after
requirement version changes, and automated bookkeeping. These requirements are not
fully implemented. [Revision and assessment commands](systura-protocol/revision-tooling.md)
now resolve compact references, identify pending/current versions, retain review
events, and report dependency currency and direct Addresses reconsideration through
[relation-aware reviews](systura-protocol/relation-aware-reviews.md). Dependency check
remains scoped; retired-source governance blocking, normative-support tracking, and
abbreviation repair remain unresolved. Semantic validation remains separate.

[Prototype background](systura-protocol/revision-prototype.md) is informative, not
a source of additional authoring rules. Use the adopted version procedure above,
not the experimental ledger, sequential numbers, or JSON metadata fences.
