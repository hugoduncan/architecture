# Distinctions and application examples

This file is practical guidance, not a reproduction of ISO/IEC/IEEE 29148.
Examples are invented. The indexed term files contain terminology
paraphrases; this file applies them and adds general engineering guidance.
Do not attribute the examples or their classifications to the standard.

## Need, requirement, constraint, and design choice

Consider an order service:

- **Need:** Support staff need to determine whether an order was accepted.
- **Candidate functional requirement:** The service shall return the recorded
  acceptance status when authorized support staff query an order identifier.
- **Candidate performance requirement:** Under workload W, 95% of those queries
  shall complete within two seconds, measured at boundary B over interval T.
- **Candidate constraint:** Order records must remain in jurisdiction J because
  of an identified contractual obligation.
- **Design option:** Use an indexed relational database to retrieve status.

W, B, T, and J require project definitions; the numerical target is illustrative,
not prescribed by ISO. The candidates are not approved requirements.

A design choice can become a binding constraint when the appropriate authority
makes it mandatory. Preserve that decision and its rationale. Conversely, a
sentence containing “shall” does not establish that its author had authority to
impose the obligation.

## Stakeholder, system, and software levels

These distinguish perspectives and allocation scopes, not merely writing styles.
A stakeholder may need a safe shutdown; the system may allocate responsibilities
to hardware, software, operators, and procedures. A software requirement expresses
only the software's allocated obligation.

Do not infer that a stakeholder requirement is necessarily vague or that a
software requirement must prescribe implementation. Record refinement and
allocation links explicitly; a common noun is not a trace link.

## Function, performance, quality, and constraint

Use separate questions:

- **Function:** What behavior is required?
- **Performance:** How well must it operate, under what conditions?
- **Quality concern:** What property matters in operation, use, maintenance, or
  evolution, and how will it be evaluated?
- **Constraint:** What choices are ruled out or mandated, and by whom?

“Non-functional requirement” is often an overloaded project label. Ask what it
contains rather than treating it as a precise complement of functionality.
Security can require behavior, performance limits, and solution restrictions.
A single category label should not erase these obligations.

These are analysis prompts, not an asserted ISO classification hierarchy.

## Verification and validation

Always identify **what is being checked** and **against what reference**.

| Object and question | Working distinction |
| --- | --- |
| Implemented service: does its response meet the specified latency rule? | Verification against the requirement. |
| Service in intended use: can support staff reliably resolve the customer's problem? | Validation against the intended need and context. |
| Requirements artifact: does it satisfy specified writing and consistency rules? | Verification of the artifact against those rules. |
| Requirements artifact: does it represent actual stakeholder needs and intended use? | Validation of the requirements. |

The same test or review may contribute evidence to both activities, but the
claims differ. Neither activity is defined solely by whether a developer,
tester, customer, or stakeholder performs it. A requirement can be met while
still addressing the wrong need.

## Requirement, attribute, and rationale

Keep the obligation separate from metadata such as ID, source, priority, owner,
status, and verification method. Record why it matters as rationale, rather than
burying additional obligations in explanatory prose.

Traceability connects records; it does not establish correctness, acceptance,
or implementation. Report missing evidence even when every record has links.

## Cross-method vocabulary

Other methods can use the same word differently. For example, the local
[KAOS skill](../kaos/SKILL.md) distinguishes software-agent requirements from
environment-agent expectations. Do not silently apply that convention to all
system requirements, which may concern non-software elements. State the method,
system boundary, and mapping before combining models.

## Small review example

**Original:** “The system must be fast and user-friendly. Validation: unit tests
pass.”

**Findings:** “Fast” lacks a workload and measurable limit; “user-friendly” lacks
users, tasks, and evaluation criteria. Passing unit tests may contribute
verification evidence, but no evidence about intended-use suitability is given.

**Proposed clarification:** Separate response-time and usability obligations;
ask the responsible stakeholders to supply or approve their criteria. Record
what the unit tests check and propose a representative-use evaluation for the
usability claim. Do not invent criteria or relabel existing evidence as approval.

**Status:** Illustrative terminology review with invented examples and
additional review guidance; not an ISO conformance finding.


## Concept of operations versus operational concept

**ConOps** describes operations at the broad organizational level; **OpsCon**
describes operations around a specific system or related set of systems and its
users and operators. For example, an organization's plan for fulfilling customer
orders is different from a description of how staff operate a particular order
service within that plan. The two should connect, not be silently treated as
synonyms.
