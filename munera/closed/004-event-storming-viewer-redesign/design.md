# Implement EventStorming inspection and approval redesign

**Closed as superseded, 2026-11-12.** The user removed all approval capabilities.
This original scope is no longer executable; see
[task 005](../../open/005-read-only-event-storming-viewer/design.md) for the
read-only scope. Completion of this task is not claimed.

## Purpose and outcome

Implement the [usability redesign](../../../ramora/event-storming-viewer/design.md)
so reviewers can orient, find, understand, decide, and retain results without
managing the canvas. Address the user's reported usability deficiency, not merely
restyle existing controls. Deliver authoritative approval without authentication
or identity verification while keeping board assertions immutable.

Use [system design](../../../ramora/system-design/INDEX.md) to connect purpose and
context to decisions, implementation responsibilities, and evidenced qualities.
Task creation authorizes planning, not approval of every outstanding product policy.
Execution evidence is recorded in steps.md and implementation.md.

## Context and references

- [Current architecture](../../../ramora/event-storming-viewer.md) and
  [viewer](../../../skills/event-storming/viewer/README.md): local static browser
  application, existing version-1 format and tests; approval is absent.
- [Vocabulary](../../../ramora/event-storming-viewer/domain-vocabulary.md),
  [R1–R8](../../../ramora/event-storming-viewer/requirements.md), and
  [R9–R13](../../../ramora/event-storming-viewer/requirements/approval.md): semantic
  fidelity, explicit approval, preservation, and handoff obligations.
- [KAOS](../../../ramora/event-storming-viewer/requirements/kaos.md): KG4–KG12
  software responsibilities; KE1–KE4 environmental dependencies, not guarantees.
- [Inspection interactions](../../../ramora/event-storming-viewer/design/inspection.md),
  [approval/state](../../../ramora/event-storming-viewer/design/approval-and-state.md),
  and [U1–U6 validation](../../../ramora/event-storming-viewer/design/validation.md).

People: reviewers, facilitators, review-policy owner, and maintainers; accessibility
perspectives need participation. Browser/filesystem control rendering and completed
saving. Imported board/review content is untrusted data. Approval authority derives
from agreed review policy, not verified attribution or business truth.

## Scope and constraints

Implement synchronized board/list/inspector views, actionable search, evidence
filters, orientation, readable relationship navigation, keyboard/narrow-screen
flows, recoverable import, and separate authoritative review records with handoff.
Preserve direct `file://` startup, offline use, version-1 board compatibility,
complete custom-field export, explicit types, evidence distinctions, and ordering
versus causation. No mandatory server, account, build, or new runtime dependency.

Exclude board editing, collaboration, authentication, identity verification,
automatic semantic validation, and inferred architecture boundaries. Automatic
browser persistence is not selected. Do not promise non-repudiation, save completion
from request issuance, or crash recovery without an agreed mechanism/failure scope.

The board model retains structural/schema and explicit-reference validation under
R4 and the version-1 contract, including field types, enumerations, limits, unique
IDs within each collection, valid references, and rejection of self-links. These
admission checks remain in scope; excluded automatic semantic validation means
validation of business/domain assertions. An accepted board is structurally valid,
not approved or factually validated. Neither admission nor approval certifies
business truth, source accuracy, or workshop completeness.

## Decision gates

Inspection implementation can proceed independently. Before approval-specific
implementation, obtain and record decisions from the user/product owner on:

- **G1:** approval meaning and whole-board versus explicit partial scope.
  Whole-board-first is recommended, not selected.
- **G2:** withdrawal/replacement permissions in the trusted process and conflicting
  imported-history resolution; do not invent timestamp precedence.
- **G3:** retention expectations, save acknowledgment, and review packaging.
  A versioned envelope carrying board plus separate records is proposed.

Before approval implementation, the maintainer must specify and review **G4**:
snapshot equivalence/canonicalization, numeric handling, versioned schema, binding,
duplicate-command handling, and invalid-record behavior. No digest authenticates
an approver. Any user-visible semantic choice returns to G1–G3.

Before formal acceptance evaluation against AC7, agree and record **G5** with
product/accessibility stakeholders: supported environments, representative
workloads, usability study coverage, and acceptance targets. G5 does not block
inspection implementation, prototypes, baseline gathering, exploratory user studies,
or provisional regression/accessibility/performance checks. Approval implementation
still requires G1–G4. While G5 is pending, label results provisional and record
configurations, fixtures, methods, and limitations; they do not establish acceptance.
After agreement, assess prior results against the agreed criteria and coverage:
reuse only demonstrably applicable evidence, rerun affected checks, and collect
missing evidence before claiming acceptance. G5 agreement and the required evidence
remain prerequisites for task completion. U1–U6 timings/counts and 44px controls
remain proposals until agreed, not silently accepted targets.

## Acceptance and quality evidence

| ID | Observable completion condition | Trace / evidence |
| --- | --- | --- |
| AC1 | Start/open/example/empty/error states are distinct; failed or stale imports preserve accepted content and review work; replacement cannot retarget confirmation. | R4/R8/R10; KG6; U5; failure/race tests |
| AC2 | Search results, type/evidence filters, list, board, inspector, and counts agree; full text/conditions remain reachable; no board mutation or causal inference. | R1–R3/R10; KG4/KG5; U1/U2; fixture assertions and walkthrough |
| AC3 | Sticky orientation, fit/zoom/reveal, history, and separate reset actions preserve unrelated context; narrow screens and keyboard paths reach equivalent detail. | R3; U2/U3; focus, reflow, and history checks |
| AC4 | Confirmed approval matches explicit snapshot/scope/meaning, remains authoritative without identity checks, and is separate from source review/evidence. Cancellation and duplicate/stale commands create no accidental approval. | R9–R11; KG8/KG9; U4; policy-specific tests |
| AC5 | Agreed withdrawal/conflict policy preserves history; board/review round trips preserve bindings and values; export requests do not falsely clear unsaved-state warnings. | R5/R12/R13; KG10–KG12; U5; readback/failure tests |
| AC6 | Local/offline/data-only operation and existing format behavior remain intact. Import review metadata cannot execute code or become an implicit approval. | R6/R7; KG7; network, injection, compatibility tests |
| AC7 | U1–U6 evidence records configuration, actual results, accepted targets, and gaps; docs describe implemented behavior separately from proposals. | System-design quality model; regression results and intended-use review |

Inspection delivery alone does not complete this task. Unresolved gates or missing
user/accessibility evidence must remain visible; no claimed full usability success
from automated smoke tests. Close only after all acceptance obligations are met or
explicitly renegotiated with the user.
