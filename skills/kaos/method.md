# KAOS model semantics and checks

## Model elements

- **Goal:** a desired property of system behavior or state, at any abstraction
  level. A goal is not necessarily a software feature.
- **Domain property:** a descriptive fact or law assumed to hold in the domain.
  Give its source and applicability limits. Do not hide desired behavior here.
- **Agent:** an active software, human, device, or external-system component with
  responsibility and capabilities. Distinguish responsibility from participation.
- **KAOS requirement:** a leaf goal assigned to an agent in the software under design.
- **KAOS expectation:** a leaf goal assigned to an environment agent. Its satisfaction
  is an explicit dependency, not a software guarantee.
- **Object:** an entity, relationship, or event used in goal and operation
  statements. Define attributes, states, identity, and constraints as needed.
- **Operation:** behavior performed by an agent that changes or observes domain
  state and contributes to assigned goals.
- **Obstacle:** a condition that can prevent a goal from being satisfied.
- **Conflict:** goals that cannot be jointly satisfied under relevant conditions.

An unknown assumption is not automatically a domain property or an expectation.
Classify it when its meaning, evidence, and responsible agent are known.

## Goal statements

Use controlled prose first. State the quantified objects, condition, required
outcome, time bound, and exceptions where relevant. Distinguish:

- Achievement: a condition must eventually lead to an outcome.
- Maintenance: a condition must continue to hold in its stated scope.
- Avoidance: a forbidden condition must not occur.
- Quality optimization: a measure should improve within explicit constraints.

A target for optimization is not a Boolean guarantee until a satisfaction
criterion is defined. Identify trade-offs instead of inventing thresholds.

Use temporal logic only when it reduces ambiguity and the vocabulary is defined.
For example, `G(requested(r) -> F acknowledged(r))` says each request is eventually
acknowledged. It does **not** specify a deadline. Here `G` means always and `F`
means eventually. Define time semantics and bounded operators separately if used.
Do not claim that a formula is executable or proved without suitable tooling.

## Refinement obligations

Let `D` be the relevant domain properties, `P` a parent goal, and
`C = {C1, ..., Cn}` one proposed AND-refinement group. Check:

1. **Sufficiency:** `D ∧ C1 ∧ ... ∧ Cn ⊨ P`.
2. **Consistency:** `D ∧ C1 ∧ ... ∧ Cn` is satisfiable.
3. **Minimality:** removing a child loses sufficiency. If not, remove the
   redundant child or explain its separate role.

Record assumptions used in these checks. Check that `D` itself is consistent;
inconsistent assumptions can make an implication vacuously true. Also check that
trigger conditions can occur. A goal is not useful merely because its trigger
is impossible under the model.

An OR refinement offers alternative sufficient ways to satisfy the parent.
Each alternative can itself be an AND group. Check each alternative separately;
combining all alternatives is not the meaning of OR. Alternatives need not be
mutually exclusive. Record selection decisions separately from refinement links.

A prose argument or scenario review is useful evidence, but not a formal proof.
Label each obligation as proved, argued, counterexample found, or unchecked,
and link the supporting evidence.

## Assignment and operationalization

A leaf is ready for assignment only when its scope is precise and the responsible
agent can observe the necessary conditions and control the required effects.
If not, refine the goal, add justified communication or sensing requirements,
change the boundary, or mark the goal unrealizable under the current assumptions.
Do not allocate a goal to an agent merely because its name sounds appropriate.

For each operation, distinguish:

- Domain preconditions and postconditions: the modeled operation's possible
  execution and effects.
- Required preconditions: additional restrictions needed to preserve goals.
- Required postconditions: additional effects needed to satisfy goals.
- Required trigger conditions: conditions under which execution is required.

A permitted operation is not necessarily guaranteed to execute. Check scheduling,
availability, fairness, and external dependencies before claiming a progress goal.

## Obstacle and conflict analysis

For a candidate obstacle `O` to goal `G`, check both:

- Feasibility: `D ∧ O` is satisfiable.
- Obstruction: `D ∧ O ⊨ ¬G` for the stated goal scope and time semantics.

If only a risk hypothesis is available, label it as such. Do not report the
obstruction relation as proved. Seek a scenario or counterexample trace.

Possible responses include preventing or reducing the obstacle, detecting it
and recovering, substituting another way to meet the goal, changing the
responsible agent, or negotiating a weaker goal. Detection alone does not restore
goal satisfaction. Recovery after a deadline may reduce harm but still violate
the original goal. Record this distinction and any accepted residual risk.

For conflicts, record the involved goals and a feasible boundary condition `B`
under which `D ∧ B ∧ G1 ∧ ... ∧ Gn` is unsatisfiable. Do not confuse this with a
mere preference for a cheaper design. Obtain approval for priorities and changes.

## Applying the obligations

Use [reasoning checks](reasoning-checks.md) for concrete refinement counterexamples,
operation-contribution traces, and expectation-failure scenarios. Keep cross-cutting
constraints and design choices distinct from refinement groups. These procedures
are informal applications of the obligations above, not formal proof or new KAOS
notation. Record scenarios and limits, not just a verdict.

## Review gate

Check for orphan goals, undefined terms, hidden environmental dependencies,
unsupported domain claims, unselected alternatives, circular refinements,
unassigned leaves, missing operations, and absent verification links. Review
high-impact obstacles before minor refinements. Apply the separate
[local completion policy](completion.md) for review selection, gap disposition,
delivery status, and stopping conditions. That policy does not discharge unchecked
KAOS obligations or establish stakeholder approval.
