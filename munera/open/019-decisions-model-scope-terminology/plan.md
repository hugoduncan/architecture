# Implementation plan

## Approach

Implement the stable [design](design.md) and D35. The compatibility choices and
[design follow-ups](design-steps.md) are complete. This plan replaces the task-creation
plan; it does not reopen those choices or claim migration completion.

Use the [interface inventory](design/interfaces.md) for producers, consumers, and
input boundaries; [source rules](design/retained-reads.md) for declaration parsing
and history; [document inventory](design/documents.md) for maintained versus
historical text; and [preservation cases A–C](design/preservation.md) for evidence.
Project decisions 1–5 and task decisions 1–4 remain authoritative task choices.

### Key decisions and controls

- Make one coordinated breaking result change to `systura/2`. Rename grouping
  attributes and keys to `model`; change the shared envelope for all non-help
  results, including errors, preview, apply, and recovery. Update bundled consumers
  in the same slice. Do not release a mixed producer/consumer state or add aliases.
- Keep full payload validation in the viewer service. Reject legacy/dual grouping
  keys there, including equal dual values. The browser checks result admission and
  error-evidence eligibility; it does not become a second full schema validator.
- Keep request version 1, conflict-file and journal formats, saved-preview request
  extraction, token checks, CLI operations, six viewer reads, and HTTP routes unchanged.
- Implement optional Entity/Model recognition in the existing catalog parsing
  path. Apply it to current, archived, retained, and preparation paths. Preserve
  exact source bytes, path authority, and the distinction between Subject and model.
- Preserve directories, grouping values, IDs, revisions, targets, pins, lifecycle,
  occurrence identity, pending detection, and authority boundaries. No new software
  component is planned. Record any necessary new component as a Systura decision
  and modeled entity before implementing it; do not introduce general refactoring.
- Review each governing documentation edit for materiality. Non-material edits
  can retain revisions but remain pending until committed. Do not alter pins,
  invent approval, or suppress pending state to make the migration appear clean.

## Slice order

### 1. Capture baselines and the edit boundary

Record the pre-change tool commit and runnable test commands. Use existing fixture
helpers to construct a real Git catalog with active/retired records, multiple models,
cross-model links, retained states, and a pending variant. Capture old-tool results
and storage/staging evidence before changing code. Reuse the identical fixture
commits with the new tools; do not compare different edited repository states.
Prepare the documentation edit manifest from the completed inventory. Include a
real-repository baseline of ID/model/path fields, type-index layout, archived
source bytes, and file inventory for the later manifest comparison.

Exit: repeatable case-A/C baselines and an explicit allowed-edit boundary.
Captured in [baseline](baseline/README.md) and the
[documentation edit manifest](documentation-edit-manifest.md). Slices 2 and 3 are now complete. Slice 4 has updated the root protocol and
standalone copy, plus the independent index, glossary, navigation, attachment, and
relationship guidance. Grouping terminology in 19 active definitions is now updated. VIEW-D30 now replaces VIEW-D7’s explicit result-version choice; VIEW-D7 is retired
at revision 2. Case A now passes through the repeatable public-CLI replay. Case-C fixture maintenance now passes. The real-repository comparison now passes through `verify-repository.py`, including exact index bytes and pre-existing archive hashes. Browser smoke and regression now pass (124 pure viewer tests and 426 Python tests). Next: final audit. Case B now passes with real Git staging, pending-edge, title/index, and exact-state retrieval checks. The result reference is written and linked. Maintained
usage examples and extraction-workflow terminology are updated; contract links
and producer schema pointers now use the maintained reference.

### 2. Enforce optional source declarations

Add bounded recognition and validation under the specified Markdown rules, with
line/location diagnostics. Test supported forms, repetition, conflicts, malformed
values, and excluded prose/code/quotes. Exercise all catalog-loading paths and
retain existing history/adoption/capture failure behavior. This slice need not
rename result fields or change the envelope.

Exit: valid legacy and preferred source forms work; invalid declarations fail
without rewriting source or adding a required field. Completed in slice 2;
see implementation notes for verification.

### 3. Migrate the complete result and viewer boundary

Rename internal grouping metadata, graph/current/find projections, and historical
metadata together with the shared result marker, service validators, browser reads,
presentation, controls, and executable fixtures. Preserve tuple positions, sorting,
local filtering, integer transport, and same-model maintenance restrictions.
Cover the complete interface inventory, not only the viewer's six-read subset.

Exit: bundled producers and consumers agree on `systura/2`; rejection and unchanged
input-boundary tests pass. No transitional result compatibility mode remains.
Completed; focused verification is recorded in implementation notes. Full browser
and regression evidence remains in slice 5.

### 4. Align maintained protocol and usage documentation

Update the root protocol and standalone skill copy, independent development model,
active definitions, workflow instructions, and usage guides by document role.
Create `systura/systura-cli/result-contract.md` for the complete current envelope
and operation payloads, with links from the four named maintained entry points
and schema pointers in the three producer modules. Check current code and CLI-D1,
not only frozen task-012 plans, when documenting unchanged mechanics.

Exit: current guidance agrees; historical evidence and actual entity meanings
remain intact. The edit manifest records materiality and any allowed title/index edits.

### 5. Prove preservation and bounded integration

Complete separate evidence for unchanged projection (A), reviewed source/indexed
metadata edits and pending states (B), and stored paths/indexes/maintenance (C).
Use table-driven parser/contract tests, real Git history and preservation fixtures,
existing HTTP-policy coverage, pure viewer tests, and one or two affected-flow
browser smoke checks. Follow VIEW-D21; do not add one browser test per clause.

Run focused Python modules with `python3 -m unittest discover -s tests -p
'<module_filename>.py'` and viewer logic with `node --test viewer/tests/*.test.mjs`.
Run the existing Python regression in the foreground with
`python3 -m unittest discover -s tests -p 'test_systura*.py'`; use a supported
Chromium executable (`CHROMIUM` override if needed). Record failures, unavailable
checks, commands, and evidence limits rather than claiming unrun coverage.

Exit: preservation comparisons and compatibility checks pass; regression results
and any blockers are explicit.

### 6. Audit and hand off

Audit entity/entities and `systura/1`, including hidden workflows. Classify retained
hits using the document inventory. Resolve stale active grouping terms, then record
acceptance evidence and limits in `implementation.md`. Update orientation only to
reflect implemented behavior. Leave closure and approval to the later review.

## Risks

- Declaration checks can expose existing invalid current or retained catalogs.
  Report state/commit context; do not weaken validation or rewrite retained sources.
- Required-field checks alone admit dual keys. Add explicit grouping-key rejection
  while preserving unrelated extra-field handling.
- Combined source/code comparisons can hide false pending changes. Keep cases A–C
  separate and normalize only result marker and grouping-key names in case A.
- Global replacement can change domain meaning or historical evidence. Use the edit
  manifest; preserve archives, mixed-document historical sections, and task 018.
- Browser regression is slow and environment-dependent. Use focused checks first,
  preserve the existing suite, and report any incomplete run.
- Active definition edits can reveal material changes. Apply existing revision rules;
  do not assume terminology alone proves non-materiality.

No design blocker is known. New conflicts with the frozen scope require a decision,
not an implicit expansion of this plan.
