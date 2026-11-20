# Proposition-level conflict review

## Basis and result

Reviewed on 2026-11-19 against HEAD
`1d416f5b9872c5367083e526d51de23a5443a3c3` and the task's selected design.
Existing working changes were task artifacts only. Used type indexes for discovery,
read the definitions below, and inspected incoming relationship-index rows.
Searched other active definitions for permission, approval, confirmation, preview,
and automatic-commit language. Search matches alone are not semantic review.

**Result:** no blocking conflict was found among the reviewed propositions. Record
one new protocol-boundary decision. Do not replace D14 or broaden D33. Preserve
existing definitions, revision markers, pins, and local product gates.

This reviews compatibility with the proposed task change. It is not a review of
all outgoing relationships, a pin reconciliation, or a conformance verdict.

## Dispositions

IDs below resolve through the current `systura/decisions/` type indexes.
Unless stated otherwise, the inspected definition has revision 1.

| Proposition | Judgment and required treatment |
|---|---|
| R5; R17; D9 | Compatible. State the new boundary independently in both representations. The standalone protocol must not rely on local CLI decisions or this task for missing rules. Keep rationale in the development model. No governing edit is needed. |
| R28 | Compatible. Single-developer use and no required accounts/roles do not prohibit local permission policies. The requirement does not itself select the proposed authorization boundary. Keep unchanged. |
| D33 | Related, not duplicate. It delegates concurrency mechanisms, not authorization or reviewer selection. Its Consequences explicitly retain D14 and D28 as tooling choices. Record the authorization choice separately; do not expand D33's established scope. |
| D14 | Compatible as a tooling choice. Its command-oriented chosen alternative, Python/Git/Unix consequences, and D33's explicit scope statement support this reading. Preserve preview-first commands, explicit apply, and no automatic staging/commit. Removing those clauses from D14 would materially change its choice and require replacement, not a wording edit. |
| D21 | Compatible on identity, materiality, replacement, retained history, and pending state. Policy separation changes none of these. Keep the definition unchanged in this review; see the status discrepancy below. |
| D22 | Compatible only while explicit local judgment, source-edit review, adverse/unresolved issues, and pending/durable distinctions remain. Reviewer selection can be local policy; number copying cannot become reconciliation. |
| D23 | Compatible. No approval schema or workflow is introduced. Required proposition fields and explicit materiality remain. No schema change is needed. |
| D24 | Compatible. Preserve authoritative pins, missing-pin semantics, and the prohibition on mechanical pin advancement. Freshness remains insufficient evidence of review. |
| D27; D28; R22; R23; R24@2 | Compatible as task-012 implementation obligations. They retain caller judgments, preview/apply, capture checks, guarded publication, and no staging/commit. R22/R23/R24 explicitly deny being new general protocol rules. Do not weaken these records. |
| D29 | Related, not duplicate. It separates implemented semantic review from mechanical freshness, not protocol authorization from adopting policy. Its external caller judgments and evidence limits remain. |
| R15 | Compatible within historical task-010 allocation. Its no-new-stage/commit criterion does not impose a universal protocol restriction. Preserve its old-interface scope and history. |
| CLI-R1; CLI-R4; CLI-R11; CLI-R16; CLI-D1 | Compatible local product requirements and mechanism. Explicit caller authorization, preview/apply, no implicit publication, and prototype safeguards remain. A broader protocol allowance does not grant this CLI a new capability. |
| VIEW-R7; VIEW-R8@3; VIEW-D2 | Compatible local viewer workflow. Preserve human affirmation, non-material classification, confirmation checks, and Git-tool publication. VIEW-R8 already rejects a second permission prompt. No deferred viewer write behavior becomes implemented through this task. |
| Q1; Q2 | Unchanged evaluation meanings. The new boundary may affect retrieval and maintenance effort; it does not establish improvement. No assessment or target is added. |

## D14 conflict resolution

The initial audit identified a possible conflict because D14 resides in the protocol
development model and requires preview/apply. Model membership alone does not make
its commands mandatory for every adopter. D33 already says: “D14 and task-owned D28
remain tooling choices; this decision does not retire them or erase their history.”

The new decision should preserve that scope explicitly. Leave D14's existing
unassessed dependency on retired D12 unresolved; this review neither redirects it
nor establishes its applicability to current revision tooling.

## Existing discrepancy

D21's status prose says the protocol specifies “serialized writes.” That conflicts
with D33's later concurrency boundary. D21–D24 also retain old implementation-status
claims. These are existing description issues, not grounds to remove semantic
safeguards or replace the proposed authorization decision.

If maintained status prose is corrected during task 021, classify the exact edit
and review outgoing relationships before publication. Do not silently change a
chosen alternative or claim this report completes that source-edit review.

## Recording recommendation and limits

Create a distinct decision about protocol authorization boundaries. State that
adopting policy selects editors/reviewers, confirmation steps, and staging/commit
permission, while explicit judgments and valid-result rules remain mandatory.
State that it grants no repository or agent permission. Preserve stricter CLI,
viewer, and workflow choices. No replacement of an inspected proposition is needed.

R17/R28 are candidate Addresses targets; D33 and D14 are useful Related to targets;
Q1/Q2 are candidate Affects targets. Select relationships during recording rather
than treating these suggestions as authored assertions or reconciled bases. Recheck
ID availability then; this review allocates no ID.

Incoming-link discovery identified consumers of D21–D24 and product choices. No
existing target revision changes are proposed, so this task creates no new mismatch
for those consumers. Existing stale or unassessed links remain unresolved. No
whole-model relationship review, runtime tests, structural validation, or quality
assessment was performed. Definitions, catalogs, and protocol files are unchanged.
