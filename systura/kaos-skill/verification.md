# Historical verification of the coupled model

This record describes the earlier coupled representation. It is not validation
of the independent KAOS view or evidence that its findings were adopted. See
[reconciliation status](reconciliation-status.md) for the current boundary.

## Evidence scope

This is a document-model review on 2026-11-13. The reference is the inspected
KAOS skill and the local Systura protocol. It is not a runtime implementation
test, independent requirements validation, paper-conformance assessment, or proof.
The author also performed the checks; no independent reviewer is implied.

The inspection and mechanical results below describe the initial self-model, before
the skill changes. For the current change review, see
[skill update review](attachments/skill-update-review.md). The original source
digests are historical evidence, not assertions about the revised skill.

## Semantic inspection performed

| Object / reference | Method and actual result | Limit |
|---|---|---|
| Scope / skill Inputs and scope | Inspected the boundary, stakeholders, sources, life cycle, and assumptions. A1 is active software; the skill is passive input. | Boundary U3 remains unconfirmed. |
| Definitions / Systura required fields | Checked 12 requirements, 3 decisions, and 3 qualities for their required fields and explicit status. | Field presence does not establish good requirements or appropriate choices. |
| Goal graph / KAOS method | RF1 is one AND group. R10 is a cross-cutting constraint; R11/R12 are conditional environmental dependencies. No goal-level OR selection is invented. | Sufficiency and consistency are argued; minimality remains unchecked. |
| Allocation / capability rule | R2–R10 map to A1; R11 to A2; R12 to A3. R1 is composite. | A2/A3 agreement and application-specific A3 identity remain unresolved. |
| Trace coverage / reporting rule | R2→OP1; R3→OP2; R4→OP3; R5→OP4; R6→OP5; R7→OP6; R8→OP7; R9→OP8; R10→OP1/OP8. Every OP has a goal. R11/R12 use EH1/EH2. | This is link coverage, not evidence that operations always satisfy goals. |
| Failure analysis / obstacle rule | O1–O8 include witnesses, responses, and residual exposure. CF1/CF2 identify conditional incompatibilities and unaccepted candidate goals. | Feasibility and obstruction are prose arguments, not formal checks. |
| Reporting / completion rule | Draft status, source limitations, proposed checks, and remaining decisions are explicit. | No human intent validation or approval is recorded. |

## Mechanical checks

Performed after creating the model:

- `python3 scripts/systura_maintain.py reindex`: inspected the preview; only the
  four shared indexes changed. Applied the generated update. A second preview
  reported no changes.
- `python3 scripts/systura_relationships.py check`: passed; 148 relationships
  validated repository-wide, including 17 new KAOS relationships.
- Local Markdown check: all 25 model files are below 1,000 words; all 66 local
  links resolve. All 18 definitions contain their required type-specific fields.
- `python3 scripts/systura_review.py current KAOS-R1` and `current KAOS-D1`:
  both report `pending: true`, with null commit and reference.
- Source snapshot check: all six recorded SHA-256 values still match the inspected
  source files. The skill source was not modified by this work.
- `git diff --check`: passed.

These checks concern files and metadata, not stakeholder intent or model truth.
No runtime test suite was run; no runtime code was changed.

## Proposed behavioral checks

Use the normal, boundary, failure, and change scenarios in
[operations](operations.md). Apply each requirement's own satisfaction criterion.
Run them on separate skill invocations with recorded inputs, outputs, assistant
configuration, and reviewers. Include unavailable sources, missing capability,
AND/OR confusion, unconfirmed expectations, and accepted goal changes.
These scenario executions have **not** been performed as an evaluation suite.

For Q1–Q3, agree a representative case set and any required targets first. No
quality score, deadline, context-token reduction, or comparative improvement is
claimed from this single self-application.

## Version and relationship review status

At the pre-commit check above, all new propositions were pending and had no
committed version reference. Versions derive from their introducing commit.
Addresses links express intended contribution only. No dependency-validity or
requirement-appropriateness event was authored. After commit, inspect current
endpoints and explicitly assess decision appropriateness.
Supporting KAOS tables need separate semantic review when they change.

**Next decision:** confirm the assistant-mediated process boundary. Without that
confirmation, the allocation and intended-use validation remain draft; choosing a
document-only subject would require a different operational model.
