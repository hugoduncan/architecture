# Selected model and entity fields

EM-D13 selects fixed Markdown headings with prose under named sections. Only the
model header carries a revision. One common record describes all entity kinds.

## Model header

In model.md, require first line `# <model-id> <name>`, followed directly by exactly
one `Revision: <N>` line separated by blank lines. Apply the selected revision grammar.

Required level-two sections: Purpose, Subject, Scope, Membership criteria.
Optional section: Origin, for method/provenance. A method name does not determine
identity or require method completeness. Do not add an editable lifecycle field;
active/retired state comes from placement.

## Entity definition

In entities/<full-entity-id>.md, require first line `# <full-entity-id> <name>`.
Required level-two sections: Definition, Boundary, Identity rationale. Definition
states cohesive meaning and responsibility or contract. Data and behavior need not
be separate entities.

Optional sections:

- Kind labels: bullet list of model-local vocabulary keys. Labels can overlap and
  do not select different schemas.
- Source locators: bullet list of descriptive source references. They are not entity
  identity or permission to read outside the model.
- Relationships: outgoing assertions owned by the source definition. An absent or
  empty section declares no outgoing links; EM-D15 selects entry syntax.

Do not add an entity revision or duplicate model declaration. The full ID supplies
ownership; placement and membership must agree with it.

## Common rules

Use exact case-sensitive section names as unindented level-two headings. Each field
section appears at most once. IDs/names must be known and match indexes. Required
sections are nonempty and substantive enough to interpret identity, membership,
and the abstraction; structural presence does not establish semantic adequacy.

Use explicit questions for unresolved details, such as `Unknown: Does publication
include retry coordination?` An Unknown-only entity definition is insufficient.
Unknown content must not make model identity or membership uninterpretable.

No YAML frontmatter or alternate labelled-field forms for these fields. Examples
inside code fences do not declare fields or relationships.

EM-D14 selects vocabulary entries and EM-D15 selects relationship entries. EM-D16
selects key/local-ID/path rules. EM-D17 selects external context; EM-D19–EM-D21 select discovery, maintenance, and validation. No parser or store is created.
See [field examples and cases](../model-boundary-examples/record-fields.md).
