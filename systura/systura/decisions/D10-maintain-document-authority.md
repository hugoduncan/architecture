# D10 Maintain Document Authority

Revision: 1

## Subject

Authority for Systura proposition content and declared relationships as dependency
currency and maintenance tooling evolve.

## Alternatives

- Maintain document authority and derive graph, index, and navigation views.
- Make a structured data graph authoritative and generate proposition documents.

## Chosen alternative

Maintain individually authored Markdown proposition definitions as the authority
for proposition content and declared relationships. Derive graph representations,
relationship indexes, and generated navigation views from those documents; do not
introduce a separately authored authoritative graph or bidirectional synchronization.
Generated views must not silently modify the documents' meaning.

Continue revision-aware dependency work on this document-authoritative basis.
Retained historical states and explicit assessment outcomes are distinct records,
not facts that can be reconstructed from current definitions alone. Document
authority does not make an assessment ledger disposable or permit review outcomes
to be inferred from navigation links. Their production representation was open at selection.

This decision selects authority, not the prototype's JSON metadata fence, ledger
format, sequential revision IDs, or checkpoint mechanism. Existing storage,
proposition-index maintenance, identity/replacement rules, and relationship syntax
remain operative until explicitly changed. It does not claim R6 or R7 is satisfied.
The protocol and development description remain independently complete under R5.

## Rationale

The user selected maintaining document authority after the
[prototype comparison](../revision-prototype.md). Ten paired scenarios produced
equivalent histories and review results in document and graph forms. Both avoided
manual incoming-link edits through structured ID dependencies and generated views.
The graph form showed no currency advantage or reduction in logical edits; fewer
changed files in some cases reflected storing multiple records together.

Document authority preserves the existing authoring boundary and avoids a graph
migration without demonstrated benefit. This is a design choice supported by a
bounded experiment, not proof of globally minimal maintenance cost.

## Consequences

Keep document-first authoring and one-way derivation. A graph can still support
queries, impact analysis, and generated updates without owning proposition meaning.
Tools must validate structured dependency declarations and preserve authoritative
content rather than maintain competing copies.

At selection, revision identity and persistence were open.
[D21](D21-use-per-proposition-revision-numbers.md) now selects per-proposition
revision numbers with historical states retained in Git, superseding D12.
[D22](D22-use-revision-pinned-links-for-local-review.md) selects numbered
target pins and local materiality-controlled review, superseding D16; D23 adds
revision metadata and D24 selects pinned typed-link syntax. Existing assessment
evidence remains retained, but D22 does not require a ledger for freshness detection.
The dependency on retired D4 records the original grammar context; reconciliation
with D24 must preserve document authority, not silently redirect historical meaning.
The Python tools still implement D12/D16, including task 010 extensions;
numbered revisions and stored records require separate internal adoption. No backward
compatibility or general migration path is required for this repository-only use.
D14 supplies bounded navigation maintenance.
Selecting authority alone does not remove path/title/index coupling. Assess
maintenance and retrieval performance before claiming improvements. Revisit this
choice only with evidence that another authority model warrants its migration and
ongoing costs; a material change requires explicit replacement of this decision.

## Baseline review status

Initial numbered baseline, not historical renumbering. Links are unassessed without
pins pending committed targets. See [review findings](../../baseline-adoption/INDEX.md).
No approval or current support is inferred, including for archived assertions.

## Relationships

- Addresses: [R7 — Minimize Mechanical Maintenance](../requirements/R7-minimize-mechanical-maintenance.md)
- Depends on: [D2 — Use Separate File for each Proposition](D2-use-separate-file-for-each-item.md)
- Depends on: [D3 — Use Markdown for Proposition Definitions](D3-use-markdown-for-proposition-definitions.md)
- Depends on: [D4 — Author Typed Relationships in Definitions](archived/D4-author-typed-relationships-in-definitions.md)
- Affects: [Q1 — LLM Context Usage](../qualities/Q1-llm-context-usage.md)
- Affects: [Q2 — Maintenance Cost](../qualities/Q2-maintenance-cost.md)
