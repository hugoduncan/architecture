# Task 010 acceptance matrix

2026-11-13: implemented, not committed or closed. No live judgments authored.
All automated cases use stdlib unittest and real Git/filesystem state, not mocks.
Names below identify `test_` methods; T = `TypedReviewTests` in
`tests/test_systura_typed_reviews.py`, A = `AssessmentTests`, V = `VersionTests`
in `tests/test_systura_review.py`. Criterion numbers follow each requirement's
Satisfaction criterion bullets in order.

## Requirement evidence

| Criterion | Named cases / verification |
|---|---|
| R11.1 independent dual streams | T.dual_streams_mixed_schema_history_and_no_implicit_approval |
| R11.2 no cross-relation approval/supersession | T.cross_relation_missing_cross_stream_and_cyclic_predecessors_rejected; T.conflicts_precedence_and_per_stream_supersession |
| R11.3 reject relation/outcome/historical assertion errors | T.invalid_schema_relation_outcome_and_historical_assertion_rejected; T.cli_all_commands_and_invalid_requests_before_publication |
| R11.4 endpoints, explanation, outcome retained | T.dual_streams_mixed_schema_history_and_no_implicit_approval; T.cli_all_commands_and_invalid_requests_before_publication |
| R12.1 schema-2 dependency supersedes schema 1 | T.dual_streams_mixed_schema_history_and_no_implicit_approval |
| R12.2 typed/missing/cyclic/cross-stream predecessor rejection | T.cross_relation_missing_cross_stream_and_cyclic_predecessors_rejected |
| R12.3 concurrent tips require explicit resolution | T.conflicts_precedence_and_per_stream_supersession; T.addresses_branch_merge_conflict_and_dropped_evidence |
| R12.4 committed rewrite/delete/merge-drop fails | T.addresses_rewrite_deletion_and_byte_only_mutation_fail_closed; T.addresses_branch_merge_conflict_and_dropped_evidence; A.committing_assessment_rewrite_or_deletion_does_not_revive_old_validity |
| R12.5 interrupted publication/non-overwrite/contention | T.publication_collision_partial_file_and_process_lock_interruption; A.writer_lock_blocks_publication_without_overwriting |
| R12.6 no migration/stage/commit | T.dual_streams_mixed_schema_history_and_no_implicit_approval; artifact verification below |
| R13.1 Unknown/wording/decision changes stale | T.requirement_changes_reconsider_all_sources_without_rewriting_decision; T.decision_title_path_retirement_and_identical_restoration_change_basis |
| R13.2 title/path/retire/restore change basis | T.decision_title_path_retirement_and_identical_restoration_change_basis; V.retirement_and_identical_restore_resolve_from_historical_indexes |
| R13.3 all addressing decisions, including retired | T.requirement_changes_reconsider_all_sources_without_rewriting_decision |
| R13.4 unrelated changes leave currency | T.unrelated_reviews_commits_and_stale_cache_do_not_change_currency |
| R13.5 unchanged decision confirmation isolates reviews | T.requirement_changes_reconsider_all_sources_without_rewriting_decision |
| R13.6 pending/new/dirty/staged/deleted/malformed cannot review | T.pending_staged_new_deleted_and_malformed_endpoints_publish_nothing; V.pending_worktree_staged_and_new_records_are_detected; A.stale_references_and_undeclared_dependencies_are_rejected |
| R13.7 removed/retargeted typed history | T.removed_retargeted_and_never_assessed_edges_remain_discoverable |
| R14.1 all statuses and precedence | T.conflicts_precedence_and_per_stream_supersession; T.report_contract_paths_and_dependency_check_compatibility; T.requirement_changes_reconsider_all_sources_without_rewriting_decision |
| R14.2 shared endpoints independent | T.dual_streams_mixed_schema_history_and_no_implicit_approval |
| R14.3 dependency-only cycle-safe paths | T.report_contract_paths_and_dependency_check_compatibility |
| R14.4 working review visibly non-durable | T.dual_streams_mixed_schema_history_and_no_implicit_approval; A.ignored_assessment_additions_are_not_durable |
| R14.5 retired visible, governance unresolved | T.requirement_changes_reconsider_all_sources_without_rewriting_decision; T.report_contract_paths_and_dependency_check_compatibility |
| R14.6 dependency success scoped, not R10 | T.report_contract_paths_and_dependency_check_compatibility |
| R15.1 legacy invocation, schema-2 writes | T.cli_all_commands_and_invalid_requests_before_publication; full regression command below |
| R15.2 check fields/exits retained | T.report_contract_paths_and_dependency_check_compatibility; A.cli_reports_json_and_exit_status |
| R15.3 history original objects | T.dual_streams_mixed_schema_history_and_no_implicit_approval |
| R15.4 invalid requests do not publish | T.cli_all_commands_and_invalid_requests_before_publication; T.invalid_schema_relation_outcome_and_historical_assertion_rejected |
| R15.5 resolver failures retained | V.rejected cases: `rejects_tags_branches_blobs_and_malformed_or_missing_references`, `ambiguous_object_prefix_fails_instead_of_selecting_commit`, `historical_missing_duplicate_and_mismatched_indexes_fail`, `grafted_history_is_rejected`, `shallow_history_is_rejected` |
| R15.6 stdlib, no automatic stage/commit/approval | T.dual_streams_mixed_schema_history_and_no_implicit_approval; reviewed imports/CLI; no dependency manifests changed |
| R16.1 acceptance mapping | This matrix covers every R11–R15 bullet |
| R16.2 real filesystem/Git/branches/CLI | All T, A, V cases above; no mocked Git |
| R16.3 existing suites pass | Full command below: 103 tests, including 89 existing cases |
| R16.4 independently complete usage | Both revision-tooling.md representations cover relations, schemas, invocation, statuses, durability, exits, older-reader incompatibility |
| R16.5 links/indexes/word limits | Artifact validator and relationship build/check below |
| R16.6 limits remain explicit | Both usage documents, D16, protocol design, and implementation record |

## Reproduction and results

From repository root:

```sh
python3 -m unittest discover -s tests -p 'test_systura_*.py'
python3 scripts/systura_relationships.py build
python3 scripts/systura_relationships.py check
python3 munera/closed/010-systura-relation-aware-review-tooling/verify_artifacts.py
python3 scripts/systura_review.py report
python3 scripts/systura_review.py check
git diff --check
```

Full suite: **103 passed**, exit 0 (136.966s final run). Relationship build/check:
**129 validated**, exit 0 each. Artifact validation counts and final live CLI results
are recorded in implementation.md. `report` exits 0 without `clean`; live `check`
exits 1 with outstanding/pending state. These are not live approvals.

For pass-specific preservation, the validator also accepts `--assessment-baseline
/tmp/task010-assessments-before.json` (a pre-edit SHA-256 manifest, not a repository
artifact). All 11 live JSON files must match, with no additions/deletions.
The task remains open; no repository commits/staging were performed.

## Evidence boundaries

No universal satisfaction, semantic correctness, or measured benefit follows from
these tests. Retired-source governance blocking, normative-support tracking, and
abbreviation repair remain unresolved. Stable-worktree/cooperating-writer and
retained-ancestry limits persist. Link validation checks file targets, not anchors.
