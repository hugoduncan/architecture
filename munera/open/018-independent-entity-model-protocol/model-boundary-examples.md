# Model boundary and identity cases

These are conceptual cases, not generated FCA/KAOS outputs or claims of method
completeness. IDs are illustrative. Model A/B are shorthand names; canonical model IDs and
prefixed entity IDs below identify the models and entities in the example.

## Alternatives for one subject

| Field | Model A | Model B |
| --- | --- | --- |
| Model ID | `SYSFCA` | `SYSKAOS` |
| Name | Concept-based viewer grouping | Goal-based viewer allocation |
| Subject | Systura viewer | Systura viewer |
| Purpose | Explore groups of responsibilities around shared concepts | Explore responsibility allocation supporting selected goals |
| Scope | Viewer responsibilities; no runtime entities or implementation below functions | Viewer responsibilities and external service contracts; no runtime entities |
| Membership | Entities needed to describe selected conceptual groups and their relations | Entities needed to describe the selected responsibility/contract allocation |
| Origin description | Illustrative FCA-derived interpretation | Illustrative KAOS-derived interpretation |

The same Systura decision structure can discuss both. This does not select either
model or cause their definitions to merge. Requirements/goals used as analysis
inputs do not become entity-to-proposition links in this protocol.

Both models may use local suffix `publication`, with different definitions.
Their full IDs are `SYSFCA-publication` and `SYSKAOS-publication`. Definitions and
link targets use these full IDs, making ownership visible during comparison.
Matching names or code locations establish no equivalence. A local link in A
cannot resolve to `SYSKAOS-publication`, even if `SYSFCA-publication` is absent.

## Two decompositions within one model

Within A, `logical-structure` can group entities by responsibility and
`code-organization` can describe module composition where module identities are
independently useful. They share the model's purpose and membership rules; they
are not independent alternatives. Each Part of assertion names its key. Check
cycles separately per `(A, key)`, not across B or by mixing decomposition keys.

A dependency outside the viewer can belong to B's model scope while remaining
outside the viewer's composition. Model membership is not the Part of relation.

## Continuing identity versus a new model

- Rename A or move its directory: preserve model/entity IDs.
- Refine A's definitions without changing continuing purpose or membership meaning:
  preserve model identity; advance the whole-model revision for material changes.
  Non-material wording changes may retain it after review.
- Regenerate A with another method: do not decide identity from the method alone;
  review continuity and require explicit matching of existing entity identities.
- Copy A to explore a separately maintained alternative: allocate a new model ID.
  Local suffixes may be reused under the new prefix; full IDs change. This asserts
  no equivalence and must not silently redirect references to the old model.
- Replicate A as the same logical model: preserve its ID. Conflicting copies must
  produce an ambiguity/conflict result, not two models distinguished by path.
- Change A's purpose or subject so its prior identity becomes misleading: create
  a new model. Preserve the old model's meaning for retained references.

## References and lifecycle boundary

A semantic model ID names a logical model. A whole-model revision identifies
materially unchanged meaning across its header, entities, links, and vocabulary.
An exact citation to SYSFCA-publication also identifies a retained Git commit with
the matching SYSFCA revision. Resolve its links and vocabulary from that occurrence.
A material change to SYSFCA-publication can advance SYSFCA's revision without
changing SYSKAOS or assigning an independent revision to either entity.

Retiring A must not retire a Systura decision referring to A or silently redirect
it to B. Missing historical content is unavailable, not a request for current
content. EM-D7 selects retirement/restoration; EM-D8 selects historical retrieval operations.

## Collision and readability checks

Two independently authored models named SYSFCA cannot be imported as distinct
models with the same ID. Report the collision and require explicit identity/reference
reconciliation. If they are replicas, follow replica/conflict handling instead.
Global uniqueness is within the managed collection, not guaranteed worldwide.

SYSFCA may remain the identifier after a display-name or method change if the model
continues semantically. The mnemonic is a stable reference, not a live classification.

## Numbered material revision cases

SYSFCA revision 3 and SYSKAOS revision 3 identify distinct model revisions. The
shared number establishes no relationship between them. A citation to
SYSFCA-publication in SYSFCA revision 3 does not follow a later SYSFCA revision.
EM-D10 selects the corresponding reference syntax.

After review, a spelling correction to SYSFCA can retain revision 3. Before commit,
that changed model is pending. After an authorized commit, revision 3 has another
exact occurrence; the earlier occurrence remains available if its commit is retained.
Revision-only retrieval reports the occurrences; exact retrieval requires a matching
retained commit. A missing commit must not resolve to HEAD.

A material change to an entity's responsibility requires a new model revision if
model/entity identity continues. If 3 is the highest retained allocation, allocate
4 after review. A change that invalidates continuing model identity needs a new
model ID instead, not merely revision 4.

Two replicas claiming SYSFCA revision 3 with materially different meanings have
an allocation conflict. Report it without silently selecting, merging, or renumbering.
Non-material text differences under revision 3 alone are not an allocation conflict;
review is needed to establish that they are non-material. EM-D9 selects explicit
reconciliation with no automatic repair operation.

## Adopted materiality cases

- Add an existing but omitted viewer responsibility to SYSFCA: advance its revision.
- Correct a wrong Calls target: material, even though this repairs an error.
- Replace an abstraction with a different one: allocate a new entity ID and advance
  SYSFCA's revision; a new model ID is not automatically required.
- Reformat every record without changing meaning: may retain the revision after review.
- Regenerate unchanged assertions: no automatic revision or new model identity.
- Clarify an ambiguous contract by narrowing its supported interpretation: material.
- Cannot determine whether a label edit changes meaning: leave classification unresolved.


## Adopted lifecycle cases

See [retirement, restoration, and entity removal](model-boundary-examples/lifecycle.md).

[Retrieval cases](model-boundary-examples/retrieval.md).

[Replica reconciliation cases](model-boundary-examples/reconciliation.md).

[Reference cases](model-boundary-examples/references.md).
