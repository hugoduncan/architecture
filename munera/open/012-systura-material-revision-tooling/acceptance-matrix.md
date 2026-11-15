# Acceptance matrix — R19–R27 (S7)

Evidence, not approval. Test files are `tests/test_systura_<file>.py`; names omit `test_`.
"Smoke" = S7 pass 3 read-only smoke at H=da691bf; "Preserve" = S7 pass 4 diff check
(both in implementation.md). Full-suite evidence: see implementation.md S7 passes.

## R19 — numbered definitions and pinned relationships

| Criterion | Evidence |
|---|---|
| Split reviewable reference at final @ | catalog: `ids_containing_at_split_at_final_at`, `pinned_edges_keep_logical_target_and_pin_separately` |
| Accept pinned + unpinned; report every missing basis | catalog: `unpinned_reviewable_link_is_explicit_incomplete_diagnostic`; graph: `validate_counts_and_incomplete_pins` |
| Reject bad/duplicate markers, malformed pins, wrong kinds, duplicate triples, fenced pseudo-edges | catalog: `revision_markers`, `malformed_pins_and_pins_on_unreviewable_kinds`, `target_and_endpoint_validation`, `catalog_identity_rules`, `fenced_and_prose_pseudo_assertions_are_inert`, `symlinked_definition_is_rejected`, `index_rows_outside_canonical_locations_are_never_read` |
| Refines: multiple parents accepted; pinned/wrong-kind/self/cyclic rejected incl. cross-entity/archive; dependency cycles distinct | catalog: `refines_multiple_parents_across_entities_and_archive`, `refines_rejections`, `refines_cycle_across_entity_and_archive_is_rejected`, `dependency_cycles_are_not_refinement_cycles` |
| Failed build keeps prior index; check non-writing, detects drift | catalog: `invalid_working_catalog_fails_with_input_state_and_preserves_index`, `check_detects_drift_without_writing`, `check_both_states_is_read_only`, `build_preview_reports_content_and_leaves_prior_bytes` |
| Adopted repo read unchanged; task records counted separately | catalog: `adopted_repository_parses_without_writes`; Smoke (273 edges, 46 incomplete-pin incl. task D25–D32); Preserve |

## R20 — current revision and retained occurrences

| Criterion | Evidence |
|---|---|
| Basis-only edit retains N, both states returned; exact commit gives historical path/content after moves | history: `same_number_states_all_returned_with_exact_selection`, `exact_commit_selection_returns_each_state_path_after_move`, `historical_move_and_archive_keep_lineage` |
| Rebase/merge/cherry-pick keep identity | history: `rebase_and_merge_keep_unchanged_revision_identity`, `cherry_pick_retains_number_in_same_group`, `independent_roots_and_their_numbered_merge` |
| Current from definition despite higher allocation elsewhere | history: `current_from_definition_despite_higher_side_branch_allocation`, `current_head_selection_of_uncommitted_id`; status: `higher_valid_pin_and_current_marker_rollback_are_stale` |
| Pre-numbering ancestry not converted; malformed numbered not skipped | history: `unnumbered_sibling_stays_prehistory_and_mixed_merge_fails`, `catalog_corruption_is_invalid_retained_catalog`, `incomplete_index_is_not_prehistory`, `prehistory_and_empty_model_are_distinct_from_corruption`, `actual_repository_resolves_revision_one`; Smoke (D4 2 occurrences) |
| Squash: retained ref works, lost state fails; distinct absent/mismatch/unknown; shallow/replace rejected | history: `squash_retains_only_reachable_states`, `error_codes_remain_distinct`, `missing_retained_object_is_history_unavailable`, `shallow_and_grafted_history_are_unavailable`, `replace_objects_are_ignored` |

## R21 — direct pin freshness

| Criterion | Evidence |
|---|---|
| A→B→C propagation/stop | status: `direct_staleness_stops_and_material_revision_propagates` |
| Both kinds, missing pins, retired endpoints, future mismatch, rollback, cycles, pending, missing history | status: `both_kinds_reported_separately`, `missing_pins_unassessed_with_incomplete_diagnostics`, `retired_endpoints_are_lifecycle_not_status`, `committed_retire_allocation_makes_incoming_pins_stale`, `unpinned_edges_with_retired_endpoints_are_unassessed`, `pending_retire_is_pending_until_committed`, `unretained_future_pin_is_edge_identifying_error`, `higher_valid_pin_and_current_marker_rollback_are_stale`, `dependency_cycles_are_reported_directly`, `new_uncommitted_endpoints_are_pending`, `prepared_pending_target_revision_is_pending_not_error` |
| No approval status; adverse prose uninterpreted | status: `adverse_prose_is_not_interpreted_and_no_mutation`, `entry_fields_and_selected_versus_committed_revisions` |
| Malformed/unavailable basis → edge-identifying error | status: `unretained_future_pin_is_edge_identifying_error`, `error_precedes_pending`; conflicts: `status_reports_edge_identifying_error_before_pending`, `status_blocks_pin_identity_distinct_from_current_target` |
| No mutation/assessment access | status: `adverse_prose_is_not_interpreted_and_no_mutation`, `historical_event_files_do_not_affect_freshness` (committed malformed event JSON: head/working results unchanged, bytes unchanged) |

