# Model and entity record fields

Use regular UTF-8 Markdown files under the [storage layout](storage-and-indexes.md).
The fixed format below governs fields; do not use YAML frontmatter or alternate
labelled-field forms. IDs and names are known and match catalog entries.

## Model header

The first line of model.md is `# <model-id> <name>`. Directly below, separated by
blank lines, require exactly one `Revision: <N>` line. Use the [revision rules](revisions-and-lifecycle.md).

Required unindented level-two sections, with these exact case-sensitive names:

- Purpose
- Subject
- Scope
- Membership criteria

Origin is optional, describing method/provenance. A method name does not determine
identity or imply method completeness. Do not add editable lifecycle status; location
determines active/retired state.

## Entity definition

The first line of entities/<full-entity-id>.md is `# <full-entity-id> <name>`.
Required unindented level-two sections:

- Definition: cohesive meaning and responsibility or contract.
- Boundary: what the abstraction includes/excludes.
- Identity rationale: why it needs independent identification.

Optional sections:

- Kind labels: bullet list of model-local vocabulary keys, resolving against
  [Kind labels](vocabulary.md). Labels can overlap and do not choose a schema.
- Source locators: bullet list of descriptive source references, not identity or
  permission to access resources outside the model.
- Relationships: source-owned outgoing assertions using the [entry grammar](relationships.md).
  An absent or empty section declares no outgoing links.

Do not add an entity revision marker or duplicate model declaration. The full ID
supplies ownership; placement and actual membership must agree with its prefix.

## Shared rules

Each field section appears at most once. Required sections cannot be empty and must
contain substantive content sufficient to interpret identity, membership, and the
abstraction. Content can include explicit questions, for example:

```text
Unknown: Does publication include retry coordination?
```

Unknown-only entity definitions are insufficient. Unknown model content must not
make identity or membership uninterpretable. Optional missing labels/locators do
not need Unknown markers. Fenced examples do not declare fields or relationships.
Structural field presence is not proof of semantic adequacy.

Names can contain Unicode and spaces but cannot contain tabs or line breaks under
catalog rules. IDs use [restricted tokens](identifiers-and-references.md). Vocabulary
has its own [record structure](vocabulary.md) and no separate revision.
