# Project decisions

These choices govern the independent protocol. EM-D1, EM-D3–EM-D6, and D34 record them in its
Systura development description; recording them does not implement the protocol.
Further retained entity/link choices are reviewed in carry-forward-review.md.

## 1. Separate entity-model and decision-model protocols (EM-D1)

- **Subject:** Protocol boundary.
- **Alternatives:** Extend Systura Decisions records; make models subordinate to decisions;
  define a standalone entity-model protocol.
- **Chosen alternative:** Standalone entity-model protocol with multiple models and
  lifecycle independent of Systura Decisions. Cross-protocol reference integration is deferred.
- **Rationale:** The user identified multiple method-derived models for one decision
  structure and different lifecycle needs.
- **Consequences:** No Systura Decisions dependency for using the protocol. Development can
  still be documented in Systura Decisions. Existing requirements need explicit reconciliation.

## 2. Bound models by purpose and give them stable independent identities (EM-D3)

- **Subject:** Model boundary, logical identity, and isolation.
- **Alternatives:** Repository/path identity; method-derived names; global entity
  identities shared among models; stable model IDs with local entity identity.
- **Chosen alternative:** Model header with known short semantic ID, name, purpose,
  subject, scope, and membership criteria. Use uppercase letter/digit model IDs
  beginning with a letter, such as SYSFCA. Canonical entity IDs are
  `<model-id>-<local-id>`, such as SYSFCA-publication. Store/reference full IDs in
  definitions and links. Prefixes are unique across the managed collection,
  including retained models; suffixes are unique within a model. Never reassign IDs.
  Check collisions when combining independent collections; report rather than
  silently merge. Links and vocabulary remain model-local despite explicit prefixes.
- **Rationale:** The user asked to settle boundary and identity after separating
  protocols. This permits competing models without namespace collisions or forced
  agreement. The user then rejected UUIDs in favor of readable semantic prefixes
  to reduce comparison confusion. Mnemonics do not make method or path identity.
- **Consequences:** Method is descriptive, not identity. Rename/move and faithful
  replicas retain identity; independently maintained alternatives receive new IDs.
  Changes that invalidate continuing purpose/subject/boundary require a new model;
  ordinary refinements do not automatically do so. Conflicting duplicate model IDs
  are reported, not silently merged. A semantic ID names a model, not an exact version.
  Local suffix grammar, version references, retention, and replica reconciliation remain
  open. Distinct model names or matching code locators imply neither identity nor
  correspondence. Entity kind labels do not define membership.


## 3. Name the family and protocols explicitly (D34)

- **Subject:** Public naming.
- **Alternatives:** Unrelated names; Systura Decisions/Models; Systura Decisions/Entities.
- **Chosen alternative:** Systura is the family, Systura Decisions the existing
  requirements/decisions/qualities protocol, and Systura Entities the independent
  entity-model protocol. Use “a Systura Entities model” for clarity.
- **Rationale:** The user accepted Entities rather than Models to distinguish subject
  matter; both protocols otherwise describe models in the general sense.
- **Consequences:** Shared naming joins no lifecycle or authority. Keep technical
  paths, IDs, commands, and tool names unchanged within that naming decision.
  Task 020 separately selects the Decisions path migration; it proposes
  `systura/entities/` for later storage design, not an implemented Entities store.
  No Entities implementation or cross-protocol integration is implied.

## 4. Version the whole model (EM-D4)

- **Subject:** Unit of versioning.
- **Alternatives:** Whole-model revisions; independent record revisions with a manifest.
- **Chosen alternative:** Review the model header, entity definitions, outgoing
  links, and local vocabulary as one unit. Entities have no independent revisions.
  A model revision preserves materially unchanged meaning, not byte-identical text.
- **Rationale:** The user selected whole-model versions, then clarified that these
  must use Decisions-style material revisions, not immutable snapshot numbers.
- **Consequences:** A material entity change can advance the whole-model revision.
  Non-material edits may retain it. Exact citations require retained Git occurrence
  context. No separate publication operation or tool implementation is introduced.

## 5. Identify versions with model-local numbers (EM-D5)

- **Subject:** Numbered material revisions and exact historical references.
- **Alternatives:** Material revision numbers with Git occurrences; immutable
  snapshot numbers; content digests.
- **Chosen alternative:** Use Decisions-style material revisions at model scope.
  Start at 1; use positive decimal integers without leading zeroes. Allocate above
  all retained allocations after materiality review; never reuse a number for
  materially different meaning. Non-material edits may retain a revision. Working
  and staged differences from HEAD are pending. Authorized Git commits record
  changes. Exact retrieval requires a full retained, reachable commit ID and a
  matching model ID/revision; revision-only retrieval returns retained occurrences.
- **Rationale:** The user selected readable numbers and explicitly corrected the
  assistant's assumption that numbers must identify immutable exact content.
- **Consequences:** Different models have independent sequences. Equal numbers do
  not prove byte equality or completed review. Non-material text differences alone
  are not allocation conflicts. Report materially conflicting allocations and missing
  history without silent selection, substitution, or citation renumbering. EM-D6
  supplies materiality rules; lifecycle, reconciliation, reference syntax, and storage
  remain open. No Decisions runtime dependency or separate publication step is introduced.

## 6. Classify changes by meaning and identity (EM-D6)

- **Subject:** Model change classification.
- **Alternatives:** Every text change; edit size or importance; asserted meaning
  with a separate identity-continuity check.
- **Chosen alternative:** Changed assertions, membership, or interpretation require
  a material revision. Changed model/entity identity requires a new ID at that scope.
  Expression-only changes may retain a revision after review. Apply EM-D6's table
  and boundary cases, including corrections, Unknown resolution, source locators,
  regeneration, mixed edits, and unresolved classification.
- **Rationale:** The user adopted the proposed rules. Models are evolving descriptions,
  not established Decisions choices that must always be replaced when materially changed.
- **Consequences:** Semantic review is required; edit size and structural validity
  cannot supply it. Retirement/restoration remain separate, unresolved lifecycle rules.
