# Systura CLI product model

[Current CLI result contract](result-contract.md) documents the versioned envelope and operation payloads.

## Purpose and boundary

This model describes the command-line tooling as an enduring product: what it must
help people and agents accomplish, independently of a particular implementation task.
It is separate from the Systura protocol's general requirements and the task-012
implementation model. No task records are moved, superseded, or silently reallocated.

This model contains candidate high-level goals, refinements, and explicit CLI choices.
Only recorded decisions select implementation mechanisms; requirements alone do not
select an executable layout, library, or test framework.
Implementation observations are sources of possible needs, not automatic requirements.
The protocol's material-revision/pinned-link rules constrain intended behavior.
Task-012 Python tools implement material revisions and pinned links; human acceptance
is pending. Implementation does not establish requirement satisfaction, approval,
or measured performance.

## Selected public CLI boundary

[CLI-D3](decisions/CLI-D3-use-one-cli-with-explicit-protocol-command-groups.md)
selects one public CLI with explicit `decisions` and `entities` command groups and
separate protocol logic and data contracts. Future extensions may add operations,
such as analysis, that span both protocols without merging their authority or
lifecycle. [CLI-D5](decisions/CLI-D5-expose-decisions-capabilities-through-one-entry.md)
implements the Decisions route through `scripts/systura.py decisions
review|maintain|relationships OPERATION`. It replaces retired
[CLI-D4](decisions/archived/CLI-D4-require-explicit-decisions-selection-on-current-entry-points.md).
[CLI-D6](decisions/CLI-D6-route-capabilities-through-one-guarded-invocation.md)
selects direct routing through one guarded invocation. Entities and analysis remain
unsupported. Operation semantics and `systura/2` results are unchanged.

## Product maturity

[CLI-R16 — Maintain Prototype Maturity](requirements/CLI-R16-maintain-prototype-maturity.md)
sets the CLI's maturity to **prototype** for controlled use and evaluation, not
production readiness or a stable public interface guarantee. Passing tests or task
acceptance does not advance this maturity. Existing safety obligations remain in force.
This product constraint does not expand task 012 or claim requirement satisfaction.

## Big-picture goals

- [CLI-R1 — Operate Systura Models Reliably from the Command Line](requirements/CLI-R1-operate-systura-models-reliably-from-the-command-line.md): overall user outcome.
- [CLI-R2 — Make Relevant Model Information Accessible](requirements/CLI-R2-make-relevant-model-information-accessible.md): inspect records, relationships, and retained history.
- [CLI-R3 — Expose Structural Defects Without Damaging the Model](requirements/CLI-R3-expose-structural-defects-without-damaging-the-model.md): validation and trustworthy derived views.
- [CLI-R4 — Make Authorized Model Maintenance Safe and Low Effort](requirements/CLI-R4-make-authorized-model-maintenance-safe-and-low-effort.md): controlled changes without repeated bookkeeping or data loss.
- [CLI-R5 — Direct Review Attention Without Making the Judgment](requirements/CLI-R5-direct-review-attention-without-making-the-judgment.md): local freshness and explicit caller reconciliation.
- [CLI-R6 — Provide Predictable Interfaces for People and Automation](requirements/CLI-R6-provide-predictable-interfaces-for-people-and-automation.md): discoverability, result contracts, targeting, and honest errors.

- [CLI-R7 — Expose the Proposition Graph as Reusable Data](requirements/CLI-R7-expose-the-proposition-graph-as-reusable-data.md): a documented graph boundary for viewers and other independent consumers.

CLI-R2–R7 have Related to links to CLI-R1 for discovery only. These links do not
assert formal refinement, validity dependence, or requirement satisfaction. No
review pins are invented between pending requirements.

## First lower-level refinements

| Parent | Child obligations |
|---|---|
| CLI-R2 | [CLI-R8 — Retrieve Selected Propositions and Their Neighbors](requirements/CLI-R8-retrieve-selected-propositions-and-their-neighbors.md), [CLI-R9 — Retrieve Revision History Without Guessing Exact Content](requirements/CLI-R9-retrieve-revision-history-without-guessing-exact-content.md) |
| CLI-R3 | [CLI-R10 — Validate Records and Rebuild Derived Indexes](requirements/CLI-R10-validate-records-and-rebuild-derived-indexes.md) |
| CLI-R4 | [CLI-R11 — Apply Explicit Changes Against Reviewed Inputs](requirements/CLI-R11-apply-explicit-changes-against-reviewed-inputs.md), [CLI-R12 — Maintain Navigation Without Changing Relationship Bases](requirements/CLI-R12-maintain-navigation-without-changing-relationship-bases.md) |
| CLI-R5 | [CLI-R13 — Report and Reconcile Direct Relationship Bases](requirements/CLI-R13-report-and-reconcile-direct-relationship-bases.md) |
| CLI-R6 | [CLI-R14 — Document and Distinguish Operation Results](requirements/CLI-R14-document-and-distinguish-operation-results.md) |
| CLI-R7 | [CLI-R15 — Export a Coherent Node and Edge Dataset](requirements/CLI-R15-export-a-coherent-node-and-edge-dataset.md) |

Refines points from each child to its broader parent. These are partial contributions,
not a complete decomposition or proof of parent satisfaction. CLI-R1 remains the overall
outcome, connected to the goal set by the existing Related to links. No new implementation
decisions, task reallocations, or review pins are introduced.

## Operation coordination

[CLI-R17](requirements/CLI-R17-coordinate-local-repository-operations.md) requires
serialized local repository operations and explicit interruption handling.
[CLI-D2](decisions/CLI-D2-use-optional-preview-and-direct-guarded-apply.md)
retains one exclusive worktree operation lock, atomic replacement, and retained
multi-file recovery. It covers reads and previews as well as apply/recovery; this
is CLI policy, not a protocol concurrency mandate. No lock spans human review.
[Task 013](../../../munera/closed/013-systura-cli-operation-lock/design.md) implements this
extension separately from task 012's historical acceptance scope.

## Evidence and next refinement

[Historical tooling observations](tooling-observations.md), recorded at `e0cc082`
before task-012 implementation, distinguish inspected commands/source, failed
whole-repository validation, and successful isolated structural generation.
The current CLI cannot generate requirement meaning; these obligations were authored
from the user intent and inspection. Existing maintenance tooling derives their indexes.

[Task-012 allocation](../../../munera/closed/012-systura-material-revision-tooling/product-allocation.md)
now maps CLI-R8–CLI-R15 to task obligations, including discovery, graph export and
Refines validation. It does not replace product requirements or claim satisfaction.
Task-012 implementation and the bounded docs, test-shaper and code-shaper reviews
are complete; human acceptance remains pending. See the
[review results](../../../munera/closed/012-systura-material-revision-tooling/acceptance-review-results.md)
for evidence, resolved blockers and remaining non-blocking concerns.
Review the product/task boundaries before further elaboration.

## Selected write interaction

[CLI-D2](decisions/CLI-D2-use-optional-preview-and-direct-guarded-apply.md) replaces
CLI-D1 and D14 with optional previews and direct explicit apply, while preserving
coordination, bounded navigation repair, semantic inputs, and guarded publication.
Task-012 R22/R23/D27/D28 remain historical allocations; their token policy does not
govern this selected interaction. Task 022 implements default preview and direct
`--apply` across all three entry points. Saved-preview/token arguments are rejected.
The [implementation acceptance review](../../../munera/closed/022-simplify-cli-approval-flow/acceptance-review.md)
records completed review and bounded CLI/viewer-contract and viewer-process regression.
This evidence does not establish human acceptance, full browser regression, semantic
approval, or production readiness.
