# Project decisions

## P1 — Require explicit positional Decisions selection

- Subject: public invocation of the existing Decisions CLI operations.
- Alternatives: implicit default; protocol option flag; required positional protocol
  argument; immediate consolidation into a new executable.
- Choice: require `decisions` after global options and before the operation on all
  three existing entry points. Reject unscoped and unsupported protocol operations
  before repository admission. Keep informational help available without a protocol.
- Rationale: make protocol selection explicit in the form selected by CLI-D3 without
  expanding this task into executable consolidation or Entities implementation.
- Consequences: breaking invocation syntax; all maintained callers must migrate.
  Existing operation semantics and result contracts remain unchanged. This is only
  part of CLI-D3 delivery, not a competing choice of separate protocol CLIs.
- Source: user request for explicit Decisions scope; exact positional grammar and
  no-alias policy are selected task-design choices, not separately quoted user choices.
- Model status: CLI-D3 governs the shared-CLI direction. The concrete transition is recorded as
  [CLI-D4](../../../systura/decisions/systura-cli/decisions/archived/CLI-D4-require-explicit-decisions-selection-on-current-entry-points.md),
  revision 1. CLI-D3 is unchanged. Related to links identify CLI-D2/D3 context;
  no review pins or approval claims were added.

## Reconciliation and component obligations

Preserve CLI-D2 operation semantics, CLI-R16 prototype maturity, and EM-D1 protocol
independence. Review affected maintained model descriptions and guidance; preserve
historical task evidence, unassessed pins, and the result marker `systura/2`.
No new component is selected. If implementation introduces one, record the decision
and model the component before completion. Do not treat historical DCLI/SCLI trial
models as current runtime evidence or silently rewrite their retained meanings.
