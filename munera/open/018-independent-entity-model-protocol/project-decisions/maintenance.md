# Maintenance decision

## 20. Use previewed identity-preserving maintenance (EM-D20)

- **Subject:** Display names, model moves/lifecycle, reindexing, and navigation repair.
- **Alternatives:** Preview/apply with semantic review; silent read repair; inferred
  identity, materiality, membership removal, or replacement.
- **Chosen alternative:** Preview changed files/diffs; explicit apply; no staging,
  commits, unrelated-edit disposal, or overwriting destinations. Change display names,
  move whole models within lifecycle placement, retire/restore with revision advances,
  and reindex derived catalogs only. Preserve IDs/citations. Name/path materiality,
  continuity, replacement, and reconciliation require review. Missing indexed entities
  require reviewed removal or a located move; missing models are errors, not omissions.
  Repair supported affected navigation, including retired sources, without changing
  logical IDs/revisions/commits. Reject unsafe unsupported transformations and state
  scope/external-consumer limits. Partial operations are not valid completed results.
- **Rationale:** The user adopted Decisions-style maintenance with whole-model semantics
  and separation between mechanical edits and semantic judgments.
- **Consequences:** Applied work is pending until separately committed. Reindex edits
  catalogs, not definitions; it does not allocate revisions. Entity transfer/ID rename
  and model merging are outside ordinary maintenance. Coordination and interruption
  handling are implementation choices. No repair engine or store is implemented.
