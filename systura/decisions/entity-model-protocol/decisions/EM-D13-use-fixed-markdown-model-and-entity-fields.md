# EM-D13 Use Fixed Markdown Model and Entity Fields

Revision: 1

## Subject

Markdown field structure for Systura Entities model headers and common entity records.

## Alternatives

Use fixed headings and named sections; accept alternate labelled fields or YAML
frontmatter; introduce entity-kind-specific schemas or independent entity revisions.

## Chosen alternative

Use one fixed Markdown heading format, with prose under named sections. Model
revisions appear only in model.md. Retain one common entity record rather than
separate schemas for data, behavior, or kind labels.

### Model header

The first line of model.md is `# <model-id> <name>`. Require exactly one
`Revision: <N>` line directly below the heading, separated by blank lines, under
the selected revision-number rules.

Required sections are Purpose, Subject, Scope, and Membership criteria. Origin is
optional and describes method/provenance. A method name determines neither model
identity nor required method completeness. Do not add an editable lifecycle field:
active/retired state comes from directory placement.

### Entity definition

The first line of entities/<full-entity-id>.md is `# <full-entity-id> <name>`.
Required sections are Definition, Boundary, and Identity rationale. Definition
states cohesive meaning and responsibility or contract; separate data and behavior
records are not required.

Optional sections:

- Kind labels: a bullet list of model-local vocabulary keys. Labels may overlap
  and do not select different record schemas.
- Source locators: a bullet list of source references. These are descriptive
  locators, not entity identity or permission to read outside the model.
- Relationships: source-owned outgoing assertions. An absent or empty section
  declares no outgoing links. Entry syntax remains separate work.

Do not add an entity revision marker or duplicate model declaration. The full ID
supplies ownership; placement and model membership must agree with it.

### Common authoring rules

Use the exact, case-sensitive section names above as unindented level-two headings.
Each field section appears at most once. IDs and names must be known and match index
entries. Required sections cannot be empty and must contain enough substantive
content to interpret identity, membership, and the abstraction.

Represent unresolved details as explicit questions, for example:
`Unknown: Does publication include retry coordination?` An Unknown-only entity
definition is insufficient. Unknown content must not make model identity or
membership uninterpretable.

Do not use YAML frontmatter or alternate labelled-field forms for these fields.
Examples inside code fences do not declare fields or relationships.

## Rationale

The user adopted the proposed record fields. Fixed headings make structural checking
predictable while prose supports cohesive language-independent abstractions and
useful partial definitions. One common entity record preserves the earlier content
choices without introducing entity-level revisions or kind-specific schemas.

## Consequences

Structural checks can detect missing or duplicate fields but cannot establish that
prose supplies adequate identity, membership, or meaning. Optional labels and source
locators do not determine identity or relationship permissions. Only the model header
carries a revision, and lifecycle remains location-based.

EM-D14 separately selects vocabulary-entry format. Relationship-entry syntax,
remaining key/local-ID/path rules,
repository identifier encoding, and operation details remain open. This selects
record fields, not an Entities parser, store, or complete standalone protocol.
Addresses relationships remain subject to separate review.

## Relationships

- Addresses: [EM-R1 — Keep Entity Models Language Independent and Bounded](../requirements/EM-R1-keep-entity-models-language-independent-and-bounded.md)
- Addresses: [EM-R2 — Support Multiple Independently Bounded Models](../requirements/EM-R2-support-multiple-independently-bounded-models.md)
