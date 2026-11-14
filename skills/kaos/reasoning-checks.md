# Applying KAOS obligations through reasoning challenges

These informal procedures help apply the refinement, allocation, operationalization,
and obstacle obligations in [method.md](method.md). Their exact steps are local
practice, not claimed quotations or formal procedures from the cited papers.
The [completion policy](completion.md) selects review effort and reports limits;
it does not change KAOS semantics.

## Distinguish the relationship before checking it

- **Refinement:** children jointly, or alternative groups separately, are intended
  to be sufficient for the parent under stated domain properties.
- **Cross-cutting constraint:** an obligation restricts several goals or operations.
  Do not force it into a refinement merely to make every record a child.
- **Environmental dependency:** a goal needs behavior outside the software boundary.
  State the expectation, owner, scope, and agreement. An expectation can also be
  a refinement child when it contributes to the parent's sufficiency.
- **Design alternative:** a representation or implementation choice is not an OR
  refinement unless each alternative has an independently supported sufficiency claim.

These distinctions guide interpretation; they do not introduce new KAOS notation.
Keep refinement selection separate from choice approval and source evidence.

## Challenge an important refinement

Use the group's parent P, domain properties D, and selected children C.

| Obligation | Procedure | Evidence to record |
|---|---|---|
| Sufficiency | Try to construct a feasible scenario where D and every child hold but P fails. Check boundary and failure conditions, not only normal operation. | Scenario, assumptions, and whether it is a counterexample or why it is excluded |
| Consistency | Construct a feasible scenario where D and all children hold together. Check that triggers can occur and time bounds agree. | Witness and limits; any contradiction found |
| Minimality | Remove each child in turn. Seek a scenario where D and the remaining children hold but P fails. | Removed child and witness, or unresolved redundancy question |

A failed search for a counterexample is not a proof. Classify each obligation as
proved, argued, counterexample found, or unchecked and link the evidence. Record
any analysis bounds. For minimality, a successful removal witness supports the
necessity of that child; it does not refute the full group. If a child appears
redundant, remove it or state its separate purpose without claiming minimality.
For OR alternatives, apply these checks to each group independently.

## Challenge the causal contribution of an operation

For each important software leaf, explain:

1. What the agent can observe, including the trigger.
2. What action it takes and what it controls.
3. What state changes or observations result.
4. Why those effects contribute to the leaf goal under the domain assumptions.
5. Which external conditions, scheduling, availability, or fairness remain necessary.

Ask: **Can this operation execute exactly as specified while the goal still fails?**
Try a concrete trace. If yes, strengthen the required conditions, refine or
reallocate the goal, or retain an explicit gap. A changed goal or scope needs
owner approval; do not silently weaken it. Merely naming an operation after its
goal is not an explanation of its contribution.

Example: an operation sends a request within one second, but a goal requires
recoverable storage within two seconds. Sending can succeed while storage fails.
Identify the storage expectation or missing software behavior; the send operation
alone does not establish durability. A trigger condition alone also does not
establish that a scheduler will run the operation in time.

## Challenge an environmental dependency

Withhold the expected cooperation in a concrete scenario. Ask which goals fail,
which remain achievable, how the failure is observed, and what response is possible.
Keep loss of goal satisfaction distinct from honest reporting or damage reduction.
An absent reviewer can prevent validated intent while still permitting a draft.
An outage can violate a deadline even if retry later succeeds.

Record the expectation, witness, affected goals, response, and residual exposure.
Do not interpret absence of a response as agreement. If the owner or capability
is unknown, retain the assignment gap.

## Record the challenge, not just the verdict

Use [review records](review-records.md). Link each argument to a model ID, scenario,
assumptions, and evidence. Record counterexamples, resulting changes, and remaining
obligations. A structural link check is separate evidence; it cannot establish
sufficiency, causal contribution, intended-use fitness, or stakeholder approval.
