# Are the operations well defined?

## Conclusion

Yes at the protocol-behavior level; not yet as a complete CLI contract. The published
specification is sufficiently detailed to derive an implementation contract. It
explicitly leaves command names and arguments to implementations. The choices below
must be settled before coding, not treated as missing protocol requirements.

This assessment is based on the standalone specification and current public entry,
not a runtime conformance test. Task 024's entry supports only Decisions.

## Required logical coverage

Names below identify protocol operations, not approved CLI spellings. Paths are under
[`systura-entities-protocol/`](../../../systura-entities-protocol/).

| Operation | Defined behavior | Authority |
| --- | --- | --- |
| List models | IDs, names, header paths, lifecycle; active/retired/both, default both | retrieval-and-discovery.md |
| Find models | Literal case-sensitive substring search of selected ID or name field; catalog results | retrieval-and-discovery.md |
| List/find entities | Explicit model ID; IDs, names, paths; local search | retrieval-and-discovery.md |
| Read entity | Definition with owning model revision and occurrence context | retrieval-and-discovery.md |
| Find relationships | Model/full entity ID; incoming/outgoing/both; relation/key filters; optional source assertion prose | retrieval-and-discovery.md |
| Current | Validate HEAD, index, and working catalogs separately; committed reference and pending status, including same-revision differences | retrieval-and-discovery.md; revisions-and-lifecycle.md |
| History | Retained whole-model occurrences, revision markers, lifecycle, metadata, commit provenance | retrieval-and-discovery.md |
| Resolve | Model/revision, optional exact full reachable commit, optional content; return multiple occurrences rather than guess | retrieval-and-discovery.md |
| Structural validation | HEAD, working, or exact commit; one model or collection; specified grammar, identity, catalog, vocabulary, and relationship checks | validation.md |
| Change/history validation | Explicit before/after states; allocation, identity, lifecycle, retention, supplied judgments; independent incomplete outcome | validation.md; revisions-and-lifecycle.md |
| Change display name | Model/entity name and catalogs; preserve ID and path; materiality review | maintenance.md |
| Move model | Whole directory within lifecycle location; catalogs and bounded navigation repair; preserve identity | maintenance.md |
| Retire/restore model | Whole directory/catalog transition, next allocated revision, continuing IDs, separate commits | maintenance.md; revisions-and-lifecycle.md |
| Reindex | Derive catalogs only; reject invalid records, unresolved links, silent model loss, and unreviewed member loss | maintenance.md; storage-and-indexes.md |

Historical entity reads and relationship discovery need exact occurrence selection.
They are not independent entity-history operations. All command operations use
structured results, exit 0 for success, and exit 2 for errors. Incomplete requested
validation is not success. Reads fail on stale indexes rather than silently rebuilding.

## Contract choices still required

Draft command/result selections and examples are now in
[operation-contract.md](operation-contract.md). They await the complete contract
review; all other dispositions below remain open.

| Choice | What is already fixed | Required disposition before coding |
| --- | --- | --- |
| Command tree | One entry and explicit `entities` group | Select groups/verbs, operands, flags, legal combinations, state and direction defaults, and help behavior |
| Results | Structured scope/provenance and explicit errors | Specify Entities schema/version, payloads, error codes, ordering, content encoding, and pre-routing errors without breaking Decisions |
| Review inputs | Materiality, continuity, membership removal, and known conflicts require explicit judgments | Specify ephemeral input format, required reasons, exact assessed basis, validation, and incomplete behavior; no mandatory stored ledger |
| Prepared edits and revisions | Material changes advance the whole model; reindex cannot allocate revisions | Specify how to check caller-prepared revision markers and how maintenance allocates revisions; decide whether any extra revision-writing operation is necessary |
| Validation interface | Structural, change/history, and semantic evidence remain separate | Select before/after selectors, retained-reference inputs, and evidence reporting; never offer automated semantic approval |
| Reindex baseline | Missing indexed content must not be silently omitted | Define baseline selection across HEAD/index/working catalogs, reviewed removal evidence, empty-store bootstrap, and stale/missing catalog repair cases |
| History/conflicts | Retained reachable history, no topology-based revision order, known conflicts stop | Specify retained-ref enumeration, unavailable-history detection, grouping with complete provenance, and caller-supplied conflict evidence |
| Coordination/recovery | Explicit apply, valid completed state, no lost unrelated work | Select Entities policy; inspect shared infrastructure for Decisions assumptions; specify cross-group lock/journal admission and recovery ownership |
| Navigation repair | Bounded relative-link repair, including retired models; reject unsafe transformation | Define supported syntax, scan boundary, unresolved consumers, and preservation of logical/exact citations |
| Model disposition | New components are recordable and must be modeled | Select current component/model boundaries and whether UCLI can be revised with continuing identity; do not rewrite historical trials |

These are not all protocol ambiguities. Most are implementation choices deliberately
left open. If a choice needs new protocol semantics, stop for a separate decision
rather than treating the CLI as authority.

## What is not a required CLI operation

Semantic review is a human/caller judgment with scoped evidence, not an automatic
truth-checking command. No separate model publication, entity revision/retirement,
replica reconciliation algorithm, or generic create/edit/delete service is specified.
Manual authoring plus explicit validation and safe catalog rebuilding must remain
possible. Optional convenience commands need a separate justification; do not infer
them from the Decisions command inventory.
