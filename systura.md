# Systura protocol

Persist system development requirements, qualities and decisions (collectively
called propositions) as selectively retrievable records. This protocol governs
recorded propositions; it does not guarantee capture of every development concern,
semantic relevance, or consistent decisions across sessions.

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

See [relationship syntax, semantics, and commands](systura/relationships.md).

## Definition Fields

Every proposition definition must identify:

- **ID** — the proposition's stable identifier.
- **Entity of interest** — the system or other entity the proposition concerns.
- **Title** — an informative description of the proposition for search purposes.

The first line must be exactly `# <ID> <Title>`, matching the index. IDs must
contain no whitespace or square brackets. The entity of interest is supplied
by the definition's directory path; if also stated in the content, it must match
the path. These identity fields must be known.

The type-specific fields below are mandatory unless labelled optional. Use
Markdown headings or labelled fields to make them identifiable. A required
field whose value is unresolved must say `Unknown` and identify the open
question rather than be omitted. An unknown value records incompleteness;
it does not establish satisfaction, assessment results, or a settled choice.
Optional fields may be omitted.

## Requirements

A requirement states something its subject must satisfy.

Each requirement definition needs:

- **Subject** — what must satisfy the requirement, within the entity of interest.
- **Required outcome or constraint** — the obligation to be satisfied.
- **Rationale/source** — why the requirement exists and, when known, where it
  comes from.
- **Satisfaction criterion** — an observable condition or check for determining
  whether the requirement is satisfied.

Assumptions and related propositions are optional.

## Decisions

A decision records a choice governing development or the system.

Each decision definition needs:

- **Subject** — what the choice governs, within the entity of interest.
- **Alternatives** — the options considered.
- **Chosen alternative** — the selected option.
- **Rationale** — why that option was selected.
- **Consequences** — expected benefits, costs, limitations, and trade-offs;
  distinguish expectations from observed outcomes.

Commitment, confidence, affected qualities, assumptions, and decisions on
which the choice is conditional are optional.

Decision changes follow the identity rules below.

## Qualities

A quality is a characteristic used to evaluate its subject. A quality definition
does not by itself impose a target or claim that a target has been achieved.

Each quality definition needs:

- **Subject** — what is evaluated, within the entity of interest.
- **Characteristic** — the property of interest.
- **Assessment method** — how the characteristic is assessed, including the
  relevant conditions and any measure, unit, or qualitative rubric used.

Preferred direction, related requirements or decisions, and assessment evidence
are optional. Required thresholds or targets belong in requirements.

## Identity-preserving Edits and Replacements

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
