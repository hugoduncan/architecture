# Material revision rules

Use numbered whole-model material revisions, following the Systura Decisions
pattern. Review the model header, entity definitions, source-owned links, and local
vocabulary together. Entities have no independent revisions. A model ID and revision
identify materially unchanged model meaning, not byte-identical content.

Material changes to a continuing model advance its revision. Non-material wording,
navigation, or metadata changes may retain it after review. Changes that invalidate
continuing model identity require a new model under the boundary rules above.
EM-D6 defines materiality: a change is material if it changes what the model asserts
about its subject, which entities it describes, or how definitions and relationships
are interpreted. Review identity continuity first. A different abstraction needs a
new entity ID; a model with misleading continuing identity needs a new model ID.
Structural checks and byte comparisons cannot supply semantic judgment.

Numbers are positive decimal integers without leading zeroes, starting at 1.
Allocate the next unused number above all retained allocations for that model after
materiality review; gaps are harmless. Never reuse a number for materially different
meaning. Different models have independent sequences. The current model declaration,
not the largest historical number, selects the current revision.

Working and staged differences from HEAD are pending, even with an unchanged
revision number. New uncommitted models have no committed reference. Authorized
Git commits record changes; no separate publication operation is introduced.

A model revision can have several retained exact occurrences. Return those with
commit provenance rather than guess one exact state. Exact retrieval additionally
requires a full retained, reachable Git commit ID and matching model ID/revision.
An entity citation also identifies its full entity ID within that occurrence.
Resolve historical links and vocabulary there, not against current content or paths.
Keep required history reachable. Report unavailable content or mismatches; never
substitute HEAD, another revision, or another model.

Review independent allocations before integration. Materially conflicting allocations
must be reported, not silently selected, merged, or renumbered. Non-material text
differences alone are not allocation conflicts. Equal numbers prove neither byte
equality nor completed semantic review.

These rules use the Decisions pattern without requiring Decisions tools, pins,
review ledgers, or shared lifecycle transitions. EM-D7 separately selects whole-model
retirement/restoration; EM-D9 selects explicit replica reconciliation. Reference
syntax is selected by EM-D10; EM-D11 selects the storage layout.

## Adopted materiality classification

[EM-D6](../../../systura/decisions/entity-model-protocol/decisions/EM-D6-classify-model-changes-by-meaning-and-identity.md)
records the complete classification table and boundary cases. These are selected
design rules; the standalone protocol must state them independently.

- Entity membership, substantive definitions, relationships, decomposition keys,
  scope, and membership criteria are material model assertions.
- Vocabulary and label edits are material when they change interpretation or an
  entity assertion. Substantive resolution of Unknown content is material.
- Editorial, display-name, path, and source-locator repairs may retain the revision
  only when meaning and referent remain unchanged. A different source abstraction
  requires materiality and entity-identity review.
- Descriptive method metadata is non-material unless required interpretation changes.
  Derived index rebuilds do not change authoritative meaning.
- Correction is not an exemption. Adding an omitted entity or fixing a wrong link
  is material. A clarification that changes supported interpretation is material,
  regardless of the author's original intent.
- External code changes or regeneration do not automatically revise the model;
  review resulting model assertions and identity continuity.
- One material edit makes a combined change material; do not allocate a revision per
  edited entity. Uncertain classification remains unresolved, not presumed non-material.
- EM-D7 requires a revision advance for retirement and restoration, even without
  changed descriptive meaning. Retired-model maintenance follows the same materiality
  rules; entity removal is a material membership change, not separate entity retirement.

## Retrieval operations

[EM-D8 retrieval rules](design/retrieval.md) define current, history, and resolve at
model scope, with exact lookup as a resolve mode. Incomplete relevant history fails;
retention requires reachable commits/refs, not reflogs or unreachable objects.

## Reference syntax

[EM-D10 reference rules](design/references.md) use `<ID>@<revision>` with separate
commit context for exact citations. Entity citations use the owning model revision;
model-local links use bare full entity IDs within the same occurrence.
