# Systura development description

## Modeled subjects

- [Systura viewer](systura-viewer/INDEX.md) — proposed requirements for model and link
  exploration, consistency inspection, and explicitly authorized no-source-change
  link reconciliation. Separate from the CLI and EventStorming viewer models.

- [Systura CLI](systura-cli/INDEX.md) — candidate product-level goals for command-line
  tooling, elicited from current commands and intended protocol outcomes. Separate
  from task-012 implementation requirements/decisions; no task reallocation implied.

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
[D21](systura/decisions/D21-use-per-proposition-revision-numbers.md) selects revision
identity and lifecycle rules, and
[D23](systura/decisions/D23-require-proposition-fields-and-revision-metadata.md)
selects required fields with revision metadata. See the [glossary](systura/glossary.md).

Recorded propositions do not guarantee completeness or consistency. Benefits remain
unmeasured unless evidence states otherwise.

## Material revisions and local review — implemented, human acceptance pending

[R18](systura/requirements/R18-preserve-revision-identity-across-history-rewrites.md)
requires identity and review currency to survive ancestry-only rewrites. The user
selected human-readable per-proposition sequence numbers rather than opaque IDs.

- **D21 replaces D12:** `Revision: N` identifies materially unchanged proposition
  meaning, not byte-identical content. Review decides materiality; wording, navigation,
  and reconciled target-basis edits may retain the number. Git retains exact states.
  Lifecycle transitions always revise; established material replacement rules remain.
- **[D22](systura/decisions/D22-use-revision-pinned-links-for-local-review.md)
  replaces D16:** compare relationship target pins with current target numbers. Review
  locally; only material source changes propagate. No mandatory separate ledger for
  freshness detection. Matching pins are not approval or evidence of source review.
- **D23 replaces D8:** retain substantive fields and add revision metadata.
- **[D24](systura/decisions/D24-pin-reviewable-relationship-target-revisions.md)
  replaces D4:** pin Depends on and Addresses targets, e.g. `R6@2`; retain unpinned
  Affects, Replaces, and Related to. Reindex/maintenance must not manufacture bases.

D4, D8, D12, and D16 are retired in the model. The independent protocol now specifies
material revision markers, pinned links, local review, pending-state handling, and
freshness reports without a mandatory review-event schema. D21–D23 were refined
before their initial commit, not implemented as intermediate releases.

At adoption baseline `33f57a7`, all 63 indexed definitions carried `Revision: 1`,
including archives and task-010/KAOS models. That baseline records meanings at
adoption, not reconstructed earlier history. Following explicit review and target
rechecks, 90 reviewable links received `@1`; 22 unresolved/adverse links remained
unassessed without pins. These are historical adoption counts, not current totals.
[Baseline adoption and scoped review](baseline-adoption/INDEX.md) retain the reasons.
Basis-only edits retain source revision 1; pin publication is recorded separately from
the baseline. Matching pins are not approval, satisfaction, or archived reactivation.

Task-012 Python tools implement numbered revisions, pinned links and freshness; old
SHA/assessment-event commands are removed. Human acceptance remains pending.
Existing evidence is unchanged. Current use is internal: no compatibility adapter or
general migration path is needed. Do not treat old tool output as numbered-revision
conformance evidence or feed pinned syntax to the old parser.

Concurrent material identity conflicts still need explicit review; automatic semantic
classification is not promised. The protocol serializes recording and rechecks input
states. Non-material exact states can share a revision; exact audit retrieval needs
occurrence/provenance rather than an arbitrary representative. Required history must
remain retained in Git. D5/D10's original D4 dependencies and D14's D12 dependency
remain explicit pending parser/maintenance reconciliation, not automatic redirection.

Read the [revision design guide](systura/working-with-versions.md) for the selected
behavior and the separately labelled [existing commands](systura/revision-tooling.md)
for the task-012 commands. No new runtime verification or maintenance saving is claimed.

## Requirement refinement

[D31](systura/decisions/D31-express-requirement-refinement-explicitly.md) adds unpinned
Refines edges from more specific requirements to broader requirements. The relation
records contribution, not complete coverage or satisfaction; task-012 tools validate it.

## Task-012 implementation status

[Task 012](../munera/open/012-systura-material-revision-tooling/design.md) allocates
R19–R27 and D25–D30/D32 under entity `task-012-material-revision-tooling`. These define
parser/refinement validation, discovery/graph export, guarded writes, maintenance, command
behavior, and real-Git acceptance. Task-012 implementation and the bounded docs,
test-shaper and code-shaper reviews are complete; human acceptance remains pending.
The [review results](../munera/open/012-systura-material-revision-tooling/acceptance-review-results.md)
record verification, resolved blockers and remaining non-blocking concerns.
General D21–D24 dependencies use committed revision-1 pins; task Addresses links
remain unassessed without separate review against committed, non-pending targets.
The original reconciled pins and outstanding bases are preserved; task records
add their own edges. No compatibility layer or automatic live review is planned.

## Continuing requirements and existing implementation

[R6](systura/requirements/R6-detect-outdated-information.md) requires detectable
outdated information and dependency reassessment needs.
[R7](systura/requirements/R7-minimize-mechanical-maintenance.md) requires eliminating
manual repeated bookkeeping. [R8](systura/requirements/R8-keep-references-compact.md)
requires compact, unambiguous references without redundant metadata.
[R10](systura/requirements/R10-identify-decisions-needing-reconsideration.md)
requires direct reconsideration of every explicit Addresses edge after a new
material requirement revision. Non-material wording/basis edits may retain the
revision; resolving an Unknown governing value is material. Source changes also
require outgoing relationship review, which matching target pins cannot prove. No full satisfaction claim is made.

Task 010 implements retired D16's typed streams, schema-2 events, and separate
relation-aware reports over SHA versions. Its R11–R16/D17–D20 records retain that
earlier scope and historical references; they are not silently rewritten to specify
D22. Schema-1 events remain dependency reviews without rewriting. Dependency check
is not governance approval; retired-source governance blocking remains open.

[D14](systura/decisions/D14-automate-navigation-and-index-maintenance.md) provides
[preview-first maintenance](systura/navigation-maintenance.md) for titles, paths,
lifecycle, and derived indexes. Supported repairs preserve targets and historical
evidence; no automatic semantic redirects or reassessments occur. Current maintenance
allocates distinct numbered lifecycle revisions for retire/restore (task 012).

[R9](systura/requirements/R9-separate-supporting-evidence-from-proposition-meaning.md)
and [D15](systura/decisions/D15-treat-attachments-as-unversioned-supporting-evidence.md)
retain [evidence-only attachments](systura/attachments.md), excluded from proposition
versions. Definition edits need materiality review; new evidence can require review
without a target-number mismatch.

## Earlier evaluation evidence

[Evaluation](systura/evolution-evaluation.md) and
[prototype results](systura/revision-prototype.md) compare earlier identity and authority
choices. D10 retains document authority. These experiments neither demonstrate current
pin-tool support nor adopt the prototype ledger/snapshot mechanism.
