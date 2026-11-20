# Model-local vocabulary

In vocabulary.md require first line `# <model-id> Vocabulary`, matching the owning
model. Require exactly one `## Kind labels`, then exactly one `## Decomposition keys`.
Either section can be empty when it declares no entries.

Each entry is an unindented level-three heading `### <key>` with its meaning in prose
below. It ends at the next level-two or level-three heading. Keys use the lowercase
[token grammar](identifiers-and-references.md). Do not add a vocabulary revision:
this file belongs to the whole-model revision. No YAML frontmatter or alternate
forms; fenced examples do not declare entries.

## Typed resolution

Kind labels and decomposition keys have separate model-local namespaces. Keys are
unique within category/model and compared exactly. The same spelling in both
categories is allowed; usage determines the category.

Entity Kind labels resolve only against Kind labels. Part of keys resolve only
against Decomposition keys. Every used key requires a definition in the same model
occurrence. An external glossary, another model, or another revision cannot supply
a missing local declaration.

Unused entries are permitted; definition presence neither assigns a label nor asserts
a relationship or membership. Definitions must be substantive and clear enough to
interpret their uses. Explicit questions are permitted; Unknown-only entries are not.

## Meaning and revision

Local definitions govern, not spelling or mutable external content. Definitions can
cite external sources, but source changes must not silently change local meaning.
Kind labels remain optional and overlapping, not schemas or permission selectors.
Decomposition meanings explain composition views, not membership assertions.

Apply [materiality rules](revisions-and-lifecycle.md). Changed interpretation is
material; editorial repairs may retain a revision after review. Review key renames
and their uses explicitly, rather than assuming meaning/identity are unaffected.
Keep definitions and references consistent. Vocabulary cannot introduce new relation
types; the [initial relationship set](relationships.md) is closed.