## R22 — explicit authoring and publication

| Criterion | Evidence |
|---|---|
| Preview writes nothing; apply refuses changed HEAD/refs/index/files; writers serialized | authoring: `preview_writes_nothing_and_apply_publishes_through_journal`, `source_only_staged_only_and_ref_only_changes_invalidate`, `new_untracked_definition_invalidates`, `contention_and_remaining_journal_refuse_without_writing`, `allocating_writers_refuse_contention_and_remaining_journal` (apply-revision, init-marker, maintain retire/change: `writer-busy`/`recovery-required`, bytes/index unchanged); revision: `edit_after_preview_is_stale`; pin: `source_edit_after_preview_is_stale`, `target_edit_after_preview_is_refused` (`invalid-pin` `target-pending`, D1 unchanged) |
| No target default; pending targets refused; bad edges/kinds rejected; pin-only keeps N | pin: `missing_affirmation_classification_and_bad_revision_are_usage`, `target_must_be_committed_current_revision_and_not_pending`, `missing_edge_and_unknown_ids`, `duplicate_selected_edge_is_rejected`, `preview_writes_nothing_and_apply_pins_only_that_line`, `pending_non_material_source_edit_is_pinned_as_reviewed` |
| Other-ref + pending allocations respected; no double allocation | revision: `allocates_above_other_retained_branch`, `allocation_on_other_ref_after_preview_is_stale` (other-ref `Revision: 2` commit after preview → `stale-preview` `inputs`, no write/journal; fresh preview allocates 3), `repeated_preparation_requires_explicit_prepared_number`, `prepared_number_cannot_adopt_retained_allocation`, `staged_marker_above_prepared_is_rejected`; pin: `prepared_revision_must_exceed_retained_allocation` |
| Invalid proposal no writes; interrupted recoverable; recovery refuses later edits/contention | authoring: `invalid_working_catalog_blocks_preview_and_apply`, `interrupted_build_is_recovered_by_maintenance_recover`, `later_edit_refuses_recovery_and_keeps_journal`; maintain: `recovery_cannot_interrupt_live_transaction_owner` (hand-written journal; subprocess `recover --apply` refused `writer-busy` under lock, then restores) |
| Reported conflicts block; no equivalence claim | revision: `any_reported_conflict_for_id_blocks_allocation`; pin: `source_target_and_prior_pin_identities_block`, `prepared_number_blocks`; init: `any_known_conflict_for_id_blocks`; conflicts suite (input validation only — no discovery; `structure_commands_validate_but_do_not_block`, `recover_validates_conflict_input`) |

## R23 — navigation and lifecycle

| Criterion | Evidence |
|---|---|
| Rename/move preserves pins/identity incl. archived; citations intact | maintain: `rename_and_move_repair_pinned_labels_and_keep_edges_fresh` (token CLI change title+path; active/archived `[A@1 — New]`, `Revision: 1` kept, both edges `fresh` after commit), `title_change_repairs_typed_labels_including_retired_sources`, `move_rebases_self_links_and_preserves_ordinary_label` (token CLI change path; self link and `notes.md` custom label rebased, `Revision: 1` kept); navigation: `pinned_labels_keep_number_while_title_and_path_are_repaired`, `archived_source_pins_survive_target_rename`, `version_pinned_markdown_citation_is_not_retargeted` |
| Retire/restore distinct revisions; pins not advanced | maintain: `retire_and_restore_allocate_lifecycle_revisions_through_commits`, `lifecycle_allocation_exceeds_retained_revisions`, `retire_and_restore_leave_incoming_pins_unadvanced_and_stale` |
| Collisions, missing old index, malformed, unsupported Markdown, symlink, nonmutation, interrupted, recovery | maintain: `cli_change_rejects_collisions_and_invalid_destinations`, `cli_old_index_repair_rebases_links_and_is_idempotent`, `cli_missing_old_path_rejected`, `cli_malformed_catalog_rejected`, `reference_style_affected_links_fail`, `angle_bracket_destination_rejected` (token CLI `retire`, `invalid-maintenance`, no writes), `cli_symlinked_definition_rejected`, `cli_preview_apply_and_idempotent_reindex`, `recovery_cannot_interrupt_live_transaction_owner`, `recovery_rejects_absolute_and_git_metadata_paths`; navigation: `unsupported_local_destinations_fail_instead_of_changing_meaning`; authoring: `interrupted_build_is_recovered_by_maintenance_recover`, `later_edit_refuses_recovery_and_keeps_journal` |
| Reindex idempotent; sorted logical TSV, diagnostics, no pin column | maintain: `reindex_capture_and_idempotence`, `reindex_idempotent_after_prepared_lifecycle_transition`, `reindex_pending_projection`; catalog: `check_detects_drift_without_writing` |

