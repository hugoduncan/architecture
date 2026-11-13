# KAOS domain, agents, and allocations

> **Superseded historical model.** [S7](../../requirements.md) excludes approval; below is not an active contract.

Part of the [KAOS model](../kaos.md). Definitions refine PF D1–D7 and P1–P11;
requirements are desired behavior, not disguised domain facts.

## Domain properties, constraints, and unknowns

| ID | Statement | Basis / limits |
| --- | --- | --- |
| DP1 | Board values encode authored assertions; structural validity does not entail truth, consensus, or review. | PF A2/A3; EventStorming guidance |
| DP2 | Presentation instructions, browser-visible results, and user understanding are distinct phenomena. | PF P4/P5; the software cannot observe comprehension |
| DP3 | A download request and successful storage are distinct events; the current browser interface does not reliably report completed storage to the viewer. | PF P6/P7; current export code |
| DP4 | Current software holds loaded/view state in one tab and has no approval or automatic persistence implementation. | Current design/code; descriptive, not a prohibition on approval storage design |
| DP5 | A declared name and local timestamp do not authenticate a person or establish trusted ordering between independently produced files. | PF P11/A6; no verification service in boundary |
| KA1 | A supported browser eventually delivers input/read outcomes and renders supported controls while responsive. | Unverified across browsers; PF A1. Browser stall/crash excluded from progress argument, not hidden as success. |
| KA2 | Snapshot equivalence preserves all parsed board values, including custom fields; chosen representation can distinguish relevant changes. | Proposed semantics; algorithm, numeric limits, and representation still require design and verification |

S5/S6 are **accepted scope/policy constraints**, not natural laws: inspect without
board editing; confer authoritative approval without identity checks. PF A6
expresses that trust policy. The desired behavior of review participants becomes
KE2/KE4 below, not a factual assertion that people always comply.

## Objects and lifecycle vocabulary

| ID | Object | Identity, relations, states, and constraints |
| --- | --- | --- |
| OBJ1 | Board snapshot | Complete parsed record with note/link occurrence IDs; immutable within review. A filename is not identity. Source `session.review` remains source text. |
| OBJ2 | Inspection view | References OBJ1; selection, filters, zoom, and derived links may change. Never changes OBJ1 or automatically chooses review scope. |
| OBJ3 | Review scope | Whole board or explicit referenced records plus review meaning; granularity unresolved. A partial scope still binds to the complete OBJ1 snapshot. |
| OBJ4 | Approval decision/history | Stable decision ID, OBJ1 binding, OBJ3, declared attribution, meaning, time/provenance; later withdrawal/replacement references earlier decisions. New format is proposed. |
| OBJ5 | Export artifact | Serialized board/review values and history; requested, save-outcome-unknown, or saved as observed externally. Packaging remains open. |
| OBJ6 | Confirmation context | Snapshot binding, scope, meaning, and pending command; invalidated by relevant replacement/change, not silently retargeted. |

Approval record history and applicability are separate axes. A recorded decision
can remain in history while mismatching the current snapshot. Proposed visible
states: absent, applicable-approved, withdrawn, nonmatching/unverifiable, and
conflicted. No automatic precedence between conflicting records is assumed.
An imported valid record records an earlier declaration; import itself is not a
new confirmation. Record validation cannot prove that declaration really occurred.

Time metadata should identify its source and use an unambiguous format; a proposed
UTC instant is not trusted time or a conflict-resolution rule. Input limits in
version 1 are implementation facts, not agreed performance targets.

## Agents and capabilities

| ID | Agent | Boundary | Observes | Controls |
| --- | --- | --- | --- | --- |
| AG1 | Viewer | Inside software | Delivered commands, loaded values, read outcomes, declared metadata, DOM state | Validation/admission, presentation instructions, local review records, download payloads |
| AG2 | Reviewer | Environment; PF D1 | Presentation, own review intent, file/save prompts | Confirmation, supplied attribution, acceptance of handoff, chosen local files |
| AG3 | Review-policy owner | Environment; organizational role of PF D1 | Intended use, review policy, reported disputes | Scope/meaning, withdrawal/conflict rules, authoritative use of review decisions |
| AG4 | Browser/filesystem | Environment; PF D3 | File/UI requests, storage availability | Delivery, rendering/accessibility exposure, permitted saving and readback |

One person may occupy AG2 and AG3; roles remain separate. AG1 cannot know actual
identity, business truth, human comprehension, or completed saving without supplied
evidence. AG4 cannot guarantee storage if the user cancels or the environment fails.

## Single-agent leaf allocation

| Leaf | Classification / owner | Obligation / feasibility / agreement | Check |
| --- | --- | --- | --- |
| KG4–KG12 (each) | KAOS requirement / AG1 | Interfaces support candidate controls; approval is unimplemented. KG8–KG10 depend on policy and snapshot rules. | V1–V8 mapping in operations document |
| KE1 | KAOS expectation / AG4 | Within the agreed supported environment, faithfully deliver read/input outcomes, render accessible outputs, and preserve supplied bytes on successful saving. Capability partially evidenced in Chrome; support/failure scope unagreed. | V9 |
| KE2 | KAOS expectation / AG2 | Before confirming, review the declared snapshot/scope and intend the stated decision; supply honest attribution and handle records through the trusted process. Human discretion cannot be software-enforced; not agreed with reviewers. | V10 |
| KE3 | KAOS expectation / AG2 | For a handoff declared completed, permit saving, check the intended artifact is available, and retain/deliver it according to policy. No retention duration agreed. | V11 |
| KE4 | KAOS expectation / AG3 | Define unambiguous approval, withdrawal, and conflict rules; treat applicable decisions as authoritative within scope without identity checks. S6 confirms authority, not every policy detail. | V12 |

Failed expectations remain visible dependencies: report unknown saving rather than
success, ambiguous decisions rather than approval, and browser/accessibility gaps
rather than universal support. Assignment is not owner acceptance.
