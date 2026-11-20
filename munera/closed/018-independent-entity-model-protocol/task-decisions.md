# Task decisions

## 1. Close and replace the task instead of expanding it

- **Subject:** Handling changed scope.
- **Alternatives:** Rewrite task 017 as if it always described a standalone protocol;
  close it and create a separate task.
- **Chosen alternative:** Close 017 as superseded and create 018. Reference prior
  artifacts and record carry-forward judgments; do not merge task contents.
- **Rationale:** Munera prohibits scope-changing task merges. The user approved the
  recommended close/create approach.
- **Consequences:** Task 017 is not completed protocol work; its unchecked steps
  are historical. Task 018 has its own acceptance and plan.

## 2. Separate requirement history from the new protocol's scope

- **Subject:** R29 reconciliation.
- **Alternatives:** Silently reinterpret R29; revise it in place across subjects;
  retire it and author a replacement for the independent protocol.
- **Chosen alternative:** Retire R29 at the next material revision and create
  EM-R1 at revision 1 with Replaces. Add EM-R2/EM-R3 for model plurality and
  independent lifecycle. EM-D1 records separation; EM-D3 records the semantic-prefix
  identity choice and replaces the retired UUID choice EM-D2.
- **Rationale:** The old obligation names a Systura entity-model extension. The
  new subject is different and must be explicit.
- **Consequences:** Repair navigation without redirecting logical references to
  EM-R1. No reviewed pins are invented; new Addresses links remain unassessed.

## 3. Settle logical identity before version/storage mechanics

- **Subject:** Design sequence and evidence.
- **Alternatives:** Select file layout first; resolve model boundaries/identity first.
- **Chosen alternative:** Settle model-local boundaries and qualified identity now;
  specify versions, retirement, exact references, and storage next. Use illustrative
  FCA/KAOS cases without running generators or claiming method completeness.
- **Rationale:** A version belongs to a model whose identity and scope must be clear.
- **Consequences:** No automatic extraction, CLI/viewer changes, or implemented
  cross-protocol reference system is implied. The public name is now Systura Entities; its stable development subject/path
  remains entity-model-protocol. No technical migration is selected.


## 4. Consolidate and review before closure

- **Subject:** Publication execution and evidence.
- **Alternatives:** Declare completion from accumulated decisions; publish then review
  independently usable rules and examples.
- **Chosen alternative:** Consolidate selected rules under EM-D22; surface semantic
  gaps/conflicts; add standalone language/boundary/lifecycle/negative examples; map
  EM-R1–EM-R3 and every acceptance criterion to specification/example evidence. Keep
  structural results, semantic review, and unresolved findings separate. Update
  publication claims only after documents exist. Defer closure and affirmative
  Addresses review until specification review.
- **Rationale:** The user adopted the proposed publication pass.
- **Consequences:** No automatic satisfaction or tooling claim. Cross-protocol citation
  embedding is outside the pass. Adoption does not itself publish or commit documents.

## 5. Trial the protocol against the supplied CLI boundary

- **Subject:** Source-model trial scope and granularity.
- **Alternatives:** Declaration inventory; whole-CLI model; bounded responsibility model.
- **Chosen alternative:** Model the supplied scripts/systura_cli.py boundary and selected
  direct collaborators as SCLI, with substantive grouped abstractions.
- **Rationale:** Test the published protocol on source without inventing a larger request
  or requiring one entity per declaration.
- **Consequences:** The working model remains pending. This creates model definitions,
  not new software components or protocol rules. Evidence and limits are in
  [the trial record](implementation/cli-model-trial.md). Whole-CLI coverage is not claimed.

## 6. Keep whole-CLI and shared-boundary models independent

- **Subject:** The user's explicit whole-CLI model request.
- **Alternatives:** Expand SCLI in place; replace it; create an independent broader model.
- **Chosen alternative:** Create DCLI at revision 1 for all three public commands and
  their shared services. Keep SCLI's definition files, boundary, IDs, and revision unchanged.
- **Rationale:** The broader purpose merits independent identity. Keeping both models
  tests model plurality without silently changing the meaning of the earlier trial.
- **Consequences:** DCLI has model-local definitions and relationships, including its own
  treatment of overlapping source. No equivalence or cross-model edges are asserted.
  This describes existing software, not a new implementation component or redesign.
  See [whole-CLI trial evidence](implementation/whole-cli-model-trial.md).

## 7. Classify the CLI model corrections as material

- **Subject:** Corrections from the independent DCLI source review.
- **Judgment:** Both corrections change asserted meaning, while model and entity
  identities continue. Advance DCLI once to pending revision 2 under the existing rules.
- **Consequences:** No new protocol rule or CLI behavior is selected. SCLI and source
  code remain unchanged. See [correction evidence](implementation/whole-cli-model-corrections.md).

## 8. Assess closure at specification scope

- **Subject:** Evidence required to finish task 018.
- **Alternatives:** Treat CLI trials as sufficient; require tooling implementation;
  review the standalone specification against every requirement/acceptance clause.
- **Chosen alternative:** Complete the clause-level specification review. Preserve
  explicit runtime/history limits and leave out-of-scope integration/tooling separate.
- **Rationale:** The task delivers an independent protocol, not an implementation.
  Independent review passed; its missing evidence-link finding is resolved.
- **Consequences:** Ready for the user closure decision. No new governing protocol
  choice, affirmative Addresses pin, task movement, or commit is implied. See
  [closure review](closure-review.md).
