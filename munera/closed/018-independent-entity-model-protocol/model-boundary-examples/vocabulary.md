# Adopted vocabulary examples

This is a conceptual vocabulary.md for SYSFCA, not an implemented parser fixture.

```markdown
# SYSFCA Vocabulary

## Kind labels

### responsibility

A cohesive responsibility represented as an entity.
This label does not imply a particular programming-language construct.

### contract

An abstraction describing an obligation or interaction boundary.
This label does not establish implementation conformance.

## Decomposition keys

### logical-structure

Composition by responsibility within the modeled system.
Membership in this decomposition does not imply directory containment.

### code-organization

Composition by source-code organization.
This decomposition is separate from logical responsibility grouping.
```

## Boundary cases

- Both category sections are present even when empty. Duplicate sections or reversed
  order do not meet the selected format. The heading must match the owning model.
- Repeated keys within one category are invalid. A key used once in each category
  is allowed; a label use and a part-of use resolve to different typed definitions.
- A kind label cannot resolve through a same-spelled decomposition entry, or vice
  versa. A declaration in another model or occurrence cannot fill a local omission.
- An unused definition is permitted. It asserts neither an entity label assignment
  nor a Part of relationship.
- An Unknown-only entry is insufficient. A substantive entry may include an explicit
  question if its uses remain interpretable.
- Fenced examples do not declare entries. Do not supply vocabulary revision markers,
  frontmatter, or alternate forms instead of the selected headings.
- An external glossary changes: the local definition retains authority. Review any
  local adoption of changed meaning under model materiality rules.
- Editorial correction can retain a revision after review; changed interpretation
  is material. A key rename and updated uses require explicit review and consistency,
  not an assumed mechanical exemption.
- Two Part of keys describe distinct composition views, not separate models. Defining
  those views alone does not assert that any entity participates in them.
