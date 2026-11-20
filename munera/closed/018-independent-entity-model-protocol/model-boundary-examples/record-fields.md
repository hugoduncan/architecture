# Adopted record-field examples

These are conceptual model/entity records for EM-D13, not implemented parser fixtures.

## Model header

```markdown
# SYSFCA Concept-based viewer grouping

Revision: 3

## Purpose

Explore groups of viewer responsibilities around shared concepts.

## Subject

The Systura viewer.

## Scope

Viewer responsibilities and their relationships.
Exclude runtime instances and implementation details below functions.

## Membership criteria

Include abstractions needed to explain the selected responsibility groups.

## Origin

Illustrative FCA-derived interpretation; not generated output.
```

## Entity definition

```markdown
# SYSFCA-publication Publication

## Definition

Coordinates publication of a selected viewer representation.
Accepts a prepared representation and makes it available to the user.

## Boundary

Includes publication coordination.
Excludes representation construction and persistent storage.

## Identity rationale

Publication has a distinct responsibility and contract that must be
discussed independently of rendering.

## Kind labels

- responsibility

## Source locators

- viewer/publication.mjs

## Relationships
```

The source locator is illustrative, not a claim that this file exists or permission
to access it. The responsibility label requires model-local vocabulary meaning;
vocabulary-entry syntax is not selected here. The empty Relationships section
asserts no links, despite prose describing a responsibility.

## Boundary checks

- Missing or empty Purpose, Subject, Scope, or Membership criteria is invalid.
- A model needs exactly one revision marker below its heading. An entity has none.
- Known IDs/names must agree with indexes. The entity prefix, placement, and actual
  membership must agree; a duplicate model declaration is not an alternative.
- Definition, Boundary, and Identity rationale are required for every entity, even
  with no kind labels. Labels do not permit a different schema.
- Repeated field sections, different case, or labelled-field/frontmatter substitutes
  do not meet the selected field format. Fenced examples are not declarations.
- A substantive definition can include an explicit unresolved question about retry
  coordination. A definition consisting only of Unknown is insufficient.
- Unknown model content cannot leave identity or membership uninterpretable.
- Origin and Source locators may be absent. They cannot decide identity or method
  completeness. Optional labels may overlap within the same common record.
- Absent and empty Relationships sections both declare no outgoing links. Nonempty
  relationship-entry syntax remains a separate decision.
- Lifecycle comes from active/archived placement, not an editable status field.
