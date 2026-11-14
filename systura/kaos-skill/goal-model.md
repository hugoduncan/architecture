# Goals, refinements, and allocation

The canonical statements and satisfaction criteria are in the Systura requirement
records. Resolve IDs through the [requirements index](../requirements-index.tsv).
All goals are draft interpretations; sources and classification are in each record.
Priority is not ranked: A2 must decide priorities if goals conflict. No goal here
is approved merely because its source is the current skill.

## Goal inventory

| Goal | Desired property | Kind | Allocation |
|---|---|---|---|
| KAOS-R1 | A completed invocation yields a reviewable goal-oriented model | Achievement, scoped to completed invocations | Composite process goal |
| KAOS-R2 | Scope is explicit before refinement | Maintenance | A1 requirement |
| KAOS-R3 | Claims retain source and evidence status | Maintenance/avoidance | A1 requirement |
| KAOS-R4 | Domain terms and agent capabilities support allocation | Maintenance | A1 requirement |
| KAOS-R5 | Refinements and single-agent assignments are explicit | Maintenance | A1 requirement |
| KAOS-R6 | Important obstacles and conditional conflicts are examined | Achievement before delivery | A1 requirement |
| KAOS-R7 | Selected software leaves have operational meaning | Maintenance | A1 requirement |
| KAOS-R8 | Coverage checks and validation gaps are reported accurately | Achievement before delivery | A1 requirement |
| KAOS-R9 | Report maturity and the next decision match available evidence | Maintenance/avoidance | A1 requirement |
| KAOS-R10 | Work and output remain within authorization | Maintenance/avoidance | A1 requirement |
| KAOS-R11 | Material intent decisions receive explicit owner disposition | Conditional achievement | A2 expectation; agreement unconfirmed |
| KAOS-R12 | Domain and external responsibility claims receive owner review | Conditional achievement | A3 expectation; agreement unconfirmed |

R1 does not promise validated requirements on every invocation. R11 and R12
support the optional progression from reviewable draft to validated intent; their
failure must not be hidden by broadening R1 into a validation guarantee.

## Refinement groups

| Group | Parent | Children, AND within row | Alternative set / selection |
|---|---|---|---|
| RF1 | KAOS-R1 | KAOS-R2, R3, R4, R5, R6, R7, R8, R9 | ALT-MODEL; selected for this draft |

All abbreviated R IDs in the table have the `KAOS-` prefix. RF1 is one conjunctive
group, not eight alternative ways to meet R1. R10 is a cross-cutting authorization
constraint, not a child asserted necessary to the semantic sufficiency of R1.
R11–R12 are conditional validation dependencies, not mandatory inputs to a draft.
This distinction avoids a false implication that a nonresponsive reviewer makes
honest draft reporting impossible.

### RF1 evidence status

- **Sufficiency: argued, not proved.** Under U1 and U3, the children provide scope,
  provenance, domain terms, allocation, risk analysis, operational meaning, checks,
  and accurate reporting. Together they support the stated reviewability goal.
  Human usefulness remains unvalidated; this is not an argument for full correctness.
- **Consistency: argued, not proved.** A case with readable local sources, a
  selected boundary, capable agents, and explicit unresolved owner review permits
  all children simultaneously. This invocation is a concrete trigger witness.
  Draft status permits gaps without claiming they are resolved. Domain assumptions
  have no identified contradiction in this limited reading, not a formal model check.
- **Minimality: unchecked.** Scope and vocabulary, and evidence and reporting,
  overlap. Removing each child needs independent counterexample review before
  declaring this a minimal KAOS refinement. No redundancy-free claim is made.

### Output alternatives, not goal alternatives

The skill permits a small single document or linked split records. For this model,
KAOS-D3 selects Systura records plus KAOS tables. These are representation choices,
not independently checked OR refinements of R1. No competing sufficient goal-level
OR alternative has been established; none is silently combined with RF1.
Formal logic and prose likewise are notation choices, not different stakeholder goals.

## Assignment feasibility and validation

A1 can perform the local analysis and authorized writes. It cannot guarantee
external truth, replies, or agreement; R3, R8, and R9 require visible qualifications
instead. The software leaves apply to A1 behavior, not the passive Markdown files.

R11 is assigned to A2 and R12 to an application-specific A3. Their acceptance and
capabilities remain unconfirmed. Monitor each dependency by recording the owner
response, scope, and evidence; absent or adverse review keeps validation open.
A4 has no allocated goal because the draft assumes only currently available access,
not a new hosting service obligation.

The review obligations are refinement minimality, boundary confirmation, evidence
availability, and external-owner agreement. See [verification](verification.md).
