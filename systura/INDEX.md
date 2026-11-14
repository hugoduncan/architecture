# Systura development description

## Modeled subjects

- [KAOS skill](kaos-skill/INDEX.md) — authoritative development model of the KAOS-assisted
  modeling process. Its independent KAOS view is separate; findings need reconciliation.
- Systura itself — the development description below.

The shared type and relationship indexes include all entities. Filter by entity
when reading one subject. The independence rules below concern Systura's own
protocol and development description, not the KAOS skill model.

## Systura itself

This directory describes Systura's own development: its requirements, decisions,
qualities, and their relationships. Start with the [requirements index](requirements-index.tsv),
[decisions index](decisions-index.tsv), or [qualities index](qualities-index.tsv),
then read selected definitions. The `task-010-relation-aware-reviews` entity contains
implementation requirements R11–R16 and decisions D17–D20 for
[task 010](../munera/closed/010-systura-relation-aware-review-tooling/design.md), separate
from the general protocol design. Each index row contains ID, entity, title, and
repository-root-relative path, separated by tabs with no header.

The description is complete without consulting the separately maintained protocol
in `systura.md` and `systura-protocol/`. Conversely, the protocol needs no development
records to specify its rules. Neither representation takes precedence over the
other or incorporates missing content from it. Changes should be reviewed in both;
disagreement requires explicit reconciliation, not silent inheritance.

[R5](systura/requirements/R5-preserve-independent-completeness.md) requires this
independent completeness.
[D9](systura/decisions/D9-keep-protocol-and-development-description-independent.md)
records the choice and its trade-offs.

The [relationship specification](relationships.md) is part of this description;
its protocol counterpart is maintained separately. The
[relationship index](relationships-index.tsv) contains source ID, relation, and
target ID. [D1](systura/decisions/D1-use-TSV-for-index-files.md) and
[D2](systura/decisions/D2-use-separate-file-for-each-item.md) describe storage,
[D12](systura/decisions/D12-use-compact-git-version-references.md)
describes lifecycle and mandatory versions for requirement changes and Unknown
resolution with compact Git references, replacing retired D11, and
[D8](systura/decisions/D8-require-minimum-proposition-fields.md) records all required
fields. See the [glossary](systura/glossary.md) for core terms.

This describes recorded development information, not guaranteed capture of every
concern, semantic relevance, or consistent decisions across sessions. Assessment
methods are defined; benefits remain unmeasured unless evidence states otherwise.

## Evolution under evaluation

[R10](systura/requirements/R10-identify-decisions-needing-reconsideration.md)
requires reconsideration of every explicit Addresses relationship after a new
requirement version, retaining reviewed endpoint versions and outcomes. No Depends
on assertion is needed. Task 010 implements these reviews and their direct reports;
whether retired decisions' reviews block a current-governance check remains open.

[R6](systura/requirements/R6-detect-outdated-information.md) requires detectable
outdated information and dependency reassessment needs.
[R7](systura/requirements/R7-minimize-mechanical-maintenance.md) requires eliminating
manual repeated bookkeeping. The current design does not yet meet these requirements.
The [evaluation](systura/evolution-evaluation.md) compares current rules, new IDs,
revision-aware documents, and an authoritative data graph. It recommends a
revision-aware prototype, not an adopted replacement of D6–D8.

The [revision prototype results](systura/revision-prototype.md) distinguish current
navigation from revision-pinned assessment references and compare both authority
forms. [D10](systura/decisions/D10-maintain-document-authority.md) now selects
maintaining document authority, with derived graphs and navigation views. Production
dependency machinery implements retired D13; D16 selects its successor. D12 preserves the obligation for Git-retained versions for
requirement changes and Unknown resolution while preserving continuing logical IDs.

Follow the [Git version procedure](systura/working-with-versions.md) to classify
changes, record reviewable states, retrieve historical content, and inspect affected
dependencies. The procedure does not adopt the prototype ledger or imply automatic
currency validation.

[R8](systura/requirements/R8-keep-references-compact.md) requires compact references
without redundant metadata. D12 selects `<ID>@<commit-prefix>`, resolved to a full
SHA internally, with paths derived from indexes at that commit. Missing or ambiguous
references fail explicitly; full SHAs remain permitted. Commands supply resolution and typed reviews.

[D16](systura/decisions/D16-provide-relation-aware-review-tooling.md) replaces D13
with relation-aware review streams and distinct dependency-validity and requirement-
appropriateness judgments. It preserves first-parent versions and immutable history;
schema-1 events remain dependency reviews without rewriting. Schema-2 and Addresses
support are implemented with real-Git tests. The [commands](systura/revision-tooling.md)
provide a separate relation-aware report; check remains dependency-only and
retired-source governance blocking policy remains open.

[D14](systura/decisions/D14-automate-navigation-and-index-maintenance.md) provides
[preview-first maintenance](systura/navigation-maintenance.md) for definition titles,
paths, lifecycle, and derived indexes. Supported navigation repairs preserve targets
and historical evidence; no automatic semantic redirects or reassessments occur.

[R9](systura/requirements/R9-separate-supporting-evidence-from-proposition-meaning.md)
requires separation of evidence and governing meaning.
[D15](systura/decisions/D15-treat-attachments-as-unversioned-supporting-evidence.md)
selects [evidence-only attachments](systura/attachments.md), excluded from proposition
versions. Definition edits still follow version rules; new evidence can require review.
