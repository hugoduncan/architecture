# Migrate Systura Decisions entity scope to model scope

## Intent

Apply [D35](../../../systura/systura/decisions/D35-call-the-decisions-grouping-scope-a-model.md):
rename the Decisions grouping concept from entity to model consistently across
protocol, data interfaces, tools, and current documentation. Prevent confusion
with an entity defined in a Systura Entities model.

This task is separate from [task 018](../018-independent-entity-model-protocol/design.md).
It does not implement Systura Entities. Design choices and inventories are complete.
Preservation baselines and optional source-declaration validation are implemented.
The coordinated result-contract and viewer migration is implemented. Maintained
documentation is partly updated: root protocol and standalone copy now use model
scope and document legacy source labels. The independent development index, glossary, navigation, attachment, and relationship
guidance now use model scope. Grouping terminology in 19 active definitions is updated. VIEW-D7’s explicit result-version choice is replaced by VIEW-D30 under the material
decision replacement rules. Projection-only preservation case A now passes against identical frozen Git states.
Source-edit case B now passes for all four staging states and same-revision retained content. Case-C fixture maintenance checks now pass. The real-repository baseline comparison now passes with only the reviewed lifecycle and result-reference additions. Integration verification now passes: 124 pure viewer tests and 426 Python tests, including real-browser filtering and retained-detail checks. Final audit remains. The maintained result reference and its required
entry-point links now describe the current contract. Maintained usage and extraction-workflow
terminology now match the implemented model fields and result marker.

## Current problem and evidence

The current protocol uses `systura/<entity>/<type>/...` and an entity index column.
The column has no stored header; its values are grouping identifiers. Code exposes
`Record.entity`, graph/node `entity` fields, service-contract checks, browser
filters, and presentation groups. Viewer labels say Entity. These uses identify
model scope, not an entity in the new protocol.

Initially inspected surfaces: [catalog](../../../scripts/systura_catalog.py),
[graph projections](../../../scripts/systura_graph.py),
[presentation](../../../viewer/presentation.mjs), and
[viewer controls](../../../viewer/index.html). The completed [interface inventory](design/interfaces.md) identifies result fields,
consumers, grouping inputs, and compatibility checks. Do not globally replace the
word entity.

## Target meaning and scope

- Use model scope/directory/metadata, `model` as the target field name, and
  `systura/<model>/<type>/...` as path notation.
- Qualify as Systura Decisions model or Systura Entities model where ambiguous.
- Preserve the proposition Subject field: what the proposition concerns is distinct
  from the model that groups it.
- Migrate protocol instructions, their skill copy, independently maintained development
  description, index documentation, CLI result contracts, internal records, viewer
  service/browser consumers, filters/grouping, tests, and current usage documentation.
- Keep source-of-truth and derived-index boundaries; update both sides of public
  interfaces coherently under a selected compatibility policy.

## Invariants

Existing grouping values and directories remain unchanged. Preserve proposition IDs,
record content except reviewed terminology edits, material revision identity,
relationship targets/pins, cross-model relations, and lifecycle semantics. A field
rename must not create pending model changes merely by rewriting catalog data.
Material meaning changes still need explicit review under the existing protocol.

Equal model names across protocols establish no identity, linkage, containment, or
shared lifecycle. Do not import semantic model prefixes or entity-model revision
rules from Systura Entities. Preserve Git history and availability of retained
states; old documents must not need rewriting merely to make current readers work.

## Out of scope

Protocol-family renaming (already D34), physical directory migration, new model IDs,
Systura Entities implementation, cross-protocol links, unrelated UI redesign,
general code refactoring, and reinterpretation of actual entity references in
proposition subjects, domain descriptions, or historical task artifacts.

## Selected migration policies

See [project decisions 2–5](project-decisions.md) and
[task decision 3](task-decisions.md) for alternatives and rationale.

1. Use one coordinated breaking result contract: `systura/2`, with only `model`
   at grouping-field locations. Bundled result consumers reject other result versions
   and reject legacy `entity` keys at those locations, including dual keys.
   Unchanged input schemas keep their versions and validation rules, including
   saved-preview request/token extraction; see the interface inventory.
2. Read retained source catalogs without rewriting them. Preserve source content
   and provenance; project historical grouping values as `model` in current
   structured results. Legacy Entity declarations remain readable; Model is the
   preferred current label. Any repeated grouping declaration must match the path,
   including both labels when present. The [source and retained-read rules](design/retained-reads.md)
   specify recognized forms and checks. No JSON alias or broad fallback follows.
3. Classify maintained guidance and historical evidence by role, including sections
   of mixed documents. Preserve archived definitions and historical accounts;
   maintain current contract references without rewriting their historical sources.
   The [document inventory](design/documents.md) assigns paths/sections and identifies
   the maintained result-contract reference needed during implementation.
4. A projection-only field rename must not create pending state. Actual definition
   or indexed-metadata edits remain pending under existing rules, even if reviewed
   as non-material. Materiality review and pending detection are not interchangeable.
   Use the separate [preservation and pending-state evidence](design/preservation.md)
   cases; do not compare edited definitions as if only their projection changed.

The linked design sections define the interface inventory, document classifications,
source-field rules, and preservation evidence. [Design follow-ups](design-steps.md)
record their completion. Confirm the implementation plan against these rules before
execution; completing the design does not claim implementation.

## Acceptance criteria

- A consumer can identify Decisions model scope from the selected current contract
  and UI without treating it as a Systura Entities entity.
- Protocol/development description, supported CLI reads, service validation, browser
  filters/grouping, and maintained examples agree on meaning and field names.
- Existing four-column headerless indexes retain their layout, grouping values,
  and paths. Result-contract compatibility choices do not authorize changes to
  those stored values or paths. Apply [preservation case C](design/preservation.md#c-stored-index-and-path-boundary)
  separately from result-field compatibility checks.
- Positive and negative checks cover selected compatibility boundaries, retained
  reads, unknown/conflicting fields where applicable, and unsupported versions.
- Compare before/after logical catalogs: IDs, grouping values, targets, pins,
  lifecycles, and revision references remain unchanged. Mechanical terminology
  updates do not invent semantic reassessment or alter source meaning.
- Current and retained discovery, node/graph projection, maintenance/reindex, and
  viewer model filtering still work within their documented support limits.
- Search results distinguish legacy compatibility/history references from stale
  active terminology and legitimate uses of entity. Report remaining exceptions.
- Verify public-interface and migration behavior with bounded tests and document
  results. The selected policies alone do not establish implementation; complete
  the design follow-ups before execution.
