# Systura Decisions development description

Start with the [requirements](requirements-index.tsv),
[decisions](decisions-index.tsv), [qualities](qualities-index.tsv), or
[relationship](relationships-index.tsv) index, then read selected definitions.

The [family index](../INDEX.md) covers the protocol boundary. Decisions records
about Systura Entities remain here; they are not an Entities store.
`systura/entities/` is proposed only. The Decisions protocol model is
`systura-decisions-protocol`, under this canonical `systura/decisions/` root.
Retained catalogs keep their original paths, model metadata, and exact content;
current writes use only this root. IDs and command names are unchanged.

[D35](systura-decisions-protocol/decisions/D35-call-the-decisions-grouping-scope-a-model.md) selects
model for the Decisions grouping scope. Current CLI results use `systura/2` and
`model`. [Task 019](../../munera/closed/019-decisions-model-scope-terminology/design.md)
has completed the model-terminology migration, documentation, preservation checks, and final audit.
Its [verification record](../../munera/closed/019-decisions-model-scope-terminology/implementation.md)
separates the full regression from later focused checks. Those results predate the
path migration. Completion does not establish relationship approval.

## Modeled subjects

- [Systura Entities](entity-model-protocol/INDEX.md) — standalone protocol
  design for multiple independently evolving models. R29 is retired; EM-R1 replaces
  its bounded-model obligation for this subject. Model boundary and semantic model-prefixed
  entity identity are selected; versions, storage, and lifecycle mechanics remain open.

- [Systura viewer](systura-viewer/INDEX.md) — proposed requirements for model and link
  exploration, consistency inspection, and explicitly authorized no-source-change
  link reconciliation. Separate from the CLI and EventStorming viewer models.

- [Systura CLI](systura-cli/INDEX.md) — candidate product-level goals for command-line
  tooling, elicited from current commands and intended protocol outcomes. Separate
  from task-012 implementation requirements/decisions; no task reallocation implied.

- [KAOS skill](kaos-skill/INDEX.md) — authoritative development model of the KAOS-assisted
  modeling process. Its independent KAOS view is separate; findings need reconciliation.
- Systura Decisions — the development description below.

The shared type and relationship indexes include all Decisions models. Filter by model
when reading one subject. The independence rules below concern Systura Decisions'
protocol and development description, not the KAOS skill model.

## Systura Decisions

[R28 — Scope the Protocol to Single-developer Use](systura-decisions-protocol/requirements/R28-scope-the-protocol-to-single-developer-use.md)
sets the operating context: one developer on a non-shared computer, with no expected
multi-user writes. Local editor, Git, and automation activity remains possible.
[D33](systura-decisions-protocol/decisions/D33-leave-concurrency-policy-to-implementations.md) leaves
concurrency policy to implementations. The standalone protocol now states this
boundary; the [CLI choice](systura-cli/decisions/archived/CLI-D1-use-one-operation-lock-and-atomic-file-replacement.md)
uses one operation lock and atomic replacement with multi-file recovery.

[D39](systura-decisions-protocol/decisions/D39-leave-authorization-policy-to-adopting-workflows-and-tools.md)
leaves authorization, reviewer selection, confirmation, and commit permission to
adopting workflows and tools. Explicit judgments, validation, and pending-state rules
remain protocol obligations. Existing CLI preview/apply and no-commit gates, viewer
human-confirmation choices, and repository permissions remain unchanged. The standalone
`extract-task-decisions` workflow still prepares pending model edits without staging
or committing; its restriction is workflow policy, not a universal protocol gate.

The `task-010-relation-aware-reviews` model contains
implementation requirements R11–R16 and decisions D17–D20 for
[task 010](../../munera/closed/010-systura-relation-aware-review-tooling/design.md), separate
from the general protocol design. Each index row contains ID, model, title, and
repository-root-relative path, separated by tabs with no header.

The description is complete without consulting the separately maintained protocol
in `systura-decisions-protocol.md` and `systura-decisions-protocol/` at the repository root. Conversely, the protocol needs no development
records to specify its rules. Neither representation takes precedence over the
other or incorporates missing content from it. Changes should be reviewed in both;
disagreement requires explicit reconciliation, not silent inheritance.

[R5](systura-decisions-protocol/requirements/R5-preserve-independent-completeness.md) requires this
independent completeness.
[D9](systura-decisions-protocol/decisions/D9-keep-protocol-and-development-description-independent.md)
records the choice and its trade-offs.

The [relationship specification](relationships.md) is part of this description;
its protocol counterpart is maintained separately. The
[relationship index](relationships-index.tsv) contains source ID, relation, and
target ID. [D36](systura-decisions-protocol/decisions/D36-store-decision-indexes-in-the-family-decisions-branch.md) and
[D37](systura-decisions-protocol/decisions/D37-store-separate-propositions-in-the-decisions-branch.md)
select current storage, replacing retired D1 and D2.
[D38](systura-decisions-protocol/decisions/D38-separate-protocol-paths-within-the-systura-family.md)
records the separate path migration after D34 naming and D35 terminology.
Incoming D2 dependencies retain their original pins and need explicit review.

