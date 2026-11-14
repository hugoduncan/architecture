# Operations and trace coverage

Operations below belong to A1. They describe required behavior, not an implemented
state machine. IDs identify constructs in this description only. Every
software leaf has an operation; each operation serves at least one software leaf.

## Domain execution and required behavior

| Operation / goals | Inputs and domain precondition | Domain postcondition and output | Required precondition, trigger, and postcondition |
|---|---|---|---|
| OP1 Scope / G2, G10 | Request available; invocation exists | Scope record or question produced; invocation becomes scoped or awaiting input | Trigger: new request or material scope change. Before refinement, identify boundaries, authorized output, and the completion target (intended use, critical concerns, required evidence, and decision owner). Missing material facts produce questions, not assumed agreement. |
| OP2 Ground / G3 | Accessible sources and candidate claims | Source register and claim classifications created or updated | Trigger: a claim enters or changes in the model. Mark evidence limits; code-only intent and unread papers cannot become verified intent or source conformance. |
| OP3 Model capabilities / G4 | Scoped claims and candidate terms/agents | Domain and agent tables produced | Trigger: new term, agent, or assignment proposal. Before allocation, define needed observations and controls; unavailable capability remains a gap. |
| OP4 Refine and allocate / G5 | Parent goals, domain terms, candidate agents | Goal groups, alternatives, obligations, and assignments recorded | Trigger: a selected goal lacks actionable allocation, or an accepted change affects it. Preserve AND/OR meaning and one owner per leaf; record each proof-obligation status. |
| OP5 Analyze risk / G6 | Goals, assumptions, possible failures | Obstacle/conflict records and resolution options produced | Trigger: important goal proposed or changed. Distinguish witness from proof, obstruction from conflict, and proposed resolution from approval. Accepted changes trigger OP3/OP4 again. |
| OP6 Operationalize / G7 | Selected software leaves and capabilities | Operation and check specifications produced | Trigger: selected leaf added or changed. Separate domain execution from required conditions and scheduling assumptions; expose unobservable triggers. |
| OP7 Review / G8 | Candidate model and available responses | Coverage findings, scenario outcomes, and evidence gaps recorded | Trigger: proposed delivery or material model change. Check both trace directions; challenge important refinements, causal contributions, and expectations with concrete scenarios. Record assumptions, selection reasons, and unchecked obligations; keep verification, validation, and execution evidence distinct. |
| OP8 Deliver / G9, G10 | Candidate output, authorization, review findings | Independent description and candidate findings delivered; invocation becomes reported | Trigger: scoped model ready for delivery, including a useful draft. Require OP7 findings before delivery. Report delivery, verification, intent validation, and external agreement separately. State material gap consequences, permitted work, and resolution paths. Apply the bounded stopping rule or report partial work. Do not update an authoritative model in the analysis pass; obey document size and scope limits. |

Inputs are not assumed correct merely because they are available. An operation
may detect an unresolved precondition and emit a gap instead of a completed
analysis. The report must retain that distinction. No elapsed-time bound or
scheduler fairness is established; OP8 is not a guarantee that every invocation
will terminate or survive a host failure.

## Environmental interactions

| Interaction | Owner / expectation | Input → possible effect | Failure behavior |
|---|---|---|---|
| EH1 Resolve intent | A2 / G11 | Focused question and options → approval, rejection, deferral, or no reply | OP7/OP8 retain draft status and the unresolved decision; silence is not consent |
| EH2 Review external claims | A3 / G12 | Evidence and assigned responsibility → scoped confirmation or challenge | Record unavailable or adverse review; do not claim capability or agreement |
| EH3 Retrieve sources | A4 / no allocated expectation | Authorized request → bytes or error | OP2 records access limits; unavailable evidence is not invented |

A1 controls issuing EH1/EH2 requests, not receiving an answer. The current user
clarification establishes independent description output; it does not approve the proposed boundary
or establish agreement to every environmental expectation.

## Acceptance scenarios to execute later

- **Normal:** complete source package and named owners; follow OP1–OP8 and trace
  each selected leaf to its source, agent, operation, and check.
- **Boundary:** request leaves human/software allocation ambiguous; OP1 asks and
  OP4 does not silently treat the human as software.
- **Failure:** source access fails, an owner is unavailable, or a capability is
  missing; OP2/OP3 expose the gap and OP8 reports a draft.
- **Change:** owner accepts a conflict resolution; OP5 triggers renewed refinement,
  allocation, and review, preserving the changed goal's meaning and evidence status.

These are future behavioral checks of skill execution. Writing this model does
not establish that all scenarios pass across assistant invocations.
