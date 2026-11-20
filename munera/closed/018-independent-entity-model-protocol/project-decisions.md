# Project decisions

These choices govern the independent protocol. EM-D1, EM-D3–EM-D22, and D34 record them in its
Systura development description; recording them does not implement the protocol.
Further retained entity/link choices are reviewed in carry-forward-review.md.

- [Protocol boundary, identity, and naming (EM-D1, EM-D3, D34)](project-decisions/boundary-and-naming.md).
- [Revisions, materiality, and lifecycle (EM-D4–EM-D7)](project-decisions/revisions-and-lifecycle.md).
- [Historical retrieval (EM-D8)](project-decisions/retrieval.md).
- [Replica reconciliation (EM-D9)](project-decisions/reconciliation.md).
- [Reference syntax (EM-D10)](project-decisions/references.md).
- [Storage layout and authority (EM-D11)](project-decisions/storage.md).
- [Fixed-column indexes (EM-D12)](project-decisions/indexes.md).
- [Model and entity fields (EM-D13)](project-decisions/record-fields.md).
- [Model-local vocabulary (EM-D14)](project-decisions/vocabulary.md).
- [Headed relationship entries (EM-D15)](project-decisions/relationships.md).
- [Identifiers and managed paths (EM-D16)](project-decisions/identifiers-and-paths.md).
- [External repository context (EM-D17)](project-decisions/external-citations.md).
- [Closed initial relationship set (EM-D18)](project-decisions/relationship-boundary.md).
- [Scoped read-only discovery (EM-D19)](project-decisions/discovery.md).
- [Previewed maintenance (EM-D20)](project-decisions/maintenance.md).
- [Validation categories and evidence (EM-D21)](project-decisions/validation.md).
- [Independent specification publication (EM-D22)](project-decisions/publication.md).

The [CLI source-model trial](implementation/cli-model-trial.md) applies the selected
protocol to existing software abstractions. It selects no new protocol rule or CLI
architecture. Trial-specific scope and granularity are recorded in task decision 5.

The [whole-CLI trial](implementation/whole-cli-model-trial.md) applies independent
model identity to DCLI and preserves SCLI. Task decision 6 records this modeling
choice; no new protocol rule or CLI architecture change is selected.

The [closure review](closure-review.md) found no new governing protocol choice needed.
The pass adds acceptance evidence and current navigation/status, not new requirement
or decision assertions. Addresses pins remain unchanged.
