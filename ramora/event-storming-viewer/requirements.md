# EventStorming viewer requirements

**Draft details; scope confirmed by the user: inspection plus approval, no board editing.** This applies the
[Problem Frames skill](../../skills/problem-frames/SKILL.md) to desired viewer
behavior, informed but not prescribed by the current implementation. It does
not specify the order/payment business in the bundled example.

## Scope and sources

The system-of-interest is local inspection, approval, and handoff of EventStorming records,
including reviewers, files, and their browser. Machine M1 is the viewer software;
the browser, filesystem, people, and represented business remain outside M1.
This is requirements analysis for an existing prototype, not an approved baseline.
Board editing, collaboration, business-process execution, and authoritative domain
validation are excluded. Approval records may be created without modifying board
assertions. Approval is requested capability, not implemented behavior.

Sources:

- **S1:** user requests for a browser viewer and this requirements analysis.
- **S5:** user scope decision: “inspection only, with additional approval capability.”
- **S6:** user decision: approval is authoritative; authentication and identity
  verification are not required. Granularity, withdrawal, and retention remain proposals.
- **S2:** [EventStorming guidance](../../skills/event-storming/SKILL.md) and
  [notation](../../skills/event-storming/method.md): semantic distinctions,
  alternative stories, missing voices, evidence, and review limits.
- **S3:** [viewer acceptance proposal](../../munera/open/001-event-storming-viewer/design.md):
  local operation, inspection, import/export, failure handling, keyboard use.
  This is an AI-authored design source, not evidence of stakeholder approval.
- **S4:** [implemented design](../event-storming-viewer.md) and
  [JSON contract](../../skills/event-storming/viewer/data-format.md): feasibility
  and current behavior evidence, not independent sources of user need.

## Analysis records

- [Domain vocabulary](domain-vocabulary.md) — consolidated concepts, distinctions,
  sources, and requirement traces; unresolved policies remain explicit.

- [Context, phenomena, and assumptions](requirements/context.md) — authoritative
  M1, D1–D6, P1–P8, and A1–A5 definitions.
- [Frames, specifications, and concerns](requirements/frames-and-concerns.md) —
  SP1–SP4, candidate interface obligations, counterexamples, and composition.
- [Approval requirements](requirements/approval.md) — R9–R13 and SP5 extend the
  model with D7, P9–P11, and A6; detailed semantics remain proposed.
- [KAOS analysis](requirements/kaos.md) — traced goal refinements, agent
  responsibilities, operations, obstacles, and verification obligations for R1–R13.

A **record** is an authored symbolic assertion, not the business fact it reports.
An **occurrence** is a distinct note identity; repeated business-event types can
have multiple occurrences. **Accepted board** means a structurally valid loaded
record, not a reviewed or approved model. A **settled interaction** has completed
file reading and display updating in a responsive browser; no latency threshold
has been agreed.

## Proposed world requirements

All R1–R8 are proposed. PF references name domains/phenomena supplying meaning;
PF constrains names the world properties restricted by the requirement. A
constrained domain is also referenced. These links are not message flows.
Applicability assumes A1–A5 unless a failure case below explicitly overrides one.

| ID | Desired world condition | PF references | PF constrains | Source |
| --- | --- | --- | --- | --- |
| R1 | After acceptance, the review presentation preserves the board's occurrence identities, full labels, note types, lane/column ordering, and explicit relationship direction, label, and condition. It introduces no causal or service-boundary claim from placement alone. | D2/P2, D4/P5 | D4/P5 | S2 |
| R2 | During inspection, scope, format, current/proposed designation, participant coverage, and review limits remain available. Each occurrence's recorded status, evidence, and ownership remain inspectable; missing evidence/ownership is identified as unrecorded rather than approved. | D2/P2, D4/P5, D6/P8 | D4/P5 | S2 |
| R3 | After reviewer navigation/filtering, the presentation identifies the selected occurrence and matching population without deleting or changing board assertions. Nonmatching context remains distinguishable, and complete details remain reachable without relying on color or a pointer alone. | D1/P1, D2/P2, D4/P5 | D4/P5 | S2, S3; context retention from S4 is a proposed choice |
| R4 | A rejected unreadable, oversized, malformed, unsupported, or structurally invalid import leaves the previously accepted presentation available with a diagnostic. When requests overlap, no older completed read replaces the result of the latest selection, including selection of the example. | D1/P1, D2/P2, D3/P3, D4/P5 | D4/P5 | S3; ordering derived from S4 |
| R5 | After a user-requested export completes successfully, the saved artifact contains the complete accepted board, including nonmatching notes and uninterpreted fields, preserving parsed JSON values rather than byte formatting. | D1/P1, D2/P2, D5/P7 | D5/P7 | S3, S4 |
| R6 | During viewer-mediated inspection, imported content remains data, never instructions executed or remote resources requested because of that content; board contents are not transmitted by the viewer to a network recipient. | D2/P2, D3/P3, D4/P5 | D3/P3, D4/P5 | S3; privacy extension proposed from S4 |
| R7 | With assets available and a compatible browser, the local review workflow remains usable without network connectivity, an account, server setup, or a build step. | D1/P1, D3/P3, D4/P5 | D4/P5 | S3 |
| R8 | On initial opening, the example is visibly hypothetical and unvalidated. The presentation states that reload/closure does not preserve a loaded view and that export is an explicit handoff, not automatic saving. | D2/P2, D3/P3, D4/P5 | D4/P5 | S2, S3, S4 |

R1/R2 require access to full information, not simultaneous display of every field.
R2 does not certify D6/P8. R5 excludes a cancelled or blocked download; a download
request is not evidence that saving completed. R6 covers behavior caused by M1,
not a compromised browser, extension, or operating system.

## Review and decision

AI-only analysis checked requirement/source links, domain references, and
world-versus-interface separation. No domain expert reviewed these requirements;
no new implementation or usability tests were run. Existing test results and
remaining scenario checks are scoped in the linked frame analysis.

**Confirmed scope:** inspection plus approval; board editing is excluded (S5).
This does not approve the detailed requirements or any board.

**Confirmed authority policy:** approval is authoritative within its stated scope
without authentication or identity verification (S6). Declared attribution is not
verified identity. This is compatible with local, account-free operation.

**Priority decision:** define approval scope/meaning and withdrawal/conflict rules.
Product owner and facilitator are proposed decision owners; authority does not
imply consensus, business truth, or authorization outside the stated scope.
