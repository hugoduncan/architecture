# Steps

- [x] Close task 017 as superseded and remove it from the open plan.
- [x] Create this task with independent protocol scope and decision artifacts.
- [x] Review prior choices and record their model-local application.
- [x] Replace R29 explicitly; add separate-model and lifecycle requirements.
- [x] Settle model boundary, semantic model IDs and fully prefixed entity IDs.
- [x] Review model examples against identity and scope rules; readable model prefixes
  keep repeated local suffixes separate. This is design review, not tool conformance.
- [x] Adopt Systura family naming: Decisions and Entities, without technical migration.
- [x] Select whole-model material revisions covering header, entities, links, and
  local vocabulary; no independent entity revisions (EM-D4).
- [x] Select Decisions-style model-local revision numbers, pending edits, retained
  Git occurrences for exact content, and material allocation-conflict reporting (EM-D5).
- [x] Adopt meaning-based materiality rules, separate model/entity identity checks,
  and boundary cases (EM-D6).
- [x] Adopt whole-model retirement/restoration with revision advances and no separate
  entity retirement lifecycle (EM-D7).
- [x] Adopt Decisions retrieval mechanics at whole-model scope, including exact
  resolve and explicit incomplete-history failure (EM-D8).
- [x] Adopt explicit replica reconciliation, whole-result review, and errors for
  identity/material allocation conflicts; no automatic repair operation (EM-D9).
- [x] Adopt ID-at-model-revision citations with separate exact-commit context and
  bare full IDs for model-local links (EM-D10).
- [x] Select Markdown/derived-TSV layout under `systura/entities/`, model-local
  vocabulary, and whole-directory retirement (EM-D11).
- [x] Select fixed-column UTF-8 TSV catalogs, relation tokens, empty non-part-of
  key fields, uniqueness, and consistency rules (EM-D12).
- [x] Select fixed Markdown model/entity fields, optional metadata, and substantive
  partial-definition rules (EM-D13).
- [x] Select typed model-local vocabulary sections, substantive entries, and
  category-specific key resolution (EM-D14).
- [x] Select headed source-owned relationship entries with optional scope/condition
  prose and existing link identities (EM-D15).
- [x] Select ASCII key/local-ID tokens and exact managed paths without silent
  normalization (EM-D16).
- [x] Require explicit external repository context, with consumer-selected packaging
  and no implied access permission (EM-D17).
- [x] Close the initial relationship set to six types; reject unknown tokens and
  keep unsupported modeling needs explicit in prose (EM-D18).
  This selection did not implement tooling; authored trial models now exist.
- [x] Select scoped read-only discovery, explicit repository/state, deterministic
  literal search, and catalog-error behavior (EM-D19).
- [x] Select preview/apply maintenance, semantic-review boundaries, reindex safety,
  and bounded navigation repair (EM-D20).
- [x] Separate structural, change/history, and semantic validation with scoped
  evidence and explicit incomplete outcomes (EM-D21).
- [x] Adopt modular standalone publication and authority boundaries (EM-D22), with
  explicit gap review and evidence-scoped acceptance review.
- [x] Write the standalone entry and subject documents; preserve selected rules
  and surface governing gaps/conflicts for separate decisions.
- [x] Add independently usable language, model-boundary, lifecycle, and negative examples.
- [x] Build EM-R1–EM-R3 and task-acceptance coverage matrix with scoped evidence.
- [x] Update entry points after documents exist and complete the development description.
- [x] Review the specification and requirement satisfaction without tooling claims;
  keep unresolved findings visible and defer affirmative Addresses review until then.
- [x] Decide task closure.
  User authorized closure and commit after the passing specification review.
  Task moved to munera/closed/; verification limits and unassessed pins remain.
- [x] Trial the published protocol on scripts/systura_cli.py with a bounded source model.
  SCLI has 14 entities and 21 relationships. Structural checks and scoped semantic
  review passed; change/history validation remains incomplete. See
  [trial evidence](implementation/cli-model-trial.md). SCLI revision 1 is recorded in ea906f1.
- [x] Build independent DCLI whole-CLI model from all three public commands and shared services.
  29 entities and 90 relationships cover 21 command names and 13 source modules.
  SCLI model files remain unchanged; both models are recorded in ea906f1.
- [x] Check DCLI structure and source coverage; review semantics and record protocol findings.
  Independent review found two inaccurate source claims; both are corrected in DCLI
  revision 2, recorded in ea906f1. Structural and focused in-memory source checks pass. No independent
  re-review or full history validation is claimed; see
  [correction evidence](implementation/whole-cli-model-corrections.md).
- [x] Complete the specification closure pass: clause-level evidence, independent review,
  current-state cleanup, and a closure-readiness decision with explicit limits.

  Independent specification review passed; its missing evidence-link finding is fixed.
  See [closure review](closure-review.md). Ready for user closure decision; no pins
  published, task move, or commit performed in this pass.
