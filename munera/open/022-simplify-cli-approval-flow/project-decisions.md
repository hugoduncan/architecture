# Project decisions

## P1 — Make preview optional and application direct

- Subject: the Decisions CLI write interaction.
- Alternatives: retain token exchange; hide it in a wrapper; support both publication
  modes; use optional preview and one direct explicit apply.
- Choice: select optional preview and direct `--apply` across ordinary write operations.
  Remove saved-preview/token inputs. Keep explicit semantic judgments and execution-time
  validation, capture rechecks, locking, atomic replacement, and recovery.
- Rationale: authorization comes from adopting policy; a token is not approval.
  One current interface reduces caller bookkeeping and avoids two publication policies.
- Consequences: a preview no longer binds a later write to its earlier inputs. The
  caller must review the current proposed source and target basis. No automatic Git
  publication or permission grant is added. The prototype write interface breaks;
  existing read contracts remain unchanged.
- Source: the user's request for a CLI simplification task following task 021;
  the concrete interaction is the selected task design, not a claimed prior user choice.
- Model status: proposed for the enduring `systura-cli` model during implementation.
  No proposition ID, reviewed pin, or satisfaction claim is allocated here.

## Reconciliation obligations

- CLI-R4 and CLI-R11: materially revise continuing obligations to make preview optional
  and distinguish execution-time checks from cross-invocation reviewed-input binding.
- CLI-D1: its token/two-invocation choice conflicts with P1. Apply decision replacement
  rules, preserving its operation-lock and publication guarantees in the successor.
- D14: review continued applicability of preview-first maintenance and its mandatory
  stable-preview review. Replace an established governing choice if changed; do not
  relabel a material change as editorial or discard unrelated navigation guarantees.
- Task-012 R22/R23/D27/D28: preserve the task's historical allocation and evidence.
  State the new policy's current applicability and any superseded ongoing choice
  explicitly. Do not claim task 012 originally implemented the new flow.
- D39, CLI-R1/R13/R16/R17: preserve authorization boundaries, semantics, maturity, and
  coordination. Review outgoing relationships on changed sources; do not copy pins.

No new architectural or software component is selected. If implementation introduces
one, record that choice and model the component before claiming completion.
