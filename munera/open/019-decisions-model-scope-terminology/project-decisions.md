# Project decisions

## 1. Use model for the Systura Decisions grouping scope (D35)

- **Subject:** Grouping terminology and its meaning.
- **Alternatives:** Retain entity with explanation; use subject/project; use model.
- **Chosen alternative:** Use model scope/directory/metadata and target field `model`.
  Qualify the two protocols' models where needed. Preserve Subject as the thing a
  proposition concerns. Equal model names imply no cross-protocol relationship.
- **Rationale:** The user identified the existing scope as a model, not an entity
  in Systura Entities, and accepted the proposed terminology correction.
- **Consequences:** Coordinated schema/tool/documentation migration is needed.
  Preserve existing grouping values, paths, proposition identities, links, pins,
  revisions, and lifecycle behavior. D35 is recorded; migration is implemented as specified below.

## 2. Make one coordinated result-contract change

- **Subject:** Public result compatibility.
- **Alternatives:** Rename within `systura/1`; maintain two result versions or
  aliases; make one versioned breaking change.
- **Chosen alternative:** Use `systura/2` for the shared CLI result envelope,
  including errors and results without grouping fields. Emit only `model` at
  grouping-field locations. Update bundled service/browser consumers together;
  they accept only `systura/2`. No version negotiation, old-output mode, or
  `entity` alias is selected. Reject an old or unsupported result marker and
  reject `entity` at a grouping-field location, including when `model` is also
  present and equal. Do not reject legitimate entity text in record content.
- **Rationale:** The CLI is a prototype without a stable interface guarantee.
  A changed marker makes the breaking field rename detectable without maintaining
  two contracts.
- **Consequences:** External result consumers must migrate. Required-field checks
  still apply. Preserve existing handling of unrelated extra fields; this is not
  a general schema-hardening task. Input schemas that do not carry grouping
  metadata retain their versions and rules, including publication requests and
  known-conflict files. The inventory must identify any other grouping inputs
  before execution; no implicit alias is authorized.

## 3. Separate historical source syntax from current result metadata

- **Subject:** Retained reads and legacy terminology.
- **Alternatives:** Rewrite retained definitions; treat old JSON results as stored
  history; read retained source catalogs and project the current result contract.
- **Chosen alternative:** Read supported retained catalogs from their original
  paths and four-column indexes. The second column retains its value and position;
  its current name is model. Return structured occurrence metadata with `model`
  under `systura/2`, but return requested source content unchanged with its original
  provenance. Do not reinterpret old prose or replay old CLI JSON as a catalog.
  Keep existing historical support limits and explicit failures.
- **Rationale:** Git stores definitions and indexes, not a required cache of CLI
  results. The result format and the historical source format are separate.
- **Consequences:** No new on-disk format version, broad field-name fallback, or
  mandatory definition field is introduced. Optional authored grouping declarations
  using the legacy Entity label remain valid in current, archived, and retained
  definitions; Model is the preferred current label. Each declaration must match
  the directory value. If both labels occur, both must match it; neither wins by
  precedence. This is a source-document rule, not permission for dual JSON keys.
  The inventory must specify the recognized field forms under the existing
  headings/labelled-fields convention and the checks for them before execution.

## 4. Preserve pending-state rules during terminology migration

- **Subject:** Mechanical edits, material revisions, and pending state.
- **Alternatives:** Exempt terminology edits from pending detection; distinguish
  an interface rename from actual source or indexed-metadata edits.
- **Chosen alternative:** A field rename in code or result projection alone must
  not make an unchanged catalog pending. Actual edits to a definition or indexed
  metadata remain pending until committed, even when review classifies the change
  as non-material and retains its revision number.
- **Rationale:** Pending state records exact uncommitted differences; material
  revision identity records meaning. These are different judgments.
- **Consequences:** Compare unchanged catalogs before and after the tool change
  separately from reviewed documentation edits. Do not suppress pending state,
  invent review evidence, or bump revisions merely to clear terminology changes.

## 5. Keep result compatibility separate from stored grouping identity

- **Subject:** The acceptance criterion's compatibility exception for index values
  and paths.
- **Alternatives:** Allow a compatibility choice to override preservation; apply
  D35 and the frozen invariants without that exception.
- **Chosen alternative:** Preserve the four-column headerless index layout, grouping
  values, and paths. The result-contract version change does not authorize stored
  grouping or path changes. Remove the acceptance exception; retain the scope
  boundary and invariants unchanged.
- **Rationale:** The exception contradicted D35 and the design's explicit
  preservation rules. Renaming a field does not require changing its value.
- **Consequences:** Inventory and acceptance evidence must distinguish field names
  and result-format markers from stored values and paths. Any proposed departure
  cannot be justified by this task's compatibility decision.

## 6. Replace the explicit viewer result-version decision

- **Subject:** VIEW-D7's established systura/1 choice.
- **Alternatives:** Treat the version as wording; change the same decision in place;
  replace the decision under the material-change rules.
- **Chosen alternative:** VIEW-D30 selects systura/2 and model-only result grouping.
  Retire VIEW-D7 at revision 2; preserve its choice and retained revision 1 states.
- **Rationale:** A breaking accepted-output change is material, not a terminology edit.
- **Consequences:** The manifest permits this specific lifecycle/index change.
  Existing incoming targets and missing pins remain unchanged. VIEW-D13 applicability
  remains unresolved; no relationship approval is inferred. No new component.
