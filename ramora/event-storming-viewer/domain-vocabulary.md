# EventStorming viewer domain vocabulary

Terminology for inspection and approval, not the example business. Approval is
authoritative without authentication or identity verification; implementation and
unresolved lifecycle policies remain pending.

## Sources and trace convention

- **N:** [EventStorming notation](../../skills/event-storming/method.md).
- **J:** [current JSON format](../../skills/event-storming/viewer/data-format.md).
- **R:** [requirements R1–R8](requirements.md).
- **A:** [approval requirements R9–R13](requirements/approval.md), including
  confirmed user decisions S5/S6.
- **K:** [KAOS objects/agents](requirements/kaos/domain-and-agents.md).

Tables trace definitions to sources and requirements, not verification evidence.
J describes implementation; A/K approval mechanics are proposed except S5/S6.

## Board and inspection

| Term | Meaning and distinctions | Source; requirements |
| --- | --- | --- |
| Board | EventStorming model organized for inspection: session context, notes, and explicit relationships. Not the business itself. | J; R1/R2 |
| Record / board record | A symbolic assertion or structured collection of assertions. “Board record” means the complete encoded board, not an individual note. | R/J; R1/R4 |
| Board snapshot | Complete board values at a particular review point, including custom fields; immutable during review. Filename is not identity. KAOS OBJ1. | K/A; R5/R10 |
| Accepted board | Structurally valid board loaded by the viewer. Accepted does not mean approved or factually validated. | R; R4 |
| Note / occurrence | A typed board entry with a distinct occurrence ID. Occurrence identifies its representation in a scenario, not proof of an actual business event. | R/J; R1 |
| Note type / event type | Note type is a notation category such as command or event. Event type is a recurring business fact kind, potentially represented by several event occurrences. Custom `eventType` is uninterpreted in version 1. | N/J; R1 |
| Session context | Business question, modeling format, boundary/exclusions, current/proposed designation, participants, and review limits. Not browser-tab state. | J/R; R2 |
| Column / lane | Column: coarse earlier/later position. Lane: named flow or perspective. Neither establishes cause or service boundaries. | J; R1 |
| Relationship / condition | Directed, labeled connection between occurrences; optional condition qualifies it. `precedes` expresses order, not causation. | N/J; R1 |
| Inspection view | Presentation of a snapshot with selection, filters, zoom, and details; changes presentation, not assertions. KAOS OBJ2. | K; R3/R10 |
| Matching population | Notes satisfying search/type filters. Not an approval scope. | R/J; R3/R10 |
| Settled interaction | File reading/display updating has completed in a responsive browser; no latency guarantee is implied. | R; R3/R4 |

## EventStorming constructs

All eight note categories below derive from N/J and are relevant to R1/R2.

| Term | Meaning |
| --- | --- |
| Domain event | Business-relevant fact expressed in past tense; not necessarily a software message or persisted event. |
| Command | Request to act; may fail. Distinct from a viewer UI command. |
| Actor | Person/role initiating a business command or decision; not automatically the viewer's reviewer. |
| Policy | Reaction linking an event and condition to a requested command; distinct from review-governance policy. |
| Read model / information | Decision information used by an actor/policy; not necessarily a database view. |
| External system | Dependency outside the modeled business boundary, not necessarily outside the viewer's browser. |
| Aggregate candidate | Hypothesized consistency boundary enforcing business invariants; not automatically a service. |
| Hot spot | Question, conflict, risk, or missing fact requiring investigation. |

**Business invariant** constrains valid business states/changes; a **policy**
initiates reactions; a **relationship condition** qualifies a connection. They
are not interchangeable. N; R1/R2.

## Evidence and review

| Term | Meaning and distinctions | Source; requirements |
| --- | --- | --- |
| Evidence status | Author's classification: observed, reported, inferred, proposed, or unknown. Not independently certified by the viewer. | J/R; R2 |
| Evidence / provenance | Supporting source information / origin and circumstances of a claim or decision. Missing information is unrecorded, not approved. | R/A; R2/R9/R11 |
| Source review status | Author-supplied `session.review` narrative. Separate from viewer-recorded approval; approval must not rewrite it or evidence statuses. | J/A; R2/R10 |
| Participant coverage | Perspectives actually represented and missing; not inferred consensus. | R; R2 |
| Reviewer / policy owner | Reviewer inspects and decides; policy owner defines approval meaning, withdrawal, and conflict rules. One person may fill both roles. KAOS AG2/AG3. | K; R9/R12 |

## Approval and handoff

| Term | Meaning and distinctions | Source; requirements |
| --- | --- | --- |
| Approval / approval record | Authoritative scoped sign-off / its separate recorded representation. Not verified identity, business truth, or consensus. KAOS OBJ4. | A; R9/R11 |
| Review scope / approval meaning | Which board content is covered / what accepting it signifies. Whole-board versus partial scope remains open. KAOS OBJ3. | A/K; R9/R10 |
| Snapshot binding | Association of a decision with complete reviewed board values; filters do not change it. Equivalence algorithm remains undecided. | A/K; R10 |
| Confirmation context | Snapshot, scope, meaning, and pending explicit action; cannot silently retarget after replacement. KAOS OBJ6. | K; R9/R10 |
| Declared attribution | Supplied reviewer identity/role; not authenticated. Authority derives from trusted process policy. | A; R9/R11 |
| Applicability / approval status | Whether a decision covers the current snapshot/scope / presentation of absent, approved, withdrawn, nonmatching/unverifiable, or conflicted records. Identity verification is not an applicability prerequisite. | A/K; R10/R11 |
| Withdrawal / replacement / conflict | Rescind a referenced decision / supersede through a new decision / incompatible claims lacking agreed resolution. Preserve history; detailed rules remain open. | A; R12 |
| Export artifact / retention | Serialized handoff values / keeping them available over time. Packaging and retention period remain open. KAOS OBJ5. | J/K; R5/R13 |
| Download request / successful saving | Request to browser / completed storage. The former does not establish the latter; unsaved local changes may be lost. | K; R8/R13 |
