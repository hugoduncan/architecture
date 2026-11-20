# EM-D8 Match Decisions Retrieval at Model Scope

Revision: 1

## Subject

Current-state reads, historical retrieval, and retention for Systura Entities models.

## Alternatives

Match Decisions retrieval mechanics at model scope; permit partial historical results
with warnings; use a separate exact-retrieval operation or different version scheme.

## Chosen alternative

Use the Decisions retrieval mechanics where applicable, with whole-model occurrences
instead of proposition occurrences. State the rules independently in Entities; do
not require Decisions tools, pins, freshness reports, or review ledgers.

### Read operations

These names describe operations, not selected command or citation syntax.

- **current(model ID):** validate committed, staged, and working catalogs separately.
  Return identity, metadata, lifecycle, current committed revision/reference, and
  pending status. Compare exact model content and indexed metadata with HEAD,
  including revision, path, and lifecycle. Any difference is pending even when the
  revision is unchanged. A new uncommitted model has no committed reference. Unknown
  IDs fail; a pending declaration is not a committed basis.
- **history(model ID):** return retained exact whole-model occurrences with material
  revision markers, indexed metadata, lifecycle, and commit provenance. Do not
  reconstruct history from current content or assume Git topology orders revisions.
- **resolve(model ID, revision, optional commit, include-content=false):** search
  retained reachable history for matching model declarations and return occurrences
  with provenance, metadata, and content only when requested. Exact retrieval is a
  mode of this operation, not a separate operation. An exact request requires a full
  retained, reachable commit object ID and matching model ID/revision at that commit.
  Reject branch expressions, missing states, and mismatches.

A whole-model occurrence includes the header, entities, source-owned links, and
local vocabulary. Permit selection of an entity by its full ID within the occurrence,
without independent entity revisions. Resolve its links and vocabulary there, not
against current content. An entity absent from the selected occurrence is an error,
not permission to search another occurrence for a substitute.

### Validation and failure

Use each historical state's own catalogs and metadata to locate content. Validate
relevant historical catalogs, identity and revision metadata, and relationship
structure. Do not apply today's paths to earlier occurrences. Reject malformed
catalogs, unmerged entries, symlinks, and missing definitions rather than claim a
clean or valid state. EM-D11 separately selects storage layout; exact record syntax remains open.

A revision can have several exact occurrences. Return them rather than guess one.
Identical occurrences may be grouped only if all commit provenance remains available.
Non-material differences alone are not allocation conflicts; semantic judgment is
required. Known material identity/allocation conflicts are errors.

Reject shallow or grafted repositories and unavailable relevant history. Do not
return partial success with a warning. Ignore Git replacement objects. Missing
revisions, inconsistent catalogs, absent entities, and identity/revision mismatches
fail explicitly. Never substitute HEAD, another revision, or another model.

Return structured results and explicit errors. If exposed as commands, success exits
0 and errors exit 2. Reads do not modify definitions, restore models, allocate
revisions, reconcile replicas, or establish approval.

### Retention

Keep required states in reachable commits/refs. Reflogs and unreachable objects are
not durable retention. Rewrites that preserve required states preserve revision
identities; squashing can lose exact states or entire revisions. Stable revision
numbers cannot recover lost content. Caches are derived and rebuildable. Git is the
historical store; no duplicate snapshots or mandatory assessment ledger is required.

## Rationale

The user adopted the recommendation to match Decisions retrieval mechanics with
model-scope adaptations. This corrects the earlier proposal's weaker incomplete-history
wording and its separate exact-retrieval operation. Shared mechanics avoid an
unnecessary divergence while whole-model context preserves local interpretation.

## Consequences

Incomplete relevant history is a failure, not evidence that a revision never existed.
Exact citations require retained content as well as stable IDs and numbers. Reads
cannot establish semantic equivalence or repair conflicting allocations.

EM-D9 selects replica reconciliation; EM-D10 selects reference syntax. EM-D11 selects storage layout. Exact record/index grammar and cross-protocol
integration remain open. This records a design choice, not a
standalone protocol publication or tooling implementation. Requirement satisfaction
and relationship review remain separate.

## Relationships

- Addresses: [EM-R3 — Preserve Independent Model Lifecycle and References](../requirements/EM-R3-preserve-independent-model-lifecycle-and-references.md)
