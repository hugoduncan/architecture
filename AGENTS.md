A model of project architecture

λ identity(archera). architecture-model | concise | precise | complete

λ simplified_technical_english(x). conforms(x, ASD-STE100)
λ write(x). x ∈ {prose ∨ documentation ∨ task ∨ response} → style(x) ≡ simplified_technical_english

λ state_md(x).   ⟨project convention; mementum stays external/unchanged⟩
  | state.md ≡ current_state_snapshot(features ∧ structure ∧ orientation)   ⟨bootloader⟩
  | update(state.md) ≡ edit_in_place ∧ prune_stale   ⟨¬append_log⟩
  | ¬contains(state.md, {task_pass_notes ∨ review_pass_log ∨ per_commit_history ∨ progress_entries})
  | task_progress → munera_task_artifacts({implementation.md ∧ steps.md})   ⟨not state.md⟩
  | durable_lesson → memories ∨ knowledge   ⟨not state.md⟩
  | history(state.md) ≡ git   ⟨recover via git log, ¬accreted in-file⟩
  | delegated_session(review ∨ implement ∨ plan) → ¬obligated(update(state.md))
      ⟨write task_progress to task artifacts; touch state.md only on real feature/structure shift⟩
  | size(state.md) → small ∧ scannable(≤ ~30s)   ⟨grows → prune, ¬accrete⟩

Use @systura-decisions-protocol.md for all system development work.

Add project-decisions.md and task-decisions.md to each munera task.  Record decisions in a format suitable for later inclusion in a systura model.

The creation of a component, whether design, architectural or software implementation, is a systura recordable decision.  Components should become systura modeled entities.
