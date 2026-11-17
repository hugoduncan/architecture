# KAOS operations and evidence

> **Superseded historical model.** [S7](../../requirements.md) excludes approval; below is not an active contract.

Part of the [KAOS model](../kaos.md); [objects and agents](domain-and-agents.md)
define the vocabulary. Every operation below is assigned to AG1 and is proposed
interface behavior, not a prescribed component structure. Required triggers imply
progress only under KA1; no numerical response-time guarantee is invented.

## Operationalization

Domain pre/post describes possible execution and effects. Required pre/post/trigger
adds restrictions necessary for the goal. Rejected commands produce diagnostics,
not fabricated approval or save success.

| ID / goals | Operation, inputs → outputs | Domain pre → post | Required pre / post / trigger |
| --- | --- | --- | --- |
| OP1 / KG6 | Admit selected board: file/read result → accepted snapshot or diagnostic | Selection exists; read may succeed/fail → candidate state or error | Trigger on delivered result. Before replacement require supported structure, latest request, and validated references. On failure preserve accepted state. On success reset stale view/confirmation context; never retarget existing decisions. |
| OP2 / KG4, KG5 | Inspect: snapshot and navigation command → view/details | Accepted OBJ1 exists → OBJ2 changes | Trigger on acceptance/navigation/reset. Preserve full semantic values and source qualifications; provide textual types and keyboard-reachable detail. Never mutate OBJ1 or infer links, approval, or review scope from placement/filtering. |
| OP3 / KG7 | Contain input and operate locally: startup/imported values → data-only local presentation | Local assets and candidate values exist → browser instructions | Trigger for every generated output. Require text-only treatment of imported strings, no input-caused executable markup/resource requests, no board transmission, and no identity checks. Apply to approval metadata too. |
| OP4 / KG8 | Confirm: OBJ6 plus explicit approval command → new OBJ4 | Accepted snapshot and declared decision exist → record appended | Trigger only on explicit confirmation. Require supported unambiguous scope/meaning and unchanged snapshot binding. Record attribution/time provenance; leave board unchanged. Duplicate delivery of the same confirmation must not silently create competing decisions; command identity design is open. |
| OP5 / KG9 | Assess/display review: snapshot plus records → applicability/status | Records available → derived review presentation | Trigger on board/record change. Check structure, scope references, binding, and withdrawal/conflict relations. Show applicable approvals as authoritative without authentication; distinguish source review prose from decisions, and undecidable/conflicting states from approval. |
| OP6 / KG10 | Withdraw/replace: target decision and explicit command → linked history entry | Prior decision exists → history changes | Trigger on policy-permitted command. Require target existence and declared reason/attribution. Preserve prior record; do not invent time-based precedence or authenticated permission. Policy remains unresolved. |
| OP7 / KG11 | Export/reload: accepted board/review values or imported artifact → payload/restored values | Snapshot/history available → download requested; supported file supplied → values read | Trigger on explicit export/reload. Preserve complete values, custom fields, binding, and history independent of filters. Reject ambiguous/dangling records. Board admission uses OP1; review applicability uses OP5. |
| OP8 / KG12 | Report lifecycle/save state: startup, record change, replacement/export event → notices | Local changes or lifecycle event exists → status changes | Trigger on each event. Distinguish local changes, export requested, and save evidence. Never clear an unsaved indication merely because a download was requested. Before in-app replacement expose unsaved review risk; abrupt closure cannot guarantee a prompt. |

OP4/OP6 change review records only. OP5 must keep incompatible imported decisions
visible rather than selecting a winner implicitly. Complete transaction/error
semantics for renderer failure remain a design obligation, not an observed feature.

## Traceability and proposed checks

All V checks below are **not executed as acceptance tests for this model**.
Existing evidence is narrower, described afterward.

| Check | Leaves / operations | PF requirements | Acceptance scenario or evidence obligation |
| --- | --- | --- | --- |
| V1 | KG4/KG5; OP2 | R1/R2/R3/R8/R10 | Compare every displayed/detail value with a fixture containing branches, repeated occurrences, missing evidence, long labels, and an empty board. Exercise keyboard-only navigation and filtering; ensure no scope/board mutation. |
| V2 | KG6; OP1 | R4/R10 | Valid→invalid import; read denial; overlapping reads/example selection; replacement while confirming. Prior state survives rejection; a stale confirmation cannot approve new content. Inject renderer failure to define recovery gap. |
| V3 | KG7; OP3 | R6/R7/R9 | Run offline; monitor network; inject markup into every board/approval text field. Confirm no authentication dependency or identity-verification operation. |
| V4 | KG8; OP4 | R9/R10 | Confirm named scope then change content/custom fields; stale confirmation fails. Cancel dialog, repeat delivery, filter-only change, and empty-scope cases create no accidental approval. |
| V5 | KG9; OP5 | R10/R11 | Import matching, mismatched, withdrawn, structurally invalid, and conflicting records. Only applicable unconflicted decisions display approval; missing authentication never downgrades authority. |
| V6 | KG10; OP6 | R12 | Withdraw/replace a specific record; preserve attribution/history; test unknown targets, repeated commands, and policy conflicts. |
| V7 | KG11; OP7 | R5/R13 | Export with filters and pending import; reload and compare complete values/bindings/history. Cover unsupported formats and missing companion records. |
| V8 | KG12; OP8 | R8/R13 | Cancel/block saving; replace with unsaved review changes; reload/close. No unobserved durable-save claim. |
| V9–V12 | KE1–KE4 respectively | Cross-cutting | Browser/accessibility trials; reviewer comprehension walkthrough; saved-artifact recovery/retention exercise; policy-owner review of decisive and conflicting cases. |

## Actual evidence and limits

Source inspection found validation-before-replacement, import-generation checks,
text rendering, and complete-board export. The [existing test record](../../../../munera/closed/001-event-storming-viewer/implementation.md)
reports seven passing model tests and Chrome smoke checks. These support portions
of V1/V2/V3/V7/V8 for the inspection prototype, not approval behavior or entire
requirements. No new runtime tests ran during this analysis. Approval operations,
identity-free authority presentation, persistence policy, and V4–V6 remain
unimplemented/unverified. Accessibility breadth and workload targets remain open.
