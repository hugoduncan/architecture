# Project decisions

These records distinguish governing choices from task-selected direction. They are
suitable for later Systura recording, but do not themselves update the product model,
allocate proposition IDs, establish approval, or create review pins.

## P1 — Expose Entities through the existing public entry

- Subject: Systura CLI protocol boundary.
- Status: existing governing choice, CLI-D3; not a new decision to duplicate.
- Alternatives: separate executable; implicit protocol inference; explicit protocol group.
- Choice: use `scripts/systura.py ... entities ...` with independent Entities semantics
  and data contracts. Preserve existing Decisions operations and consumers.
- Rationale: common command discovery does not require common protocol authority.
- Consequences: neither protocol's operations require the other's catalog data. Shared
  infrastructure must be checked for protocol-specific assumptions.
- Sources: user request; CLI-D3; task design.
- Model disposition: record only new refinements, not a duplicate CLI-D3. Command
  grammar, result schema, and coordination refinements remain unselected pending the
  contract gate.

## P2 — Keep semantic judgments outside automatic validation

- Subject: Entities review and validation responsibility.
- Status: required protocol constraint, not a newly invented approval policy.
- Alternatives: infer materiality from diffs; require a stored approval ledger; accept
  explicit scoped judgments and report mechanical evidence separately.
- Choice: accept explicit review evidence tied to the assessed occurrence or proposal.
  Report structural and change/history outcomes separately. Missing required evidence
  makes the requested change check incomplete, not implicitly non-material.
- Rationale: structural validity cannot establish meaning, continuity, or approval.
- Consequences: the contract must define review inputs without imposing a mandatory
  stored assessment schema. The CLI cannot authenticate semantic correctness.
- Sources: Entities validation.md, revisions-and-lifecycle.md, and maintenance.md.
- Model disposition: reference existing EM-D6/EM-D9/EM-D21 where appropriate; record
  any new CLI evidence-transport choice after contract review.

## Required later decisions

Before implementation, settle the public command/result contract, Entities coordination
and recovery policy, prepared-change/reindex evidence contract, and component/model
boundaries. Record subject, alternatives, selected choice, rationale, consequences,
and sources for each. Do not extend Decisions-specific CLI-D2 by implication.

Every created architectural or software component needs a decision and a modeled
entity at justified granularity. Inspect UCLI continuity before choosing to revise it;
its current boundary excludes Entities execution. Check retained identity allocations
before creating a new model. Preserve DCLI/SCLI as historical evidence. No new component
or model ID is selected by this task's creation.
