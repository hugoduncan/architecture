# Systura protocol

Persist system development requirements, qualities and decisions (collectively
called propositions) as selectively retrievable records. This protocol governs
recorded propositions; it does not guarantee capture of every development concern,
semantic relevance, or consistent decisions across sessions.

This document and its supporting files in `systura-protocol/` form the protocol.
They are complete without the independent development description in `systura/`.
Neither representation incorporates the other by reference or takes precedence
over it; discrepancies require explicit reconciliation.

## Document Authority

Maintain individually authored Markdown proposition definitions as the authority
for proposition content and declared relationships. Graph representations,
relationship indexes, and generated navigation views are derived from documents,
not separately authored competing authorities. Do not introduce bidirectional
synchronization or let generated views silently change proposition meaning.

Continue revision-aware dependency development on this basis. Retained historical
states and explicit assessment outcomes are distinct records, not reconstructible
from current definitions alone; document authority does not make their storage a
disposable cache. Their production representation remains undecided.

This selects the authority model, not the prototype's metadata syntax, ledger,
revision IDs, or checkpoint mechanism. Existing identity rules, relationship syntax,
and proposition-index maintenance remain unchanged. It does not establish satisfaction
of the unmet evolution requirements or measured maintenance savings.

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

Proposition titles should describe their content for search.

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

When archiving a definition, update references in repository documents and
indexes to its new path. References intended to identify the retired proposition
must keep identifying it, not silently switch to its replacement. References that
need the current governing proposition must be reviewed and explicitly changed
to the replacement where appropriate.

A retired proposition may be restored under its original ID by moving its
definition and index entry back to their active locations and updating paths and
references. Restoration does not automatically retire any replacement; review
those relationships, applicability conditions, and any conflicting active
propositions explicitly.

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

## Identity-preserving Edits and Replacements

Resolving an `Unknown` value retains the same ID, including selecting an initially
unknown decision alternative or completing an unknown obligation or assessment
method. This completes the proposition rather than replacing it. If the same edit
also changes an already established choice, obligation, scope, applicability, or
assessment meaning, that separate change still requires replacement.

Correcting wording, updating links, or adding rationale or evidence may preserve
an ID only when the proposition's meaning remains unchanged. Changing a decision's
choice, scope, or material applicability conditions requires archiving it and
adding a replacement with a new ID. The same rule applies to a changed requirement
obligation or quality characteristic/assessment meaning; clarifying previously
unspecified details without changing meaning may retain the ID.

Record explicit Replaces links for replacements. Review incoming relationships:
links to the old proposition remain historical references, not automatic support
for its replacement. New evidence that undermines a choice requires applicability
review; it does not itself select or activate a replacement.

## Unmet Evolution Requirements

[Currency and mechanical-maintenance requirements](systura-protocol/evolution-requirements.md)
require detectable dependency reassessment needs, including after Unknown resolution,
and tooling or derivation for repeated bookkeeping. The current rules do not yet
satisfy them. Identity and storage rules above remain operative pending an explicit
replacement decision; no revision-tracking or graph architecture is adopted here.

[Experimental revision/link semantics](systura-protocol/revision-prototype.md)
separate current navigation from pinned assessment bases. The isolated prototype
does not change existing link syntax or adopt a new identity policy.