## R24 — interface replacement

| Criterion | Evidence |
|---|---|
| Hex in ID@N rejected, no SHA fallback; full commit separate | review: `former_event_commands_are_usage_errors_and_leave_historical_json_untouched` (`resolve A@<sha>`); history: `same_number_states_all_returned_with_exact_selection` |
| Old assess/check/report/history-without-ID rejected | review: same test |
| Event files ignored/untouched | review: same test (malformed JSON); status: `historical_event_files_do_not_affect_freshness`; maintain: `assessment_json_and_generated_links_do_not_redirect_replacements`; Preserve (11 JSON zero diff) |
| Envelope identifies repo/state/scope/effect; misses empty; errors structured; independent caller | graph: `title_search_is_literal_casefolded_and_misses_succeed`, `usage_errors_are_structured`, `complete_graph_reconstructs_nodes_edges_and_locations`; catalog: `usage_and_root_errors_are_json_exit_2`; authoring: `invalid_state_options_and_missing_inputs_exit_2_with_json`, `malformed_requests_with_valid_tokens_are_usage_without_writes`; maintain: `retire_and_restore_leave_incoming_pins_unadvanced_and_stale` (literal retire/restore preview/apply scopes) |
| Help identifies repository, selected state, scope, read/preview/write effects | manual (T12, 2026-11-14): `python3 scripts/systura_{review,relationships,maintain}.py --help` each exit 0; all state `--root ROOT`, JSON-on-stdout, exit 0/2. review: header lists read-only (no writes) commands current/resolve/history/status/find/node/graph/validate, `--state` default `head` (status `working`), resolve/history retained history; preview-* write nothing; apply-pin/apply-revision/init-marker write working-tree files under lock/journal; per-command scope (ID/--all/query). relationships: `check [--state]` read vs `build` preview/`--apply` publish. maintain: selected state always working tree (no `--state`), previews by default (no writes), apply writes working-tree files only, `--apply --preview --token` |
| Root selection, exits, no stage/commit/service/deps/bulk approval | authoring: `wrong_root_and_operation_fail`, `documented_examples_run_end_to_end`; history: `reads_do_not_mutate_repository`; manual: scripts import stdlib only (`grep ^import scripts/systura_*.py`), Smoke index sha unchanged |

## R25 — conformance

| Criterion | Evidence |
|---|---|
| Matrix + full suites complete | this file; implementation.md full-suite records |
| Independent consumer | graph: `complete_graph_reconstructs_nodes_edges_and_locations`, `node_adjacency_both_directions_and_content` (subprocess JSON only) |
| Actual repo reads; missing task pins honest | Smoke; history: `actual_repository_resolves_revision_one`; catalog: `adopted_repository_parses_without_writes` |
| Material/non-material, pending, unnumbered ancestry, archives, exact occurrences | status: `direct_staleness_stops_and_material_revision_propagates`; revision: `non_material_retains_committed_marker_as_no_op`; history suite |
| No change to assessment JSON / unresolved links / meaning; runtime ≠ semantic | Preserve; semantic review is human acceptance (pending) |
| Protocol/model/usage reconciled; unsupported stated | docs updated S7 pass 1–4; unsupported: conflict discovery, semantic equivalence, materiality truth, transitive staleness |

## R26 — discovery

| Criterion | Evidence |
|---|---|
| Exact ID active/retired/isolated; literal casefolded search | graph: `exact_id_retrieves_active_retired_isolated_and_unknown_fails`, `title_search_is_literal_casefolded_and_misses_succeed` |
| Content + both directions, kinds, pins, unassessed, Refines | graph: `node_adjacency_both_directions_and_content` |
| Miss vs invalid vs unknown vs pending, subprocess | graph: `invalid_catalog_fails_with_attributed_state` (find/node/graph, head and working), `pending_new_id_is_absent_from_head_but_found_in_working`, `empty_valid_model_exports_empty_arrays_but_missing_model_fails`; capture: `every_race_between_capture_and_recheck_fails` (in-process, between `read_capture`/`recheck`) |

## R27 — graph export

| Criterion | Evidence |
|---|---|
| Reconstruct nodes/edges/locations, isolated/retired/cross-entity, kinds, pins, Refines | graph: `complete_graph_reconstructs_nodes_edges_and_locations` (incl. second-entity node + cross-entity Refines) |
| Single state, pending disclosed, no substitution | graph: `selected_state_never_mixes_pending_content` |
| Malformed/missing endpoint/race fail; empty valid → empty arrays | graph: `refines_cycle_and_unknown_endpoint_fail`, `empty_valid_model_exports_empty_arrays_but_missing_model_fails`; capture: `every_race_between_capture_and_recheck_fails` (in-process, between `read_capture`/`recheck`) |
| Deterministic; bytes unchanged; no approval annotation | graph: `complete_graph_reconstructs_nodes_edges_and_locations`; Smoke (repeat bytes identical, index/JSON sha unchanged) |
