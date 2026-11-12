# Records and example

These records are local Markdown conventions, not official Problem Frames
notation. Use stable IDs. Omit empty tables, but report missing evidence. In an
optional diagram, label the machine, domains, interfaces, and requirement links
explicitly; do not rely on color or an unexplained arrow style.

## Scope

- System-of-interest, purpose, and analysis question:
- Current or desired behavior:
- Machine under development:
- World boundary and exclusions:
- Stakeholders and reviewers:
- Sources and evidence limits:
- Glossary, units, and time semantics:

## Context and domain properties

| ID | Domain / machine | Role and characteristics | Given / designed | Source / uncertainty |
| --- | --- | --- | --- | --- |
| M1 | Machine name | Software under development | Designed | Scope source |
| D1 | World domain | Causal / lexical / biddable properties | Given or designed | Evidence |

| ID | Phenomenon and meaning | Controlling domain | Shared with | Limits / source |
| --- | --- | --- | --- | --- |
| P1 | Event, state, or value | D1 | M1 or other domain; private if none | Accuracy, timing, units |

| ID | Domain property or assumption | Relevant domains / phenomena | Status and evidence |
| --- | --- | --- | --- |
| A1 | Descriptive statement | D1 / P1 | Supported fact / unverified assumption |

## Requirements and subproblems

| ID | Required world condition | PF references | PF constrains | Source / status |
| --- | --- | --- | --- | --- |
| R1 | Outcome, limits, and failure scope | Domain and phenomenon IDs | Domain and phenomenon IDs | Stakeholder source; proposed / accepted |

| ID | Requirement | Candidate frame | Role mapping | Fit / mismatch |
| --- | --- | --- | --- | --- |
| SP1 | R1 | Basic frame or unmatched | Machine role, world roles, interfaces | Rationale and open issues |

For each subproblem record:

- Candidate interface specification and controlled phenomena:
- Domain properties and assumptions used:
- Argument from specification and domain properties to requirement:
- Counterexample sought or found:
- Checks: object, reference (model rules, requirements, or stakeholder intent), and evidence:

## Concerns and composition

| ID | Subproblems / requirements | Concern or counterexample | Options / decision owner | Status / evidence needed |
| --- | --- | --- | --- | --- |
| C1 | SP1 / R1 | Gap in the argument | Responses, without assuming selection | Unresolved or supported resolution |

| Subproblems | Shared domains / phenomena | Interference or dependency | Combined obligation | Evidence / status |
| --- | --- | --- | --- | --- |
| SP1, SP2 | IDs | Conflicting control, ordering, or assumptions | What must hold together | Unchecked or actual result |

End with review coverage and the most important unresolved decision.

## Example: cold-room temperature display

This is an illustrative draft. All targets and domain properties below are
invented for the example, not verified equipment capabilities.

**Scope:** M1 is display-control software. D1 is the room and sensing equipment,
a causal domain. D2 is the display device, a causal domain. A viewer is a
stakeholder; viewer behavior is outside this small subproblem.

**Phenomena:**

- P1: actual room temperature, controlled by D1 and private to the world.
- P2: sampled temperature, controlled by D1 and shared with M1.
- P3: display command, controlled by M1 and shared with D2.
- P4: visible temperature, controlled by D2 and observable in the world.

**R1 (proposed):** During normal operation after initialization, the visible
temperature differs from the current room temperature by at most 0.5 °C.
R1 references D1/P1 and D2/P4; it constrains the relationship of D2/P4 to D1/P1.
The machine cannot read P1 directly.

**SP1:** Information Display. D1 fills the information-domain role; D2 fills the
display role. M1 must preserve the meaning of measurements on the way to the
visible value. This frame match does not establish R1.

**Candidate specification S1:** On each P2 sample, M1 issues P3 with the same
numeric value within 0.1 seconds.

**Assumed world properties:**

- A1: Samples arrive at intervals of at most 1 second and represent temperature
  at arrival, with error at most 0.1 °C.
- A2: D2 applies commands in order within 0.1 seconds, holds the value until the
  next update, and introduces no additional numeric error.
- A3: Room temperature changes by at most 0.2 °C per second.

After the first display update, the held sample can be up to 1.2 seconds old.
Under A1–A3 and S1, the error is at most `0.1 + (1.2 × 0.2) = 0.34 °C`.
This informal bound supports R1 only within those assumptions.

**Counterexample:** The sensor stops delivering samples while room temperature
rises. S1 still holds for every received sample, but the display becomes stale
and can violate R1. A1 no longer holds.

**Open decision:** Must R1 hold during sensor failure? An unavailable indicator
could avoid a misleading numeric value, but it would require an agreed change
or additional requirement; it does not satisfy the original numeric bound.

**Evidence needed:** Check sensor accuracy, delivery timing, display behavior,
and the temperature-rate bound. Test delayed updates and sensor loss. No checks
have been run. If alarm control is added as another subproblem, analyze its shared
sensor assumptions and any competing control of the display before composition.
