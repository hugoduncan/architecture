# Approach

Public protocol name: Systura Entities; Systura Decisions is its independent
sibling in the Systura family. Task 020 handles the Decisions path migration;
commands remain unchanged. EM-D11 selects `systura/entities/` with Markdown
definitions, model-local vocabulary, derived TSV indexes, and whole-directory
retirement. Core record and operation rules are selected through EM-D21. EM-D22 selects the
published standalone structure. SCLI/DCLI are authored model data, not an implemented
Entities parser, CLI, or viewer.


1. Close the obsolete Systura-extension task and explicitly replace its requirement.
2. Define the standalone subject and requirements; review the prior choices rather
   than silently inheriting Systura scope or copying task contents.
3. Settle the model boundary, semantic model IDs, prefixed entity identity, and isolation.
4. Use whole-model material revisions (EM-D4) with Decisions-style numbered
   revisions, pending edits, and retained Git occurrences (EM-D5). Apply the adopted
   materiality rules (EM-D6), whole-model retirement/restoration (EM-D7), and
   Decisions-style retrieval (EM-D8), and explicit replica reconciliation (EM-D9).
   Include missing history and rename versus alternative.
5. Apply reference syntax (EM-D10), storage layout (EM-D11), and index format
   (EM-D12), model/entity fields (EM-D13), vocabulary sections (EM-D14), and
   relationship entries (EM-D15), token/path grammar (EM-D16), and external citation
   context (EM-D17), and the closed initial relationship set (EM-D18). Apply
   scoped read-only discovery (EM-D19), preview/apply maintenance (EM-D20), and
   separated validation categories (EM-D21).
   State the selected material-revision rules independently. Do not introduce
   Decisions pins, review ledgers, or runtime dependencies.
6. Execute the adopted [publication pass](design/publication.md): consolidate rules
   into systura-entities-protocol.md and small linked subject pages (EM-D22). Preserve
   authority boundaries; surface governing gaps/conflicts rather than inventing rules.
7. Add standalone language, boundary, lifecycle, and negative examples. Build a
   requirement/acceptance coverage matrix with scoped evidence and unresolved findings.
8. Update entry points after documents exist. Review the specification before
   affirmative Addresses review or task closure. Keep tooling claims and concrete
   cross-protocol embedding outside this publication pass.

## Risks

- Treating model disagreement as invalidity: validate each model in its own scope.
- Identity by code/name/method: use explicit IDs and semantic continuity.
- Copying methods wholesale: FCA/KAOS are sources of models, not required ontologies.
- Accidental protocol coupling: development records are not runtime dependencies.
- Reusing old decisions without context: use carry-forward-review.md.
- Premature implementation: no CLI/viewer or extractor changes in this task.

No commit, generator, model version schema, or protocol implementation is implied
by completion of the task-transition and identity-design work.

## Whole-CLI source-model trial

At the user's request, model all three Decisions CLI entry points and their shared
implementation services, starting from scripts/systura_cli.py. Create independent
model DCLI rather than change SCLI's narrow boundary. Inspect command dispatch and
service contracts, author cohesive entities with local relationships and vocabulary,
derive catalogs, then check structure and review semantic/source coverage. Record
limits in task evidence. Do not change CLI code or introduce Entities tooling. The user subsequently authorized
commit ea906f1, which records SCLI revision 1 and DCLI revision 2.

## Specification closure pass

Build a clause-level EM-R1–EM-R3 and task-acceptance matrix. Check published rules
and standalone examples independently of the CLI trials, and request a read-only
specification review. Separate structural evidence, semantic acceptance, and remaining
limits. Update current entry points/checklist without rewriting historical trial notes
or claiming implementation conformance. Surface governing gaps for user decisions;
do not silently select new rules. Leave Addresses pins unchanged. Record closure
readiness after review; task movement and a commit are not implied by this pass.
