# Task decisions

## 1. Separate terminology adoption from schema/tool execution

- **Subject:** Migration sequence.
- **Alternatives:** Rename all occurrences immediately; record terminology and gate
  implementation on compatibility/history decisions.
- **Chosen alternative:** Record D35 now and create this design-first migration task.
  Inventory affected surfaces and settle compatibility before execution.
- **Rationale:** The user requested the terminology choice and a migration task,
  not an unreviewed interface change.
- **Consequences:** Current tools still use entity. No current protocol grammar,
  API field, viewer label, or on-disk grouping value is changed during task creation.

## 2. Preserve meaning rather than globally replace words

- **Subject:** Scope of terminology edits.
- **Alternatives:** Global replacement; classify grouping usages and preserve actual
  domain/entity references and historical evidence.
- **Chosen alternative:** Migrate only the Decisions grouping term and selected
  active interfaces/documentation. Review historical parsing separately.
- **Rationale:** Entity remains a valid domain concept and the subject of Systura
  Entities. Replacing it indiscriminately would change authored meaning.
- **Consequences:** The terminology audit must justify retained occurrences. No
  directory, identifier, or general refactoring work is implied.
