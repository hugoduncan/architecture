# Systura CLI product model

## Purpose and boundary

This entity describes the command-line tooling as an enduring product: what it must
help people and agents accomplish, independently of a particular implementation task.
It is separate from the Systura protocol's general requirements and the task-012
implementation model. No task records are moved, superseded, or silently reallocated.

This first pass contains candidate high-level requirements only. It does not select
an executable layout, command spelling, storage architecture, library, or test framework.
Implementation observations are sources of possible needs, not automatic requirements.
The protocol's material-revision/pinned-link rules constrain intended behavior; current
tools do not yet implement them. No satisfaction, approval, or performance claim is made.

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

## Evidence and next refinement

[Tooling observations](tooling-observations.md) distinguish inspected commands/source,
failed whole-repository validation, and successful isolated structural generation.
The current CLI cannot generate requirement meaning; these obligations were authored
from the user intent and inspection. Existing maintenance tooling derives their indexes.

Next review the product goal boundaries with the user, then refine concrete operation
requirements and select CLI implementation decisions. Compare task 012's allocations
against the accepted product model explicitly rather than silently treating task choices
as the permanent product architecture. No such reconciliation is performed in this pass.
