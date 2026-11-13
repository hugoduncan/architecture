# EventStorming viewer domain vocabulary

Terminology for read-only inspection, not the example business. S7 excludes
approval capabilities; source claims never become viewer endorsements.

## Sources and trace convention

- **N:** [EventStorming notation](../../skills/event-storming/method.md).
- **J:** [current JSON format](../../skills/event-storming/viewer/data-format.md).
- **R:** [requirements R1–R8](requirements.md).
- **K:** [historical KAOS objects/agents](requirements/kaos/domain-and-agents.md);
  identifiers are retained only as vocabulary cross-references, not obligations.

Tables trace definitions to sources and requirements, not verification evidence.
J describes the interchange contract; R includes the current S7 scope.

## Board and inspection

| Term | Meaning and distinctions | Source; requirements |
| --- | --- | --- |
| Board | EventStorming model organized for inspection: session context, notes, and explicit relationships. Not the business itself. | J; R1/R2 |
| Record / board record | A symbolic assertion or structured collection of assertions. “Board record” means the complete encoded board, not an individual note. | R/J; R1/R4 |
| Board snapshot | Complete board values at a particular review point, including custom fields; immutable during review. Filename is not identity. KAOS OBJ1. | J/R; R5 |
| Accepted board | Structurally valid board loaded by the viewer. Accepted does not mean approved or factually validated. | R; R4 |
| Note / occurrence | A typed board entry with a distinct occurrence ID. Occurrence identifies its representation in a scenario, not proof of an actual business event. | R/J; R1 |
| Note type / event type | Note type is a notation category such as command or event. Event type is a recurring business fact kind, potentially represented by several event occurrences. Custom `eventType` is uninterpreted in version 1. | N/J; R1 |
| Session context | Business question, modeling format, boundary/exclusions, current/proposed designation, participants, and review limits. Not browser-tab state. | J/R; R2 |
| Column / lane | Column: coarse earlier/later position. Lane: named flow or perspective. Neither establishes cause or service boundaries. | J; R1 |
| Relationship / condition | Directed, labeled connection between occurrences; optional condition qualifies it. `precedes` expresses order, not causation. | N/J; R1 |
| Inspection view | Presentation of a snapshot with selection, filters, zoom, and details; changes presentation, not assertions. KAOS OBJ2. | R; R3 |
| Matching population | Notes satisfying search/type filters. Not an approval scope. | R/J; R3 |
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
| Evidence / provenance | Supporting source information / origin and circumstances of a claim or decision. Missing information is unrecorded, not approved. | R; R2 |
| Source review status | Author-supplied `session.review` narrative, displayed as source text. The viewer cannot change it or endorse it. | J/R; R2 |
| Participant coverage | Perspectives actually represented and missing; not inferred consensus. | R; R2 |
| Reader / reviewer | Person inspecting board assertions and their evidence. No viewer approver or approval-policy role exists. | R; R1–R3 |

## Read-only handoff

| Term | Meaning and distinctions | Source; requirements |
| --- | --- | --- |
| Read-only | Board/source metadata cannot change; navigation changes presentation only. No approval records or authority are created. | S7; R3 |
| Export artifact | Complete serialized board values, including unknown fields, independent of filters; not a review package. | J/R; R5 |
| Download request / successful saving | Request to browser / completed storage. The former does not establish the latter. | R; R5/R8 |
| Ephemeral view | Tab-local selection, filters, zoom, and navigation history; discarded on reload/closure. | R; R8 |
