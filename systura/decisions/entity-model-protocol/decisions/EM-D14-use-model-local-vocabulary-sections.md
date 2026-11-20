# EM-D14 Use Model-local Vocabulary Sections

Revision: 1

## Subject

Vocabulary record format and key resolution for kind labels and decomposition keys.

## Alternatives

Use separate model-local vocabulary sections; share a single key namespace; rely on
external glossary authority or independently versioned vocabulary records.

## Chosen alternative

In vocabulary.md, require first line `# <model-id> Vocabulary`, matching the owning
model. Require exactly one `## Kind labels` section followed by exactly one
`## Decomposition keys` section. Either section may be empty when its category has
no entries.

Declare each entry with an unindented level-three heading `### <key>`, followed by
prose defining its meaning. An entry ends at the next level-two or level-three
heading. Do not add a vocabulary revision: vocabulary is part of the whole-model
revision. No YAML frontmatter or alternate declaration forms; fenced examples do
not declare entries.

### Namespaces and resolution

Kind labels and decomposition keys have separate model-local namespaces. Each key
is unique within its category and model. The same spelling may occur in both
categories; usage determines which category applies. Keys are case-sensitive; exact
token grammar remains separate identifier work.

An entity's Kind labels list resolves only against Kind labels. A part-of
relationship's key resolves only against Decomposition keys. Every used key must
have a definition in the same model occurrence. Unused definitions are permitted;
merely defining a key does not assign a label or assert a relationship.

Every definition must contain substantive meaning. Explicit unresolved questions
are permitted, but Unknown-only entries are insufficient. Meaning must be clear
enough to interpret the entry's uses.

### Authority and revision

The local definition governs meaning, not key spelling or external glossary content.
Definitions may cite external sources, but changes to those sources must not silently
change local meaning. Kind labels remain optional and overlapping; they do not select
record schemas or relationship permissions. Decomposition definitions explain a
composition view; they do not assert membership by themselves.

Review vocabulary edits under EM-D6. Changed interpretation is material; editorial
changes may retain the revision after review. Do not silently rename keys or update
uses as if meaning and identity were unaffected. Review the resulting model and
keep definitions and references consistent.

## Rationale

The user adopted the proposed vocabulary format. Separate typed namespaces match
the two existing uses without requiring global key uniqueness or shared mutable
authority. Local prose preserves interpretable meaning within each historical
model occurrence.

## Consequences

Validators must distinguish the two categories and check actual declarations, not
infer meaning from spelling. Unused definitions are allowed; definition presence
is not an entity assertion or relationship. Structural validity does not establish
that a definition is substantively adequate.

EM-D15 separately selects relationship-entry syntax. Exact key/local-ID grammar,
path rules, repository
identifier encoding, and operation details remain open. This refines the selected
vocabulary component without creating a parser, store, or software component.
No complete requirement satisfaction or reviewed Addresses relationship is claimed.

## Relationships

- Addresses: [EM-R2 — Support Multiple Independently Bounded Models](../requirements/EM-R2-support-multiple-independently-bounded-models.md)
- Addresses: [EM-R3 — Preserve Independent Model Lifecycle and References](../requirements/EM-R3-preserve-independent-model-lifecycle-and-references.md)
