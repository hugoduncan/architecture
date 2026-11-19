# Approach

This plan is superseded by task 018 and is retained only for context.


This is a design-first task. Selected content choices are recorded in design.md.
The later protocol-editing pass is gated on resolution of the design questions.

1. Review existing identity, definition, relationship, lifecycle, maintenance, and
   index rules. Read relevant development requirements and qualities in full.
2. Use the decision-status groups in design.md. Apply the selected common record
   and optional overlapping labels with shared meanings. Apply the selected
   partial-definition and structural/semantic validation rules and six relationship
   meanings. Apply source-owned links, composite link identity, uniqueness, and
   explicit decomposition keys. Next resolve entity IDs, file syntax, storage,
   lifecycle, validation mechanisms, and compatibility.
   Do not reopen settled abstraction boundaries without an explicit scope change.
3. Update design.md and the two decision files with the selected design. Confirm
   acceptance criteria and refine this plan before protocol edits.
4. Specify the extension in the protocol and independently record its requirements,
   choices, and evaluation methods in the development description. Model any new
   components introduced by the design; do not add entity-to-decision link types.
5. Review positive, negative, and maintenance examples against the selected rules.
   Check independent completeness, internal links, and compatibility statements.
6. Record outcomes and remaining tooling/migration work in task artifacts. Update
   the working-state snapshot only when the supported protocol actually changes.

## Risks and controls

- Vocabulary growth: start from a small set justified by concrete examples.
- Unapproved mechanics: selected meanings do not approve link syntax or storage.
- Identity confusion: distinguish modeled identity, storage grouping, and locators.
- Scope leakage: keep assertion status, realisation tracking, and proposition links out.
- Unsupported tooling: state support limits; do not modify CLI/viewer in this task.
- Mechanical burden: prefer one authoritative declaration and derived navigation.

No measured maintenance saving or completed implementation is claimed.
