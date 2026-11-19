# Skill update review — 2026-11-13

## Scope and completion target

The user asked to apply the recommended skill improvements. This change updates
instructions and their Systura representation; it does not change KAOS semantics,
implement a runtime controller, or claim improved assistant performance.

Intended use: review and use the revised skill instructions. Required evidence:
reachable workflow guidance, clear attribution, consistent proposition changes,
valid links and relationships, and documents below 1,000 words. The requester
owns acceptance. Critical errors include attributing local policy to KAOS, claiming
proof from scenarios, and blocking useful drafts for irrelevant missing decisions.

## Changes and trace

| Changed obligation | Instruction or artifact | Required behavior |
|---|---|---|
| KAOS-R2 / OP1 | Completion policy; review-record target | State intended use, scope, critical concerns, evidence needs, and decision owner; propose missing values explicitly |
| KAOS-R8 / OP7 | Reasoning checks; method link; workflow review step | Challenge refinement, causal contribution, and environmental dependence; retain concrete evidence and deferred obligations |
| KAOS-R9 / OP8 | Completion policy; review-record statuses and gaps | Separate delivery, verification, intent validation, and agreement; state blocked conclusions and resolution paths |
| KAOS-R10 / OP8 | Completion policy stopping rule | Stop at bounded useful analysis; distinguish partial work and avoid irrelevant approval gates |

The original source snapshot remains unchanged as historical evidence. Existing
KAOS-D1–D3 choices are retained: explicit groups, honest drafts, and separate KAOS
supporting tables. No decision choice or quality assessment meaning is replaced.
R2/R8/R9/R10 retain identity as continuing requirements; their new versions derive
from the authorized commit recording this change.

## Reasoning inspection

The author inspected the instruction paths, not separate assistant executions.

- **AND/OR:** the refinement challenge tests each alternative group separately.
  A representation choice is not an OR refinement without its own sufficiency
  argument. Cross-cutting constraints need not be forced into a child group.
- **Minimality:** a parent-failure witness after removing one child supports that
  child's necessity. The instructions explicitly distinguish this witness from a
  counterexample against the full group. Failed search is not proof.
- **Operation contribution:** OP7 can enumerate all trace links while a linked
  operation only acknowledges a request that needs durable storage. This witnesses
  why link coverage alone is insufficient. The revised OP7 requires a causal trace
  and reports unresolved arguments; that still does not guarantee correct review.
- **Missing cooperation:** absent domain review blocks confirmed validation, not
  delivery of a qualified draft. R11/R12 remain unagreed expectations, and RF1
  minimality remains unchecked. No stronger self-model maturity is claimed.
- **Attribution:** the method links practical reasoning procedures; sources and
  completion guidance label local execution/reporting policy explicitly. No new
  full-text paper verification was performed.

## Delivery and maturity

| Dimension | Current status and limit |
|---|---|
| Delivery | Revised instructions, supporting guides, evaluation cases, and model changes are present; versions derive from the commit recording this change |
| Requirements verification | Author inspection above; mechanical results below. No formal proof or independent review |
| Intent validation | User authorized the recommended changes; acceptance of the resulting text and original model boundary remains open |
| External agreement | No new owner agreements; environmental expectations remain unconfirmed |

## Material gaps and permitted use

- **Comparative effectiveness unmeasured:** these instructions can be reviewed and
  tried, but improved defect detection or lower effort cannot be claimed. Execute
  the fixed cases in `skills/kaos/evaluation.md` against both revisions under equal
  conditions; retain outputs and scores. The requester should agree the run budget.
- **Self-model boundary and refinement minimality unresolved:** exploratory use is
  permitted; accepted allocation and established refinement are not claimed. The
  requester must confirm the boundary; a reviewer must challenge RF1 independently.
- **Systura relationship review absent:** incoming Addresses links are D2→R8,
  D2→R9, D3→R9, and D3→R10; no incoming Depends on edges target the changed records.
  Their appropriateness needs explicit review after commit. No pending endpoint
  was assessed, and structural success does not establish appropriate support.

## Mechanical results

- All 35 Markdown files across the skill and self-model are below 1,000 words;
  all 103 relative Markdown links resolve. All 18 proposition field sets are present.
- Systura relationship build and check passed: 148 repository-wide relationships.
  Reindex preview reported no changes; no metadata or edge edits were needed.
- Pre-commit current-version queries for R2/R8/R9/R10 reported pending edits against their
  committed `@1e577a1` versions. No review event was authored.
- `git diff --check` passed. No runtime code or dependencies changed.

The case set contains five fixed scenarios and a scoring procedure; it has not
been executed as a controlled old/new skill comparison. Mechanical checks are not
behavioral evaluation or stakeholder approval.

**Next decision:** accept the revised instructions for use, or specify adjustments.
Acceptance would not establish effectiveness; a comparative evaluation is separate.
