# Complete the read-only EventStorming viewer redesign

## Intent and context

Make the local viewer easier to navigate and understand while keeping it completely
read-only, with no approval capabilities. The user's scope decision S7 supersedes
the earlier approval proposal. Follow the
[read-only design](../../../ramora/event-storming-viewer/design.md),
[R1–R8](../../../ramora/event-storming-viewer/requirements.md),
[inspection flows](../../../ramora/event-storming-viewer/design/inspection.md), and
[state boundaries](../../../ramora/event-storming-viewer/design/state-boundaries.md).

The user reported inadequate usability; detailed failed tasks and representative-user
outcomes remain uncollected. Much inspection engineering already exists; assess
it against this design rather than rebuilding it. The closed
[task 004 implementation record](../../closed/004-event-storming-viewer-redesign/implementation.md)
is historical evidence, not a completed acceptance claim or a source of approval
requirements. Task 004 was superseded, not completed.

Use the system-design relationship purpose/context → decisions → responsibilities
→ evidence. Readers, facilitators, and accessibility participants inform usability;
the browser mediates rendering, file reads, and downloads. Imported data is untrusted.

## Scope and boundaries

Provide synchronized board/list/inspector views, search and type/evidence filters,
orientation, full text and relationship navigation, keyboard/narrow-screen access,
and safe recovery. Changes to selection, filters, zoom, and navigation history
change presentation only. Accepted board values and source metadata are immutable.

Import local version-1 boards and export complete unchanged parsed values, including
custom fields and filtered-out notes. Exporting a copy is permitted read-only
handoff, not editing. Preserve direct `file://` startup, offline use, data-only
rendering, explicit note types, and ordering-versus-causation distinctions. No
mandatory account, server, build, or new runtime dependency.

Exclude all approval capabilities: actions, confirmation, records, status computation,
withdrawal/replacement, conflict policy, snapshot-binding contracts, review packages,
and unsaved-review guards. Approval-like custom fields remain uninterpreted source
data, never authoritative status. Source `session.review` remains inspectable and
qualified as author text. No board editing, collaboration, authentication, automatic
business-truth validation, or inferred architecture boundaries.

Retain structural/schema and explicit-reference admission checks, including types,
enumerations, limits, collection-local unique IDs, references, and self-link rejection.
Structurally accepted is not factually validated. Board and view state remain
tab-local with no persistence across reloads; persistence enhancements are outside
this task. Do not promise browser download completion or crash recovery.

## Renderer-failure outcome (AC1/AC5)

Structural admission alone does not make a replacement candidate the accepted
board. For file and example replacement, a renderer failure reports unsuccessful
loading and attempts to restore the previous accepted board:

| Settled recovery outcome | Accepted board and observable presentation | Export |
| --- | --- | --- |
| Previous board restored | The previous board remains accepted; board/list/inspector/counts refer to it. Report the failed replacement; navigation state may reset. | Available; exports the complete unchanged previous board, including custom fields and filtered-out notes. |
| Restoration fails or no previous board exists | No board remains accepted, including the failed candidate. Show an unavailable/start state, no active board details or counts, and Open board/Explore example retry paths. | Disabled; no board is exported until a subsequent load succeeds. |

A failed replacement candidate is never the export source. Export uses the accepted
board at command handling, including while a file read is pending. Read/admission
rejection and stale reads still leave the previous accepted board intact; they are
not renderer-failure fallback. These outcomes specify best-effort recovery in a
responsive browser, not crash recovery or guarantees against arbitrary browser
failures.

## Decisions and acceptance gate

S7 removes former approval gates G1–G4 and approval-specific user studies. No
approval policy or technical review contract is required to proceed.

**G5 resolved by user acceptance (2026-11-12):** the user confirmed the
implementation is “good enough for me.” Acceptance is scoped to the user's current
use and the recorded engineering evidence. Representative-user/accessibility trials,
a broader support matrix, and quantitative usability/performance targets are no
longer prerequisites for closing this task. They were not performed or established.
[U1–U6](../../../ramora/event-storming-viewer/design/validation.md) remain candidate
validation scenarios, not achieved results. Automated checks do not establish
measured usability improvement or accessibility conformance. AC7 requires an honest
record of this scoped acceptance, actual checks, and remaining evidence limits.

## Acceptance criteria

| ID | Observable completion condition | Trace / evidence |
| --- | --- | --- |
| AC1 | Distinct start/example/loading/empty/error states; rejected or stale imports do not replace accepted content; renderer failures follow the accepted-board and export outcomes above. | R4/R8; U5; race/recovery checks |
| AC2 | Board/list/inspector/counts agree; full text, conditions, alternatives, evidence, and hidden endpoints remain reachable without content mutation or causal inference. | R1–R3; U1/U2; fixtures and walkthrough |
| AC3 | Orientation, history, fit/zoom/reveal, and independent resets preserve unrelated context; keyboard/narrow-screen paths reach equivalent detail. | R3; U2/U3; focus/reflow/history checks |
| AC4 | No approval actions, records, computed status, or review-package path; source review/evidence stays qualified and unchanged, including approval-like custom fields. | S7; U4; boundary and immutability checks |
| AC5 | Complete version-1 board/custom-field round trips are independent of filters; export does not imply verified saving; reload nonpersistence is explicit; recovery export availability and identity follow the outcomes above. | R5/R8; U5; readback/lifecycle checks |
| AC6 | Local/offline/data-only behavior and existing format admission remain intact. | R4/R6/R7; network, injection, compatibility checks |
| AC7 | Evidence records environments, agreed targets, actual outcomes and gaps; documentation distinguishes intended from verified behavior. | U1–U6; intended-use review and scoped regression evidence |

Close only when these obligations are met or explicitly renegotiated. Removing
approval does not by itself establish usability acceptance or complete this task.
