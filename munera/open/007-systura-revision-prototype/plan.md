# Approach

1. Build one pure revision/assessment model and two small input adapters. Document
   authority uses a JSON metadata fence plus Markdown body per record; graph
   authority uses JSON records containing the same body and metadata. This isolates
   authority/serialization from currency semantics.
2. Retain per-ID sequential immutable snapshots in an explicit prototype ledger.
   Include supporting-file content and lifecycle in revision comparison; exclude
   source path and assessment records. Reject deletion and malformed references.
3. Generate current links by logical ID and historical assessment links by revision.
   Never use a current-target link as evidence of what was reviewed.
4. Test pure behavior and real temporary filesystem integrations, then run a shared
   scenario comparison and document results. Retain protocol independence with
   standalone prototype guidance in each representation.

Risks: observing only checkpoints misses intermediate changes; graph-wide JSON
increases merge contention; generated views introduce another tool dependency;
conservative content comparison can over-invalidate cosmetic changes. Keep these
visible rather than introducing premature production machinery.
