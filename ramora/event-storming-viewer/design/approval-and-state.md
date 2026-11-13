# Approval flow and state boundaries

Part of the [proposed redesign](../design.md). UX4/UX5 operationalize R4/R5/R9–R13
and KAOS KG6/KG8–KG12. This is design intent, not implemented functionality.

## Deliberate authoritative approval

Recommend whole-board approval for the first release, subject to policy agreement.
If partial scope is selected instead, add an explicit scope picker and dependency
rules; never reuse search results or selected notes implicitly as approval scope.
The UI must state the chosen scope regardless of current filters.

1. **Review board** opens a review summary: board title, snapshot identifier,
   Current/Proposed, scope, full note/link counts, evidence distribution, hot spots,
   source review text, and missing participant/evidence information. Do not equate
   visiting every note with having reviewed it.
2. Display the agreed approval meaning verbatim. Collect declared reviewer name
   and optional rationale under the proposed record contract. No login, identity
   verification, signature requirement, or role-permission lookup.
3. **Approve this snapshot** explicitly confirms an authoritative decision. Show
   exact scope and a concise statement: “Authoritative for this scope. Reviewer
   identity is declared, not verified.” Missing evidence is visible, not an
   automatic prohibition unless the review policy says so.
4. Append a review record; do not alter board values, note evidence status, or
   source `session.review`. Display “Approved · local changes not yet saved.”
   Export is a distinct next action; cancelling confirmation records nothing.

An invalid snapshot or unresolvable scope prevents confirmation with a reason.
Snapshot replacement invalidates an open confirmation. Prevent duplicate handling
of the same command; never treat duplicate delivery as a second reviewer decision.
The sample is clearly marked; approving it cannot imply approval of imported work.

## History and applicability

Review history lists decision ID, declared reviewer, snapshot/scope, meaning,
time/provenance, and withdrawal/replacement references. Applicable approval is
shown as authoritative even without authentication. Use distinct labels for
Not approved, Approved, Withdrawn, Different snapshot, Unverifiable binding, and
Conflicting records. “Unverifiable” refers to content binding, not identity.

Withdrawal requires explicit target and reason, retains the prior record, and
follows the agreed trusted-process policy. A replacement cannot erase history.
Do not automatically resolve conflicts by local timestamps. Until conflict rules
are agreed, expose the conflicting records and avoid a single approved summary.
An approval for a previous snapshot remains historical, never silently transferred.

## Saving and replacement

Separate **Export board** from **Export review package**. The former preserves the
original complete board values. Proposed review packaging includes the board and
separate review records in a versioned envelope so recipients can reopen the
exact reviewed snapshot; this is a recommendation, not a selected interchange
contract. Keep version-1 board import/export compatible. Do not reinterpret arbitrary
custom board fields as trusted approval records.

Track locally changed review state separately from download requests. Standard
browser downloads do not reliably prove saving. After export, say “Download
requested; verify the file before closing.” A user acknowledgment may record
“Saving confirmed by user,” never machine-verified durability. Reopening and
checking a package provides readback evidence, not a guarantee of future retention.

Before in-app replacement, offer **Export review**, **Discard local review changes**,
and **Cancel**. Export alone does not dismiss the guard. Browser-close warnings are
best-effort; no promise against crash or forced-close loss. Automatic browser
storage is deferred until retention/privacy policy is agreed.

## Proposed implementation responsibilities

Keep local static assets and pure model helpers; do not require a server or build
system merely for the redesign. Modules are responsibilities, not a commitment
to a framework or one file per component.

| Boundary | Owned state / responsibilities | Permitted dependencies |
| --- | --- | --- |
| Board model | Immutable accepted values, ID indexes, structural/schema and explicit-reference validation | No DOM or review mutation |
| View controller | Selection, query, filters, per-view scroll/zoom, back/forward history | Read board; dispatch presentation updates |
| Board/list/inspector projections | Render consistent state; emit navigation commands | Shared selectors; no independent snapshot copies |
| Review model | Decisions/history, applicability, local-change state, confirmation context | Read snapshot identity; never write board |
| File adapter | Read generations, validation staging, import/export packaging | Explicit controller commands; plain-text diagnostics |

Board admission preserves R4's structural checks and the version-1 contract:
field types, enumerations, limits, unique IDs within each collection, valid
references, and rejection of self-links. An accepted board is structurally valid,
not approved or factually validated; these checks do not validate business truth,
source accuracy, or workshop completeness.

Use pure commands/selectors for transitions and an atomic accepted-state boundary.
Stage reads, model validation, and derived indexes before acceptance. Keep prior
state until replacement succeeds; render faults need a fallback rather than the
current overly broad “previous board unchanged” promise. Review confirmation carries
snapshot identity and is rechecked when applied. View filters never participate
in snapshot equality. Navigation history resets on replacement, not filtering.

Snapshot identity must include all parsed board values and ignore only agreed
serialization differences. Canonicalization, numeric limits, digest choice, and
collision handling need a separate contract before approval ships. A digest is
content identification, not reviewer authentication. Imported review text follows
the same data-only rendering rules as board text.

## Delivery gates and unresolved decisions

1. Prototype and evaluate inspection UX without changing the board format.
2. Implement/test navigation state and staged import; preserve structural/schema,
   explicit-reference, presentation-fidelity, and local-file checks.
3. Agree approval meaning/granularity, withdrawal/conflict policy, snapshot identity,
   review packaging, and retention before implementing approval persistence.
4. Verify stale-confirmation, conflicting-record, cancelled-save, and readback paths.

The trusted-process authority policy is settled. These gates must not reintroduce
authentication as a hidden prerequisite or describe pending approval as implemented.
