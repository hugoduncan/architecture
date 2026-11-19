# Label, definition, and validation choices

These user-accepted choices continue [project-decisions.md](../project-decisions.md).
They govern the extension but are not yet Systura decision records or implemented
protocol rules. Glossary storage and validation implementation remain open. The initial
relationship vocabulary is selected separately in [choices 12–14](relationship-vocabulary.md).

## 8. Use project-defined labels with shared meanings

- **Subject:** Governance of optional kind labels.
- **Alternatives:** Unrestricted tags; a fixed protocol vocabulary; project-defined
  labels with shared definitions.
- **Chosen alternative:** Projects define the labels they use. Give each label a
  short meaning in a shared glossary and reuse an existing label when it fits.
  Labels remain optional, overlapping, and language-independent navigation aids.
- **Rationale:** The user accepted consistent navigation without a classification
  system that governs entity meaning or relationships.
- **Consequences:** Labels determine neither required fields nor relationship
  permissions. Glossary storage and maintenance mechanics remain open. Example
  labels are not a mandatory protocol vocabulary.

## 9. Permit useful partial definitions with explicit gaps

- **Subject:** Completeness of entity content.
- **Alternatives:** Require complete definitions; allow name-only placeholders;
  permit substantive partial definitions with explicit questions.
- **Chosen alternative:** ID and name must be known. The definition must distinguish
  the entity and explain its modeling purpose. State unresolved substantive details
  as open questions; do not silently omit them. A definition consisting only of
  `Unknown` is insufficient. Optional labels and locators may be absent without
  an `Unknown` marker.
- **Rationale:** Useful definitions can precede complete knowledge, while identity
  and meaning must remain clear enough for independent reference.
- **Consequences:** A partial boundary can be recorded without implying completeness.
  For example: “Result publication publishes completed test results for inspection.
  Open question: does its boundary include retention and deletion?” Identity is
  not guessed; absent code or labels does not invalidate a substantive definition.

## 10. Define semantic relationship roles independently of labels

- **Subject:** Meaning and endpoint eligibility of relationship types.
- **Alternatives:** Enforce endpoint label membership; permit unexplained links;
  define semantic endpoint roles.
- **Chosen alternative:** Each relationship type states meaning, direction,
  semantic endpoint roles, constraints, and non-implications. Roles refer to entity
  meaning, not label membership. A call relation, if selected, needs operations
  that can participate as caller and callee, not mandatory `function` labels.
- **Rationale:** The user accepted descriptive labels rather than a governing type
  system. Endpoint meaning must remain precise without depending on those labels.
- **Consequences:** Missing optional labels are not link errors. The vocabulary is selected separately; no hidden classification system
  is introduced.

## 11. Separate structural checking from semantic review

- **Subject:** Validation of entity links.
- **Alternatives:** Treat structural validity or labels as semantic proof; rely
  only on informal review; separate structural checking and semantic judgment.
- **Chosen alternative:** Structural checks cover unambiguous existing endpoints,
  a defined relationship type, required link content, and declared mechanically
  checkable constraints. Semantic review checks endpoint roles, appropriateness,
  scope and conditions, and whether claims exceed the definitions.
- **Rationale:** The user accepted that mechanically valid structure does not prove
  the relationship's meaning is appropriate.
- **Consequences:** Report structural validity without claiming semantic validity.
  Validation mechanisms and any reporting representation remain open. This choice
  does not introduce an assertion-status field, evidence ledger, or new review
  workflow into the entity model.
