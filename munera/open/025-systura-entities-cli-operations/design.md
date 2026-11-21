# Implement the required Systura Entities CLI operations

## Intent

People and agents can inspect, validate, and maintain Systura Entities models through
the public Systura CLI. Operations preserve whole-model identity, retained occurrences,
local meaning, and unrelated work. They do not depend on Decisions data or imply
semantic approval.

## Readiness

This is an implementation task with a contract-design gate. The protocol defines
operation behavior, but not a complete executable interface. Resolve the bounded
choices in [operation assessment](operation-assessment.md) and review the resulting
contract before implementation. Do not silently resolve protocol ambiguities in code.
The [operation contract](operation-contract.md) now contains draft command and result
selections. Evidence and write-policy contracts remain open; the implementation gate
is still in effect. No implementation or conformance is claimed.

## Context and governing propositions

1. [Systura Entities](../../../systura-entities-protocol.md) and its linked pages
   govern Entities behavior. Task 018 published the specification, not tooling.
2. [CLI-D3](../../../systura/decisions/systura-cli/decisions/CLI-D3-use-one-cli-with-explicit-protocol-command-groups.md)
   selects one public CLI with explicit protocol groups and independent contracts.
3. Task 024 implemented `scripts/systura.py decisions GROUP OPERATION`. The current
   entry rejects Entities. Preserve existing Decisions commands and `systura/2` results.
4. CLI-R16 sets prototype maturity. CLI-R14's predictable-result goal is relevant;
   Decisions proposition and pin requirements do not automatically become Entities rules.
5. CLI-D2 and CLI-D6 describe existing Decisions coordination and guarded routing.
   Their mechanisms are reuse candidates, not an implicit Entities write policy.
6. Model headers, entity definitions, and vocabulary are authoritative. Catalogs are
   derived. Git retains exact occurrences. Definitions remain directly editable Markdown.

## Scope

Implement the complete required logical operation set in the assessment through
`python3 scripts/systura.py [GLOBAL_OPTIONS] entities ...`. Include discovery,
current/history/resolve, model-local entity and relationship reads, structural and
change/history validation, display-name changes, model moves, whole-model retirement
and restoration, and catalog-only reindexing. Include interruption recovery if selected
write coordination requires it.

The contract must distinguish supplied semantic evidence from mechanical checks.
Support reviewed changes prepared by editors without adding a general authoring
service. The contract gate must specify how such changes get their revision checks
and how reviewed membership removals can be reindexed safely.

Keep parsing, identity, storage, lifecycle, and result payloads protocol-specific.
Reuse infrastructure only where it does not require Decisions catalogs or semantics.
No new service, plugin framework, or package installation is required.

## Invariants and ownership

- Use one explicit repository per operation. Each observation uses only its selected
  state's catalogs and content; report the actual state and basis. `current` observes
  HEAD, index, and working states separately and reports their comparison. Change/history
  validation identifies its before/after states and retained-history basis separately.
  History and resolve preserve each occurrence's state and provenance. Ordinary discovery
  still selects HEAD or working content; historical entity reads and relationship
  discovery use an exact occurrence. This rule adds no state selector or operation.
- One model revision covers header, members, source-owned links, and local vocabulary.
- IDs are not names or paths. Never reassign IDs or substitute another occurrence.
- Relationship endpoints and vocabulary resolve within the selected model occurrence.
- Reads and validation do not repair catalogs, allocate revisions, or change definitions.
- Proposed writes require explicit apply, validated results, and preservation of unrelated
  edits. Applied edits remain pending; never stage or commit automatically.
- Lifecycle transitions advance revisions and require separate commits.
- Semantic materiality and continuity come from explicit review, not a diff heuristic.
- Structural success is not semantic adequacy, approval, or requirement satisfaction.

## Exclusions and adjacent work

No viewer integration, graph export, transitive query language, automatic extraction,
semantic-equivalence proof, replica merge/repair, cross-model structural links,
Decisions citation embedding, cross-protocol analysis, or combined-store transaction.
No general model/entity CRUD or separate publication command is required. No network
fetch, cloning, or source-locator access. Generic revision-writing convenience is not
assumed; decide the minimum workflow needed for prepared changes at the contract gate.
Protocol extensions require an explicit scope decision, not incidental implementation.

## Alternatives and selected shape

- Documentation-only guidance cannot satisfy the requested executable operations.
- Read-only tooling is useful but omits specified maintenance; do not call it completion.
- A separate Entities executable conflicts with CLI-D3.
- Select complete logical coverage under the existing public entry, with independently
  specified Entities contracts and incremental implementation after contract review.

## Acceptance

1. A reviewed operation contract maps every assessment row to command syntax, inputs,
   defaults, scope, outputs, errors, and tests. Each open choice has an explicit disposition.
2. Help exposes Entities operations and useful arguments at each selected command level.
   Usage errors and help do not access Git; tests observe access with positive controls.
3. Discovery obeys literal case-sensitive matching, lifecycle defaults, deterministic
   order, explicit model scope, source-owned assertion content, and empty-search versus
   unknown-ID distinctions. HEAD and working reads do not mix states.
4. Current reports committed basis and staged/working pending status correctly. History
   and resolve preserve all occurrence provenance, use each state's catalogs, reject
   ambiguous exact selection, and never substitute content. Exact entity reads and
   relationship discovery use occurrence-local content.
5. Structural checks cover the protocol grammar, paths, catalogs, identities, vocabulary,
   local endpoints, and Part of cycles per key. Model-scoped validation checks collection
   identity uniqueness without claiming unrelated content validation.
6. Change/history checks report before/after basis, allocation, lifecycle, retained-reference
   checks, supplied review evidence, and incomplete checks separately. Missing judgments,
   known conflicts, and unavailable required history cannot produce successful validation.
7. Maintenance defaults to changed-file/diff preview; explicit apply validates current
   inputs and the result. Names/moves preserve IDs; lifecycle advances revisions; reindex
   changes only catalogs and cannot silently drop missing models or unreviewed members.
   Navigation repair is bounded, disclosed, and rejects affected unsupported syntax.
8. Public process tests cover unsafe paths/symlinks, stale or malformed catalogs, unmerged
   states, shallow/grafted history, ignored replacement objects, absent entities/revisions,
   conflicting identities, move collisions, pending transitions, and interrupted writes.
   Verify content, Git index, and HEAD preservation for reads, previews, and rejected writes;
   document any permitted coordination metadata changes separately.
9. Entities-only repositories work without Decisions data. Decisions operations still work
   without Entities data. Existing Decisions/viewer contracts pass bounded regression;
   Entities operations do not change Decisions records except explicitly disclosed ordinary
   navigation repair when a model move affects a supported Markdown link.
10. Maintained usage and result documentation, project decisions, and component models
    match the implemented boundary. Record source/evidence limits and remaining semantic
    review obligations; preserve historical DCLI/SCLI claims. No production-readiness claim.

## Decision and evidence records

See [project decisions](project-decisions.md), [task decisions](task-decisions.md),
[plan](plan.md), and [steps](steps.md). Component creation requires a recorded decision
and an explicit Entities-model disposition before acceptance.
