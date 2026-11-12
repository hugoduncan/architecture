# Output templates and example

Use only the records needed for the selected format. These Markdown records are
an assistant adaptation, not a prescribed EventStorming workshop artifact. A
board can be the primary model; preserve its legend and references in the report.
For large outputs, split logical sections into linked files before a file exceeds
1,000 words. Do not replace a useful conversation with form completion.

## Session record

- System-of-interest and business question:
- Format: Big Picture / Process Modelling / Software Design
- Behavior: current / proposed, with separate views if both
- Start, end, boundary, and exclusions:
- Participants and roles actually represented:
- Missing perspectives:
- Evidence sources and limits:
- Legend and board location:
- Model checks: object, reference, stories, and evidence:
- Review status: draft / reviewed, with reviewer and scope

## Event timeline

| Occurrence ID | Domain event | Scenario / position | Preconditions or branch | Evidence / source | Status |
| --- | --- | --- | --- | --- | --- |
| E1 | Past-tense fact | Main / 1 | Trigger, if known | Path, interview, or reference | Observed / reported / inferred / proposed / unknown |

Record ordering and causal links separately where they differ. A table's row
order does not establish causality. Use branch labels or a separate diagram for
parallel paths. Link repeated occurrences to the same event type where useful.

## Detailed interaction

| ID | Type | Name or rule | Actor / owner | Input or trigger | Result / next link | Evidence and status |
| --- | --- | --- | --- | --- | --- | --- |
| C1 | Command | Imperative phrase | Role | Information used | Success and rejection events | Source or unknown |
| P1 | Policy | Whenever X, if Y, request Z | Person or mechanism | Event and condition | Command | Source or unknown |
| R1 | Information | Decision information | Reader | Origin and freshness need | Decision supported | Source or unknown |

For an aggregate candidate, record the commands it handles, invariant, required
state, and reason that state must change together. For a bounded-context candidate,
record its language, responsibility, interactions, and unresolved boundary tests.

## Hot spots and decisions

| ID | Question or disagreement | Linked records | Consequence | Next evidence or action | Proposed owner | Status |
| --- | --- | --- | --- | --- | --- | --- |
| H1 | Specific unknown | Event or interaction IDs | What depends on it | Interview, example, measurement, or decision | Role or unknown | Open |

For each decision, record the alternatives, rationale, person who actually
accepted it, and affected records. An assigned action is not a completed action.
Rank follow-up questions by business effect and uncertainty. Do not invent
numerical risk scores without evidence.

## Small illustrative example

**Question:** What happens after an order is submitted?
**Format:** Process Modelling. **Behavior:** hypothetical current behavior.
**Participants:** none; this is an AI-generated example, not validated evidence.
**Boundary:** order handling, with a payment provider outside the boundary.

Events:

| ID | Event | Branch and order |
| --- | --- | --- |
| E1 | Order submitted | Common start |
| E2 | Payment requested | After E1 if the order requires payment |
| E3 | Payment authorized | Provider success after E2 |
| E4 | Payment declined | Provider rejection after E2; alternative to E3 |
| E5 | Order confirmed | After E3, if confirmation remains allowed |

Candidate interactions:

- Customer uses basket and price information to issue **Submit order**. Accepted
  submission produces E1. Input-check rejection is a separate path still to explore.
- P1: whenever E1 occurs for an unpaid order, the order process issues **Request
  payment**. An accepted request produces E2; it does not establish authorization.
- The external provider can report E3 or E4. No response is also possible.
- P2: whenever E3 occurs, the order process issues **Confirm order**. If accepted,
  the command produces E5. E4 must not silently produce E5.

Hot spots:

- H1: What happens if authorization arrives after cancellation? Ask the order
  owner and payment specialist; this affects confirmation and refund rules.
- H2: What happens if the provider never responds or repeats a response? Inspect
  provider terms and operational incidents; this affects waiting and recovery.
- H3: Can the customer retry after E4? Ask support and product owners for examples.

The branch outcomes, policies, and owners are hypotheses in this example. No
aggregate, service, or event store is implied. A later Software Design session
could test which rule prevents confirmation of a cancelled order and which state
must be consistent to enforce it.
