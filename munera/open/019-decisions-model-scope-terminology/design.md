# Migrate Systura Decisions entity scope to model scope

## Intent

Apply [D35](../../../systura/systura/decisions/D35-call-the-decisions-grouping-scope-a-model.md):
rename the Decisions grouping concept from entity to model consistently across
protocol, data interfaces, tools, and current documentation. Prevent confusion
with an entity defined in a Systura Entities model.

This task is separate from [task 018](../018-independent-entity-model-protocol/design.md).
It does not implement Systura Entities. Status: design-first migration task;
compatibility and historical-read choices must be resolved before implementation.

## Current problem and evidence

The current protocol uses `systura/<entity>/<type>/...` and an entity index column.
The column has no stored header; its values are grouping identifiers. Code exposes
`Record.entity`, graph/node `entity` fields, service-contract checks, browser
filters, and presentation groups. Viewer labels say Entity. These uses identify
model scope, not an entity in the new protocol.

Initial inspected surfaces: [catalog](../../../scripts/systura_catalog.py),
[graph projections](../../../scripts/systura_graph.py),
[presentation](../../../viewer/presentation.mjs), and
[viewer controls](../../../viewer/index.html). This is not an exhaustive inventory.
Search all producers, consumers, fixtures, documentation, and public examples before
planning edits. Do not globally replace the word entity.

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

## Choices before execution

1. Public compatibility: coordinated breaking rename, versioned result contract,
   or bounded transition with explicit legacy handling. Decide input/output behavior
   and whether public format markers must change; do not silently emit both keys.
2. Retained reads: how historical definition fields and old metadata are interpreted
   while current outputs use the selected contract. No broad fallback by assumption.
3. Define the maintained-document boundary and treatment of archived definitions;
   distinguish grammar recognition from rewriting historical prose.
4. Specify conflict behavior if both old and new field names are supplied or found
   under a transition policy. Unsupported versions must fail explicitly.

## Acceptance criteria

- A consumer can identify Decisions model scope from the selected current contract
  and UI without treating it as a Systura Entities entity.
- Protocol/development description, supported CLI reads, service validation, browser
  filters/grouping, and maintained examples agree on meaning and field names.
- Existing four-column headerless indexes retain grouping values and paths unless
  a separately justified compatibility change is selected; no incidental migrations.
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
  results. Do not claim implementation until the compatibility choices are resolved.
