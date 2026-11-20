# Systura Entities development description

Public name: Systura Entities, alongside Systura Decisions in the Systura family.
The stable development subject/path remains entity-model-protocol.
This directory records development requirements and choices for a standalone
protocol; it is not the protocol itself and does not implement entity models.
Using Systura Decisions for these records does not couple model lifecycle to decisions.

## Requirements

- [EM-R1 — Language-independent bounded models](requirements/EM-R1-keep-entity-models-language-independent-and-bounded.md)
  replaces retired R29's Systura-extension obligation for this separate subject.
- [EM-R2 — Multiple independently bounded models](requirements/EM-R2-support-multiple-independently-bounded-models.md)
  permits overlapping and competing models without forced equivalence.
- [EM-R3 — Independent lifecycle and references](requirements/EM-R3-preserve-independent-model-lifecycle-and-references.md)
  separates logical identity, retained content, and decision-model transitions.

## Selected choices

- [EM-D1 — Separate protocols](decisions/EM-D1-separate-entity-model-and-decision-protocols.md).
- [EM-D3 — Semantic model IDs and prefixed entity IDs](decisions/EM-D3-use-semantic-model-ids-and-prefixed-entity-ids.md):
  short model IDs such as SYSFCA, full entity IDs such as SYSFCA-publication, known
  purpose/subject/scope/membership, and model-local links/vocabulary. EM-D3 replaces
  the retired [EM-D2 UUID choice](decisions/archived/EM-D2-use-purpose-bounded-models-and-qualified-identity.md).
  Prefix collisions must be resolved explicitly; worldwide uniqueness is not claimed.

- [EM-D4 — Whole-model versions](decisions/EM-D4-use-whole-model-versions.md):
  review header, entities, links, and vocabulary as one material-revision unit;
  no independent entity revisions.

- [EM-D5 — Model-local numbered versions](decisions/EM-D5-use-model-local-numbered-versions.md):
  Decisions-style material revisions, pending edits, retained Git occurrences for
  exact content, and explicit reporting of materially conflicting allocations.

- [EM-D6 — Model change classification](decisions/EM-D6-classify-model-changes-by-meaning-and-identity.md):
  changed assertions, membership, or interpretation are material; review model/entity
  identity separately; expression-only edits may retain the revision after review.

- [EM-D7 — Whole-model retirement and restoration](decisions/EM-D7-retire-and-restore-whole-models.md):
  preserve continuing IDs, advance revisions for each separately committed transition,
  keep retired models maintainable, and introduce no separate entity retirement.

- [EM-D8 — Decisions retrieval at model scope](decisions/EM-D8-match-decisions-retrieval-at-model-scope.md):
  current, history, and resolve with exact commit selection, occurrence-local context,
  explicit incomplete-history failure, and reachable Git retention.

- [EM-D9 — Explicit replica reconciliation](decisions/EM-D9-reconcile-replicas-through-explicit-review.md):
  review the whole result, preserve required history and citations, and stop on
  identity/material allocation conflicts without an automatic repair operation.

- [EM-D10 — ID-at-revision references](decisions/EM-D10-use-id-at-revision-references.md):
  model/entity citations use the model revision, exact citations add a separate full
  commit ID, and model-local links remain bare full entity IDs.

- [EM-D11 — Markdown storage and derived indexes](decisions/EM-D11-store-models-as-markdown-with-derived-indexes.md):
  independent Entities root, model header, entity files, local vocabulary, derived
  catalogs, and whole-directory retirement.

- [EM-D12 — Fixed-column TSV indexes](decisions/EM-D12-use-fixed-column-tsv-indexes.md):
  headerless UTF-8 catalogs, repository-relative paths, relationship key fields,
  identity uniqueness, and agreement with authoritative records.

- [EM-D13 — Fixed model and entity fields](decisions/EM-D13-use-fixed-markdown-model-and-entity-fields.md):
  model-only revisions, one common entity record, exact section headings, substantive
  required fields, and explicit unresolved questions.

- [EM-D14 — Model-local vocabulary sections](decisions/EM-D14-use-model-local-vocabulary-sections.md):
  typed kind-label/decomposition namespaces, substantive local definitions, and
  occurrence-local key resolution.

- [EM-D15 — Headed relationship entries](decisions/EM-D15-use-headed-relationship-entries.md):
  source-owned assertions with typed headings, bare full targets, Part of keys,
  and optional scope/condition prose under existing link identities.

- [EM-D16 — Restricted identifiers and managed paths](decisions/EM-D16-restrict-identifiers-and-managed-paths.md):
  ASCII token grammar, exact path matching, reserved archive placement, and no
  silent normalization or symlink components.

- [EM-D17 — Explicit external repository context](decisions/EM-D17-require-explicit-repository-context-for-external-citations.md):
  consumer-interpretable context, retained reference matching, no substitution,
  consumer-selected packaging, and no implied access permission.

- [EM-D18 — Closed initial relationship set](decisions/EM-D18-close-the-initial-relationship-set.md):
  six protocol-defined types, errors for unknown tokens, and explicit prose for
  unsupported needs rather than implicit extensions.

- [EM-D19 — Scoped read-only discovery](decisions/EM-D19-use-scoped-read-only-discovery.md):
  explicit repository/state, model-local reads, deterministic literal search,
  source-owned relationship discovery, and no silent catalog repair.

- [EM-D20 — Previewed identity-preserving maintenance](decisions/EM-D20-use-previewed-identity-preserving-maintenance.md):
  explicit apply, semantic-review boundaries, safe reindexing, bounded navigation
  repair, and valid-result rules without prescribed locks or transactions.

- [EM-D21 — Separate validation categories and evidence](decisions/EM-D21-separate-validation-categories-and-evidence.md):
  structural, change/history, and semantic checks with scoped evidence, explicit
  incomplete outcomes, and no implied approval.

- [EM-D22 — Independent modular specification](decisions/EM-D22-publish-an-independent-modular-specification.md):
  standalone entry and subject pages, explicit authority separation, and publication
  review before closure. The [specification](../../../systura-entities-protocol.md)
  and standalone examples are published.

Addresses links remain unassessed; publication and structural validity are not approval.
[Task 018 coverage](../../../munera/closed/018-independent-entity-model-protocol/acceptance-coverage.md)
maps requirements and acceptance criteria to the specification and examples.
[Closure review](../../../munera/closed/018-independent-entity-model-protocol/closure-review.md)
records review findings and readiness. Authored SCLI/DCLI models exist under
`systura/entities/`; no Entities tooling is implemented. Concrete cross-protocol
citation embedding remains outside this specification task.

[D34](../systura-decisions-protocol/decisions/D34-name-the-family-systura-with-decisions-and-entities-protocols.md)
records family naming without path, identifier, command, or lifecycle migration.
