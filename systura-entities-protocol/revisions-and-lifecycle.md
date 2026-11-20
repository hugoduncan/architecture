# Whole-model revisions and lifecycle

A revision covers model header, entity definitions, source-owned links, and local
vocabulary together. Entities have no independent revisions. Model ID/revision
identifies materially unchanged meaning, not exact bytes. A revision can have several
exact occurrences after non-material edits. [Exact retrieval](retrieval-and-discovery.md)
requires retained commit context.

## Identity and materiality

Review model and entity continuity before allocating revisions. A misleading continuing
purpose/subject/boundary requires a new model ID; independently maintained alternatives
also need new IDs. A different abstraction requires a new entity ID. Ordinary refinement
can preserve identity. Never repurpose IDs.

A change is material when it changes asserted meaning, membership, or interpretation.
For a continuing model, material change advances its whole-model revision. Expression-only
edits can retain a revision after review. Edit size and perceived importance do not
determine materiality.

| Change | Classification |
| --- | --- |
| Add/remove model member | Material |
| Change entity meaning/responsibility/contract/boundary | Material; review entity identity |
| Add/remove/retarget a relation or change meaning/conditions | Material |
| Change Part of key or interpretation | Material |
| Change vocabulary/label meaning | Material when interpretation changes |
| Add/remove assigned kind label | Material when assertion changes |
| Resolve Unknown with substantive content | Material |
| Change scope/membership criteria | Material; new model ID if continuity fails |
| Spelling/formatting/wording with unchanged meaning | Non-material after review |
| Display name/path repair with unchanged referent | Non-material after review |
| Source-locator repair for same abstraction | Non-material after review |
| Locator changed to different abstraction | Material; review identity |
| Origin/method metadata correction | Non-material unless required interpretation changes |
| Derived index rebuild without authoritative change | No material revision |

Correction is not an exemption: an omitted entity or wrong link still changes assertions.
Clarification that changes supported interpretation is material even if it matches
original intent. External code change/regeneration does not automatically revise a
model; review resulting assertions and continuity. Any material part makes a combined
change material; do not allocate a revision per edited entity. Uncertain classification
stays unresolved, not presumed non-material. Structural/diff checks cannot supply judgment.

## Allocation and recording

Start at 1; positive decimal integers without leading zeroes. Allocate the next unused
number above all retained allocations for the model after review; gaps are harmless.
Never reuse a number for materially different meaning. Models have independent
sequences. The current declaration, not the largest historical number, selects current
revision. Review relevant retained allocations before integration.

Validate committed, staged, and working catalogs separately. Exact model content or
indexed metadata differences from HEAD, including revision/path/lifecycle, are pending
even with unchanged revision. New uncommitted models have no committed reference.
Authorized Git commits record changes; no separate model-publication operation.
Retain required states in reachable history; numbers cannot recover lost content.

## Retirement and restoration

Active means only not retired, not approved/correct/preferred/current with code.
Retire the whole model directory/catalog entry under [storage rules](storage-and-indexes.md).
Keep continuing model/entity IDs, advance model revision, and record in Git. Keep
retired models discoverable and required historical content available.

Restore the same IDs only if meaning continues; advance revision even for unchanged
text. Record retirement/restoration in separate commits. Retired models remain editable
under the same materiality rules; archive placement is not an immutable snapshot.

An alternative needs a new model ID and does not automatically retire the original
or redirect citations. Model transitions must not change other models' or citing
Decisions records' lifecycle. Existing citations keep their targets.

No separate entity retirement initially. Removal is material membership change;
reserve the ID and retain earlier occurrences. Resulting links must resolve within
that occurrence, not through historical fallback.

## Replicas and collisions

Review identity/materiality before integration; a clean Git merge is not semantic
agreement. Identical same-ID copies are replicas, not independent models; preserve
required provenance. Same-ID/revision text differences need review: non-material
variants can be explicitly selected/combined while preserving required occurrences.
Different revisions require continuity/change review; neither largest revision,
newest timestamp, branch, nor path selects the current model automatically.

Same-ID/revision materially different meanings are allocation conflicts: stop integration
with an explicit error. Unrelated models sharing an ID are identity collisions: require
explicit identity/reference reconciliation before combining collections. Independently
maintained alternatives need new IDs without redirected citations.

Review the whole integration result: membership, identities, links, vocabulary, and
lifecycle. Material integration allocates above retained numbers; non-material results
may retain after review. Active/retired disagreement needs explicit lifecycle review;
merging cannot bypass revision advances or separate transition commits.

Preserve required history/citations. No silent renumbering, ID rewrites, or substitution.
A later revision does not repair an earlier conflicting allocation. The initial protocol
stops on known conflicts without prescribing repair, merge algorithms, or coordination
services. Future repair must preserve retained reference meaning.