[D21](systura-decisions-protocol/decisions/D21-use-per-proposition-revision-numbers.md) selects revision
identity and lifecycle rules, and
[D23](systura-decisions-protocol/decisions/D23-require-proposition-fields-and-revision-metadata.md)
selects required fields with revision metadata. See the [glossary](systura-decisions-protocol/glossary.md).

## Material revisions and local review — implemented, human acceptance pending

[R18](systura-decisions-protocol/requirements/R18-preserve-revision-identity-across-history-rewrites.md)
requires identity and review currency to survive ancestry-only rewrites. The user
selected human-readable per-proposition sequence numbers rather than opaque IDs.

- **D21 replaces D12:** `Revision: N` identifies materially unchanged proposition
  meaning, not byte-identical content. Review decides materiality; wording, navigation,
  and reconciled target-basis edits may retain the number. Git retains exact states.
  Lifecycle transitions always revise; established material replacement rules remain.
- **[D22](systura-decisions-protocol/decisions/D22-use-revision-pinned-links-for-local-review.md)
  replaces D16:** compare relationship target pins with current target numbers. Review
  locally; only material source changes propagate. No mandatory separate ledger for
  freshness detection. Matching pins are not approval or evidence of source review.
- **D23 replaces D8:** retain substantive fields and add revision metadata.
- **[D24](systura-decisions-protocol/decisions/D24-pin-reviewable-relationship-target-revisions.md)
  replaces D4:** pin Depends on and Addresses targets, e.g. `R6@2`; retain unpinned
  Affects, Replaces, and Related to. Reindex/maintenance must not manufacture bases.

D4, D8, D12, and D16 are retired in the model. The independent protocol now specifies
material revision markers, pinned links, local review, pending-state handling, and
freshness reports without a mandatory review-event schema. D21–D23 were refined
before their initial commit, not implemented as intermediate releases.

See [revision baseline and tooling context](INDEX/revision-baseline.md) for baseline
adoption, retained evidence, implementation status, and unresolved bases.

## Requirement refinement

[D31](systura-decisions-protocol/decisions/D31-express-requirement-refinement-explicitly.md) adds unpinned
Refines edges from more specific requirements to broader requirements. The relation
records contribution, not complete coverage or satisfaction; task-012 tools validate it.

## Task-012 implementation status

See [task-012 implementation status](INDEX/revision-baseline.md#task-012-implementation-status)
for completed work, acceptance limits, and unresolved relationship bases.

## Continuing requirements and existing implementation

[R6](systura-decisions-protocol/requirements/R6-detect-outdated-information.md) requires detectable
outdated information and dependency reassessment needs.
[R7](systura-decisions-protocol/requirements/R7-minimize-mechanical-maintenance.md) requires eliminating
manual repeated bookkeeping. [R8](systura-decisions-protocol/requirements/R8-keep-references-compact.md)
requires compact, unambiguous references without redundant metadata.
[R10](systura-decisions-protocol/requirements/R10-identify-decisions-needing-reconsideration.md)
requires direct reconsideration of every explicit Addresses edge after a new
material requirement revision. Non-material wording/basis edits may retain the
revision; resolving an Unknown governing value is material. Source changes also
require outgoing relationship review, which matching target pins cannot prove. No full satisfaction claim is made.

Task 010 implements retired D16's typed streams, schema-2 events, and separate
relation-aware reports over SHA versions. Its R11–R16/D17–D20 records retain that
earlier scope and historical references; they are not silently rewritten to specify
D22. Schema-1 events remain dependency reviews without rewriting. Dependency check
is not governance approval; retired-source governance blocking remains open.

[CLI-D2](systura-cli/decisions/CLI-D2-use-optional-preview-and-direct-guarded-apply.md)
selects [maintenance with optional preview and direct apply](systura-decisions-protocol/navigation-maintenance.md)
for titles, paths, lifecycle, and derived indexes. It replaces
[retired D14](systura-decisions-protocol/decisions/archived/D14-automate-navigation-and-index-maintenance.md),
which records the earlier preview-first policy. Supported repairs preserve targets and historical
evidence; no automatic semantic redirects or reassessments occur. Current maintenance
allocates distinct numbered lifecycle revisions for retire/restore (task 012).

[R9](systura-decisions-protocol/requirements/R9-separate-supporting-evidence-from-proposition-meaning.md)
and [D15](systura-decisions-protocol/decisions/D15-treat-attachments-as-unversioned-supporting-evidence.md)
retain [evidence-only attachments](systura-decisions-protocol/attachments.md), excluded from proposition
versions. Definition edits need materiality review; new evidence can require review
without a target-number mismatch.

## Earlier evaluation evidence

See [earlier evaluation evidence](INDEX/earlier-evaluation.md) for historical experiments
and their limits. They are not evidence for the current CLI operation contract.
