# Selected vocabulary format

EM-D14 selects two typed sections in each model's vocabulary.md.

Require first line `# <model-id> Vocabulary`, matching the owning model. Require
exactly one `## Kind labels` followed by exactly one `## Decomposition keys`.
Either section can be empty when its category has no entries.

Declare entries with unindented level-three headings `### <key>` and meaning in
prose below. An entry ends at the next level-two or level-three heading. No vocabulary
revision, YAML frontmatter, or alternate declaration forms. Fenced examples do not
declare entries. Vocabulary remains in the whole-model revision unit.

## Key resolution

- Kind labels and decomposition keys have separate model-local namespaces.
- A key is unique within its category and model. The same spelling may occur in
  both categories; usage determines the category. Keys are case-sensitive; exact
  token grammar is selected by EM-D16.
- Entity Kind labels resolve only against Kind labels. Part-of keys resolve only
  against Decomposition keys, within the same model occurrence.
- Every used key must be declared. Unused definitions are allowed; they do not
  assign labels or assert relationships.
- Definitions must be substantive and clear enough to interpret their uses. Explicit
  unresolved questions are allowed, but Unknown-only definitions are insufficient.

## Authority and change

Local definitions govern meaning, not spelling or a mutable external glossary.
External sources may be cited but must not silently change local meaning. Kind
labels are optional and overlapping, not record-schema or relationship-permission
selectors. Decomposition definitions explain views, not membership assertions.

Apply EM-D6: interpretation changes are material; editorial changes may retain the
revision after review. Do not silently rename keys or update their uses while
assuming meaning/identity are unchanged. Review the whole result and keep definitions
and references consistent.

EM-D15 selects relationship-entry syntax. EM-D16 selects key/local-ID grammar and path rules. EM-D17 selects external context; EM-D19–EM-D21 select discovery, maintenance, and validation. No parser/store is created.
See [vocabulary cases](../model-boundary-examples/vocabulary.md).
