# Adopted relationship-entry examples

This excerpt illustrates EM-D15 inside a hypothetical entity definition. Targets
must have actual definitions in the same model occurrence; prose is not a substitute
for membership. The example is not a parser fixture or a generated model.

```markdown
## Relationships

### part-of SYSFCA-publication logical-structure

Rendering forms part of publication in the logical responsibility view.

### uses SYSFCA-cache

Relies on cached representations when a matching entry is available.

### calls SYSFCA-render

May invoke rendering when no reusable representation is available.
```

## Boundary cases

- Only part-of has a key token. A missing Part of key, extra Uses key, multiple
  targets, different relation case, or extra name/path tokens are invalid.
- Targets with revision or commit context do not meet model-local link syntax.
- Headings are unindented with one ASCII space between tokens. Fenced examples do
  not assert links; general discussion belongs outside Relationships.
- Conditions may span prose paragraphs. Omit prose only if relation/endpoints suffice
  for interpretation. This needs semantic review, not a byte-level check.
- Two Calls entries to the same target under different conditions duplicate identity.
  Describe both conditions in one entry. Part of entries can share endpoints when
  their declared decomposition keys differ.
- A target with the right prefix but no model membership is invalid; another model
  or historical occurrence cannot supply it. A Part of key declared only as a kind
  label is not a decomposition declaration.
- Reject Part of self-links and cycles within one model/key. Do not combine keys
  into one cycle check; multiple parents are allowed.
- A level-three heading starts the next entry. Level-one/two headings end the
  Relationships section. Its absent or empty form asserts no outgoing links.
- Derive one index row per identity from headings. Do not discard conditions from
  the source or infer inverse/transitive assertions as extra rows.
- No new relation meaning or extension scheme follows from this format.
