# Approval-policy rule audit

## Scope and classification

Inspected the Decisions entry point, revision operations, versioning, local review,
maintenance, and repository-wide permission/gate references on 2026-11-19.
This is an implementation input, not a conformance verdict or completed model review.

| Current rule | Class | Treatment |
|---|---|---|
| `revision-tooling.md`: writes require explicit authorization; no automatic staging or commits | Authorization policy | Replace with a reference to one primary policy-boundary rule. Preserve the ban on invented judgments. |
| `revision-tooling.md`: mandatory preview and explicit apply | Confirmation policy | Remove as a protocol mandate. Keep complete proposed-catalog validation, unrelated-edit preservation, result inspection, and explicit failure reporting. |
| `navigation-maintenance.md`: default JSON preview, unified diffs, and explicit apply authorization | Confirmation policy and interface mechanism | Remove the mandatory gate. Keep structured results, explicit inputs, validation, and bounded transformation guarantees. CLI output and gates remain unchanged. |
| Versioning, revision operations, local review, and maintenance: commit only with authorization | Authorization policy | Refer to adopting policy. Preserve coherent commits, retained intermediate states, and pending-state rules. |
| Maintenance: do not stage unrelated working changes | Preservation constraint | Keep. Permission to automate publication does not permit including unrelated work. |
| Materiality and replacement classification | Semantic judgment | Keep explicit review. Neither byte comparisons nor successful validation supply the judgment. |
| Pin reconciliation and source-edit review | Semantic judgment | Keep affirmative, edge-scoped judgments and committed non-pending targets. Preserve provisional source-edit review until coherent commit. |
| Adverse or unresolved outcomes | Semantic judgment | Keep visible prose and the prohibition on advancing pins as if reconciled. Matching pins do not clear adverse issues. |
| Read operations and mechanical maintenance cannot invent judgments or advance pins | Semantic/mechanical boundary | Keep. This is not a permission gate. |
| Identity, allocation, lifecycle, catalog validation, retained history, and pending state | Mechanical validity | Keep unchanged. |
| Freshness is not approval, satisfaction, or completed review | Evidence limit | Keep. Add that commits record durable state, not correctness or approval. |

Paths in the table are under `systura-decisions-protocol/`.

## Primary rule location

Use the standalone entry point for the primary authorization boundary. Assign
editor/reviewer selection, confirmation steps, and permission to stage or commit to
adopting workflows or tools. State that the protocol grants no repository or agent
permissions. Reference this rule from operation documents rather than repeat a
permission procedure.

This is an editorial proposal within the selected task design; protocol edits have
not yet been made.

## Development-model review targets

- **R17 and R28:** check that the new boundary supports the mechanistic protocol and
  single-developer context without changing either requirement's meaning.
- **D21, D22, D23, and D24:** preserve materiality, replacement, review, fields, and
  pin semantics. Do not infer completed review from compatible wording.
- **D14:** its chosen alternative explicitly selects preview-first maintenance,
  explicit apply, and no automatic staging/commit. It also specifies concrete CLI
  behavior. Do not silently weaken this established choice. Determine whether the
  new decision can state the protocol/local-tool boundary without replacing D14;
  record the rationale and any remaining conflict before editing propositions.
- **D27 and R22/R23** in `task-012-material-revision-tooling`: retain their explicit
  authoring, preview/apply, and no-commit constraints as tooling scope, subject to
  confirmation from the full definitions.
- **CLI-R1, CLI-R4, CLI-R11, CLI-R16, and CLI-D1:** retain local authorization,
  preview/apply, and publication protections.
- **VIEW-D2 and VIEW-R8:** retain the selected viewer confirmation and no-commit
  behavior. Do not describe deferred writes as implemented.
- **Q1 and Q2:** describe expected context and maintenance effects only; no measured
  improvement is available.

No existing proposition has been edited, replaced, retired, or re-pinned. The new
project decision still needs duplicate/conflict review and an unused ID.

## Maintained guidance

Review these descriptions when implementing the boundary:

- `systura/decisions/systura-decisions-protocol/revision-tooling.md` and
  `navigation-maintenance.md`: identify preview/apply and no-commit behavior as CLI
  policy, not universal protocol requirements.
- `systure-README.md`: retain repository authorization in the working procedure,
  but distinguish it from protocol conformance. Read the README-writing skill
  before changing this file.
- CLI and viewer model entry points and viewer integration guidance: clarify local
  authority only where needed; do not change governing product choices.
- `.psi/workflows/extract-task-decisions.md`: its invocation authorizes pending
  model edits, not commits. That restriction remains workflow policy. Do not change
  its behavior or task-lifecycle behavior.

Historical task evidence and archived propositions remain unchanged. Entities has
independent preview/apply requirements; references to the Decisions pattern there
are not authority to change Entities in this task.

## Next verification

After the model and protocol edits, repeat the permission/gate search and inspect
remaining hits by authority. Review the three allowed workflows and the two rejected
shortcuts in the acceptance criteria. Run structural/catalog and relevant link
checks. A text search alone cannot establish semantic preservation or conformance.
