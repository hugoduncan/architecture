# EM-D9 Reconcile Replicas Through Explicit Review

Revision: 1

## Subject

Integration of Systura Entities model replicas and identity collisions between collections.

## Alternatives

Require explicit identity and materiality review; select by revision, timestamp, or
path order; prescribe automatic semantic merging or conflict repair.

## Chosen alternative

Follow the Decisions pattern: review identity and materiality before integration.
Do not infer semantic agreement from a clean Git merge or automatically select a
current model by the largest revision, newest commit, branch, or path order.

| Situation | Required treatment |
| --- | --- |
| Same model ID and identical content | Treat as copies of one model, not independent models; preserve required commit provenance |
| Same model ID/revision with different text | Review materiality; non-material differences are allowed, but explicitly select or combine current wording and retain required exact occurrences |
| Same model ID with different revisions | Review continuity and changes before integration; numbers and timestamps do not select the current model |
| Same model ID/revision with materially different meaning | Report an allocation conflict and stop integration |
| Same model ID used for unrelated models | Report an identity collision; require explicit identity and reference reconciliation before combining collections |
| Copy becomes an independently maintained alternative | Allocate a new model ID; do not redirect references to the original |

### Integration and retention

Apply existing revision rules. A material integration result receives a revision
above all retained allocations for that model. A non-material result may retain
its revision after review. Review the whole result: membership, entity identity,
links, vocabulary, and lifecycle, not only Git conflicts.

Preserve required historical occurrences and citation targets. Do not silently
renumber revisions, rewrite IDs, or replace cited content. A new revision does not
repair an old allocation conflict: two materially different meanings under the same
model ID/revision remain conflicting even if a later revision is added.

An active/retired disagreement requires explicit review under the selected
retirement/restoration rules. Do not infer lifecycle from one copy or use integration
to bypass required revision advances and separately recorded lifecycle transitions.

### Protocol boundary

Specify conflict detection obligations, explicit review, and valid-result conditions.
Do not prescribe a merge algorithm, coordination service, or automatic conflict-repair
operation. Structural checks cannot establish semantic equivalence or materiality.

For a known identity or material allocation conflict, stop with an explicit error.
The initial protocol need not provide a repair operation. Any later repair mechanism
must preserve retained reference meaning; no recovery by silent citation renumbering,
substitution, or disposal of required history is permitted.

## Rationale

The user adopted these rules after selecting Decisions-style revision and retrieval
mechanics. Explicit reconciliation preserves model identity and retained reference
meaning without introducing distributed synchronization or automatic semantic merging.
Independent models may disagree; disagreement is not a conflict unless identity or
allocation claims collide.

## Consequences

Non-material replica differences can be integrated after review. A clean textual
merge, a larger revision, or a later commit does not establish a valid current model.
Known conflicts can stop integration without a protocol-defined repair procedure.
No coordination service, repair component, or tooling implementation is introduced.

EM-D10 separately selects reference syntax. EM-D11 selects storage/index/glossary layout. Exact record grammar, validation
operations, and cross-protocol integration remain open. These rules do not establish
complete requirement satisfaction or reviewed Addresses relationships.

## Relationships

- Addresses: [EM-R2 — Support Multiple Independently Bounded Models](../requirements/EM-R2-support-multiple-independently-bounded-models.md)
- Addresses: [EM-R3 — Preserve Independent Model Lifecycle and References](../requirements/EM-R3-preserve-independent-model-lifecycle-and-references.md)
