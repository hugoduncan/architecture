# KAOS records and example

These Markdown records are local conventions, not an official KAOS exchange
format. Keep stable IDs when statements change. Link by ID, not just by title.
Omit empty tables in small models; report gaps explicitly.
Add [completion and challenge records](review-records.md).

## Model header

- System-of-interest and purpose:
- Software boundary and environment:
- Stakeholders and decision owners:
- Current or desired system:
- Sources and evidence limits:
- Glossary, units, and time semantics:
- Open assumptions and questions:

## Goals

| ID | Statement | Kind | Source / rationale | Priority / owner | Status |
| --- | --- | --- | --- | --- | --- |
| G1 | Quantified condition and required outcome | Achievement / maintenance / avoidance / quality | Source link | Stakeholder | Proposed / accepted / unresolved |

For precise goals, add a formal statement and its defined vocabulary. For
quality goals, include the measure, target, workload, and measurement method.

## Refinement groups

| ID | Parent | Children (AND within group) | Alternative set | Selection | Evidence |
| --- | --- | --- | --- | --- | --- |
| RF1 | G1 | G2, G3 | ALT1 | Proposed | Sufficiency, consistency, minimality checks |
| RF2 | G1 | G4 | ALT1 | Not selected | Independent checks |

RF1 and RF2 are OR alternatives. G2 and G3 are jointly required by RF1.
An unselected alternative is not an active requirement.

## Domain, agents, and operations

| ID | Domain property | Evidence | Limits / uncertainty |
| --- | --- | --- | --- |
| D1 | Descriptive statement | Source | Applicability |

| ID | Object / relationship / event | Attributes, states, constraints |
| --- | --- | --- |
| OBJ1 | Domain term | Definition |

| ID | Agent | Inside software boundary? | Observes | Controls |
| --- | --- | --- | --- | --- |
| AG1 | Responsible component or role | Yes / no | Available information | Available effects |

| Leaf goal | Classification | Responsible agent | Feasibility / agreement |
| --- | --- | --- | --- |
| G2 | KAOS requirement / KAOS expectation | AG1 | Capability evidence and owner confirmation |

| ID | Operation / agent | Goals | Domain pre/post | Required pre/post/trigger |
| --- | --- | --- | --- | --- |
| OP1 | Action / AG1 | G2 | Execution and effects | Goal-specific constraints |

## Obstacles, conflicts, and decisions

| ID | Obstacle | Obstructed goal | Feasibility / witness | Response | Residual risk |
| --- | --- | --- | --- | --- | --- |
| O1 | Condition | G2 | Evidence or hypothesis | New goal, operation, or decision | Remaining exposure |

| ID | Conflicting goals | Boundary condition | Options | Decision / owner |
| --- | --- | --- | --- | --- |
| CF1 | G2, G3 | Feasible condition | Trade-offs | Proposed or accepted resolution |

## Evidence and trace links

| Goal | Refinement / domain dependencies | Agent | Operation | Check: object / reference / method | Result / evidence |
| --- | --- | --- | --- | --- | --- |
| G2 | RF1 / D1 | AG1 | OP1 | Requirements verification / validation or implementation verification | Unchecked or actual evidence |

Include tests for triggering conditions, deadlines, forbidden states, and relevant
obstacles. For expectations, include how the dependency is checked or monitored
and what happens when it fails. End with unresolved decisions and their effects.

## Small example: durable request intake

Illustrative draft; no validation evidence.

**Boundary:** the intake service is software under design. Its storage provider
is an environment agent. A request is identified by a unique ID. Time is measured
from receipt by the service. “Durable” means recoverable after a service restart;
the provider's own failure scope still needs agreement.

- **G1:** Every valid received request becomes durable within two seconds.
- **G2:** The intake service submits each valid received request to the provider
  within one second, preserving its ID and payload.
- **G3:** The provider makes each submitted request durable within one second
  after submission, preserving its ID and payload.
- **RF1:** G2 AND G3 refine G1. G2 is a requirement assigned to the intake service;
  G3 is an expectation assigned to the provider, not an intake guarantee.
- **D1 (unverified):** The two intervals use compatible elapsed-time semantics;
  submission has the same event boundary in both statements.

Under D1, the two bounds give a sufficiency argument for G1. This is not a proof
of implementation correctness. Consistency and minimality still need review.
The provider capability and agreement for G3 remain unresolved.

**OP1: SubmitRequest**, performed by the intake service, serves G2. Its domain
precondition is a received request; its required precondition is validity. Its
required trigger is a valid received request not yet submitted. Its required
postcondition preserves ID and payload at submission. Scheduling must enforce
the one-second bound; a postcondition alone cannot establish it.

**O1:** A provider outage lasts more than two seconds after receipt. If requests
cannot become durable during that outage, a valid request received at its start
witnesses obstruction of G1. This depends on the provider failure model.

Retry after recovery does not satisfy the original deadline. Options include
an independent durable path, a narrower availability scope, or a changed goal.
Each needs review and owner approval. Do not silently select one.

**Evidence plan:** test submission timing and payload preservation; test durable
recovery; review the provider contract; exercise an outage trace. All checks are
currently unchecked. The key open decision is whether G1 must hold during a
provider outage, because it changes both the boundary and the viable designs.
