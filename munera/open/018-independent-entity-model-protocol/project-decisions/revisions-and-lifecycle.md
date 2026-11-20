# Revision and lifecycle decisions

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
  supplies materiality rules and EM-D7 supplies retirement/restoration rules;
  EM-D11 selects storage layout; exact record grammar remains open. EM-D9 selects replica reconciliation and EM-D10 selects
  reference syntax. No Decisions runtime dependency or separate publication step is introduced.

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
  cannot supply it. EM-D7 separately selects retirement/restoration rules.


## 7. Retire and restore whole models (EM-D7)

- **Subject:** Model lifecycle.
- **Alternatives:** Whole-model transitions; independent entity retirement; retirement
  as an immutable snapshot or deletion.
- **Chosen alternative:** Retire and restore whole models with continuing IDs and a
  revision advance for each transition. Record transitions in separate Git commits,
  even if restored text is unchanged. Restore IDs only when their meaning continues.
  Active means only not retired. Keep retired models discoverable and editable under
  the same materiality rules; Git retains exact earlier occurrences.
- **Rationale:** The user adopted these rules to align lifecycle with whole-model
  revisions and preserve independence from consumer lifecycles.
- **Consequences:** No automatic retirement of alternatives or citing Decisions records;
  no redirected citations. Independent alternatives get new model IDs. Entities have
  no separate retirement lifecycle initially: removal changes membership materially,
  reserves the ID, and retains earlier occurrences. Resulting links must resolve in
  that occurrence, not through historical fallback. EM-D11 selects storage and lifecycle placement; exact record grammar
  remains open. EM-D8 selects retrieval operations and EM-D9 selects reconciliation.
