# D35 Call the Decisions Grouping Scope a Model

Revision: 1

## Subject

The grouping scope currently named entity in Systura Decisions.

## Alternatives

Keep entity and explain the ambiguity; use subject or project; rename the grouping
scope to model and qualify it by protocol when necessary.

## Chosen alternative

Call this scope a model. Use model scope, model directory, and model metadata in
Systura Decisions; the target field name is `model` and path notation is
`systura/<model>/<type>/...`. Use Systura Decisions model and Systura Entities model
when discussing both protocols. A Decisions model groups requirements, decisions,
qualities, and their relationships; it is not an entity defined by Systura Entities.

The two protocols' model scopes are independent. Equal names establish no linkage,
identity, containment, or lifecycle correspondence. A proposition's subject still
states what it concerns; it is not replaced by the model grouping term.

Migrate active protocol/development documentation, index-column terminology,
metadata, CLI results, internal records, viewer filters, and affected consumers
through an explicit migration task. Record the terminology now without claiming
that current tools already accept or emit model. Compatibility and historical
read behavior must be selected before implementation.

Preserve existing directory values, paths, proposition IDs, revision identities,
relationship targets and pins, cross-model relationship rules, and lifecycle
behavior. This is not adoption of Systura Entities' identity or lifecycle scheme.
Do not reinterpret authored references to actual entities or rewrite history.

## Rationale

The user identified that the existing entity field names a Decisions model scope,
not an entity in Systura Entities, and accepted model as its replacement. Distinct
terminology prevents an implied cross-protocol connection that does not exist.

## Consequences

Expected benefit: clearer protocol boundaries and model navigation. Cost: a
coordinated schema/tool/documentation migration and explicit compatibility choice.
The headerless index's grouping value can remain unchanged while its column meaning
is renamed. JSON field names and viewer consumers need coordinated handling.
Existing historical records remain evidence of prior terminology; mechanical
renaming must not silently change proposition meaning or manufacture review bases.
Task 019 tracks the migration; recording this decision does not implement it.
