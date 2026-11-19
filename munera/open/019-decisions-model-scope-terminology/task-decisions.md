# Task decisions

## 1. Separate terminology adoption from schema/tool execution

- **Subject:** Migration sequence.
- **Alternatives:** Rename all occurrences immediately; record terminology and gate
  implementation on compatibility/history decisions.
- **Chosen alternative:** Record D35 now and create this design-first migration task.
  Inventory affected surfaces and settle compatibility before execution.
- **Rationale:** The user requested the terminology choice and a migration task,
  not an unreviewed interface change.
- **Consequences:** At task creation, tools still used entity. No protocol grammar,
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

## 3. Classify documentation by its role

- **Subject:** Applying the existing maintained-document and historical boundary.
- **Alternatives:** Replace every grouping occurrence; classify by directory alone;
  classify each document or section by its current role.
- **Chosen alternative:** Inventory current governing instructions, protocol skill
  copies, independently maintained development descriptions, current interface
  references, usage guides, and executable examples as maintained surfaces.
  Preserve archived definitions, historical task accounts, and dated evidence as
  historical sources. In a mixed document, update current guidance but preserve
  attributed historical statements. An active definition is not historical merely
  because it was created by a closed task. Preserve actual entity references.
- **Rationale:** Location alone does not distinguish current obligations from
  historical evidence. The two protocol representations remain independently
  complete; neither becomes a generated substitute for the other.
- **Consequences:** Before implementation, produce a path/section inventory with
  classification and reasons for retained grouping terminology. If a historical
  document is still the only current contract reference, supply a maintained
  current reference and update current links without rewriting the historical
  account. Review materiality for governing definitions rather than assuming all
  terminology edits are non-material. This applies the frozen boundary; it does
  not add unrelated documentation work.

## 4. Use explicit optional-field recognition and separate evidence cases

- **Subject:** Execution of the selected source-compatibility and preservation policies.
- **Alternatives:** Infer grouping from prose and compare one combined migration;
  recognize bounded field forms and separate projection, source-edit, and storage checks.
- **Chosen alternative:** Use the forms in [source rules](design/retained-reads.md)
  and cases A–C in [preservation evidence](design/preservation.md). Use the
  [document inventory](design/documents.md) to maintain a current contract reference
  without rewriting frozen task evidence.
- **Rationale:** Explicit forms prevent actual entity prose from becoming grouping
  metadata. Separate checks expose false pending changes and hidden source edits.
- **Consequences:** No required grouping field, new historical fallback, changed
  input version, or stored grouping migration is selected. Implementation remains
  subject to the existing materiality and pending-state rules.
