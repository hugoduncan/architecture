# Selected retrieval rules

EM-D8 selects Decisions retrieval mechanics at whole-model scope. The standalone
Entities protocol must state these rules independently. No Decisions runtime, pins,
freshness reports, or review ledgers are introduced.

## Operations

- **current(model ID):** validate committed, staged, and working catalogs separately.
  Return identity, metadata, lifecycle, committed revision/reference, and pending
  status. Compare exact model content and indexed metadata with HEAD, including
  revision, path, and lifecycle. Any difference is pending, even under the same
  revision. New uncommitted models have no committed reference; unknown IDs fail.
- **history(model ID):** return retained exact whole-model occurrences with revision,
  metadata, lifecycle, and commit provenance. Do not reconstruct earlier states
  from current content or treat Git topology as semantic revision order.
- **resolve(model ID, revision, optional commit, include-content=false):** return
  matching retained occurrences with provenance and metadata. Include content only
  when requested. Exact retrieval is a mode of resolve: require a full reachable
  commit object ID and matching model ID/revision. Reject branch expressions,
  missing states, and mismatches.

These names describe operations, not selected command or reference syntax. Permit
selection of a full entity ID within a whole-model occurrence, without an independent
entity revision. Interpret links and vocabulary in that same occurrence. Entity
absence is an error, never permission to substitute another occurrence.

## Validation and retention

Validate relevant historical catalogs, identity/revision metadata, and relationship
structure. Locate content from each state's own catalogs, not today's paths. Reject
malformed catalogs, unmerged entries, symlinks, and missing definitions.

Return all retained occurrences of the requested revision rather than guess one.
Group identical occurrences only while preserving all commit provenance. Non-material
text differences alone are not conflicts; semantic judgment remains necessary.
Known material allocation conflicts are errors.

Reject shallow/grafted repositories and unavailable relevant history. Do not return
partial success with a warning. Ignore replacement objects. Missing revisions,
inconsistent catalogs, absent entities, and identity/revision mismatches fail
explicitly. Never substitute HEAD, another revision, or another model.

Return structured results and explicit errors. Commands, if provided, exit 0 on
success and 2 on error. Reads do not modify definitions, restore models, allocate
revisions, reconcile replicas, or establish approval.

Retain required states in reachable commits/refs. Reflogs and unreachable objects
are not durable retention. Rewrites preserving required states preserve revision
identities; squashing can lose exact states or revisions. Numbers cannot recover
lost content. Caches are derived and rebuildable. Git is the historical store;
no duplicate snapshots or mandatory assessment ledger is required.

EM-D9 selects replica reconciliation; EM-D10 selects reference syntax and EM-D11 selects storage layout. EM-D13–EM-D16 select exact record
grammar. Concrete cross-protocol integration remains outside this task. No tool implementation is claimed.
