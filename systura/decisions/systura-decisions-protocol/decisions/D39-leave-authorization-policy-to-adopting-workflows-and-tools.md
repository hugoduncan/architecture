# D39 Leave Authorization Policy to Adopting Workflows and Tools

Revision: 1

## Subject

The boundary between Systura Decisions semantics and authorization policy.

## Alternatives

- Keep protocol-mandated authorization, preview/apply, and no-automatic-commit gates.
- Leave authorization policy to adopting workflows and tools while retaining explicit
  semantic judgments and mechanical validity rules.
- Remove semantic review obligations as well as permission gates.

## Chosen alternative

Leave authorization policy to the adopting workflow or tool. That policy selects who
may edit and review, required confirmation steps, permission for automation, and
permission to stage or commit. Systura Decisions does not require a separate approval
exchange, a preview/apply gate, or a prohibition on automatic staging or commits.
It grants no repository, operating-system, or agent permission. Applicable local
permissions and stricter tool policies still govern actions.

Keep semantic review explicit. A reviewer must classify materiality and replacement
identity and judge source suitability for the selected target revision. Reviewer
selection is policy; the required judgment is not optional. Mechanical checks must
not supply judgments from byte comparisons, structural success, or matching numbers.

A pin update requires affirmative reconciliation for the selected source, relation,
target, and reviewed current target revision. Do not copy numbers from a freshness
report as a substitute for review. Review outgoing relationships on source edits,
even when their pins match. Keep unresolved or adverse issues explicit; a matching
pin does not clear them. Reads and mechanical maintenance must not invent judgments,
choose replacements, or advance pins as a consequence of repair.

Keep identity, revision allocation, relationship syntax, retained history, validation,
pending-state meaning, and valid-result rules unchanged. Source-edit review may use
the explicitly reviewed proposed source with a committed, non-pending target; it
remains provisional until source edits and pins are coherently committed. A commit
records durable state, not correctness or approval. Validation and fresh pins do not
establish completed review or durable reconciliation of pending edits.

Existing CLI preview/apply and no-commit behavior remains local product policy.
Existing viewer human-confirmation and Git-tool publication choices remain local
product policy. Existing workflow restrictions on preparation and publication remain
workflow policy. This choice does not remove a gate, add an automatic-commit feature,
or change repository permissions. Systura Entities remains independently governed.

## Rationale

The user selected removal of protocol permission gates while retaining review meaning,
then requested task 021 and recording of this decision. Direct developer editing,
automation under standing permission, and per-change confirmation can produce records
with the same meaning and validity. None needs a new protocol approval record.
Removing review obligations would instead weaken what a reconciled pin means.

The [task design](../../../../munera/closed/021-separate-approval-policy-from-decisions-protocol/design.md)
records the selected scope. The [conflict review](../../../../munera/closed/021-separate-approval-policy-from-decisions-protocol/proposition-conflict-review.md)
examines affected propositions against baseline
`1d416f5b9872c5367083e526d51de23a5443a3c3`.

## Consequences

- State one primary authorization boundary in the standalone protocol and remove
  conflicting permission gates. Keep its rules independently complete and mechanistic;
  this development record must not supply missing operational meaning.
- D33 separates concurrency policy; this decision separates authorization policy.
  Neither scope is silently expanded. D33 already retains D14 and D28 as tooling
  choices. Preserve them without replacement, retirement, or changes to their pins.
- D21–D24 retain identity, fields, local review, and relationship representation.
  CLI and viewer requirements can remain stricter than protocol conformance requires.
- No approval service, role model, review ledger, schema, or software component is
  introduced. No measured context or maintenance improvement is claimed.
- Recording this choice alone does not establish protocol implementation or
  conformance. Task 021 must align protocol wording and maintained guidance.
  Addresses links below remain unassessed; no reviewed basis or requirement
  satisfaction is inferred from recording this decision.

## Relationships

- Addresses: [R17 — Make Protocol Standalone and Mechanistic](../requirements/R17-make-protocol-standalone-and-mechanistic.md)
- Addresses: [R28 — Scope the Protocol to Single-developer Use](../requirements/R28-scope-the-protocol-to-single-developer-use.md)
- Related to: [D14 — Automate Navigation and Index Maintenance](archived/D14-automate-navigation-and-index-maintenance.md)
- Related to: [D33 — Leave Concurrency Policy to Implementations](D33-leave-concurrency-policy-to-implementations.md)
- Affects: [Q1 — LLM Context Usage](../qualities/Q1-llm-context-usage.md)
- Affects: [Q2 — Maintenance Cost](../qualities/Q2-maintenance-cost.md)
