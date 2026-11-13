# D10 Maintain Document Authority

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
[D12](D12-use-compact-git-version-references.md) now specifies
Git-retained versions for requirement changes and Unknown resolution. Assessment
storage and automated dependency review detection were supplied by D13.
[D16](D16-provide-relation-aware-review-tooling.md) selects relation-aware reviews;
its extensions remain unimplemented. D14 supplies bounded navigation maintenance.
Selecting authority alone does not remove path/title/index coupling. Assess
maintenance and retrieval performance before claiming improvements. Revisit this
choice only with evidence that another authority model warrants its migration and
ongoing costs; a material change requires explicit replacement of this decision.

## Relationships

- Addresses: [R7 — Minimize Mechanical Maintenance](../requirements/R7-minimize-mechanical-maintenance.md)
- Depends on: [D2 — Use Separate File for each Proposition](D2-use-separate-file-for-each-item.md)
- Depends on: [D3 — Use Markdown for Proposition Definitions](D3-use-markdown-for-proposition-definitions.md)
- Depends on: [D4 — Author Typed Relationships in Definitions](D4-author-typed-relationships-in-definitions.md)
- Affects: [Q1 — LLM Context Usage](../qualities/Q1-llm-context-usage.md)
- Affects: [Q2 — Maintenance Cost](../qualities/Q2-maintenance-cost.md)
