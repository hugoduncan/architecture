# Simplify the CLI approval flow

## Intent

An authorized caller can make a supported CLI change without transporting approval
artifacts between commands. Explicit semantic judgments, valid records, recoverable
publication, and unrelated work remain protected.

## Context and governing propositions

[Task 021](../../closed/021-separate-approval-policy-from-decisions-protocol/design.md)
and [D39](../../../systura/decisions/systura-decisions-protocol/decisions/D39-leave-authorization-policy-to-adopting-workflows-and-tools.md)
separate authorization policy from protocol semantics. They did not change CLI gates.
Today, authoring and maintenance require a saved preview response, copied token, and
second invocation. Tokens bind captured inputs; they do not establish permission or
semantic approval. This task changes that CLI policy, not the protocol.

Governing context, purpose, and qualities:

1. R28 defines single-developer, non-shared-computer use. CLI-R16 retains prototype
   maturity; this is not a production authorization system.
2. CLI-R1/R4 require reliable, low-effort caller-directed maintenance. CLI-R4/R11 revision 2 now require optional preview and direct application.
   CLI-D2 replaces the conflicting choices; runtime implementation remains open.
3. CLI-R13 and D21/D22/D24 retain materiality, revision identity, explicit edge review,
   committed non-pending targets, and pending-state meaning.
4. CLI-R17/CLI-D1 retain operation serialization, atomic file replacement, and guarded
   recovery. CLI-D2 replaces CLI-D1 and retains these protections without token exchange.
5. D14 and task-012 R22/R23/D27/D28 describe the older publication policy. Review their
   applicability rather than silently treating D39 as their replacement.
6. Q1/Q2 concern context and maintenance costs. Fewer caller steps are the intended
   improvement; no measured runtime or maintenance saving is claimed.

Resolve proposition paths through the [requirements index](../../../systura/decisions/requirements-index.tsv)
and [decisions index](../../../systura/decisions/decisions-index.tsv).

## Selected design

### One invocation, explicit write selection

Use one command per operation. Without `--apply`, it returns a non-mutating preview.
With `--apply`, it computes, validates, and publishes the requested change against
current inputs in one invocation. No interactive confirmation, saved-preview file,
opaque token, or separate approval exchange is required.

Authoring commands are `pin`, `revision`, and `init-marker`. Maintenance keeps
`change`, `retire`, `restore`, and `reindex`; relationship regeneration keeps `build`.
All use the same optional `--apply` rule. Keep `recover --apply` as explicit recovery,
not an ordinary previewable model change. Read commands remain read-only.

Retain explicit operation inputs: selected IDs and paths, reviewed target revision,
`--affirm-reconciled`, source classification, prepared revision where required, and
material/non-material classification with its applicable reason. These express
semantic judgments, not redundant permission confirmations. No default target pin,
automatic materiality classification, or bulk freshness-based reconciliation is added.

### Separate caller review from execution safety

An optional preview describes that invocation's state. It is not a reservation or
binding approval artifact. A later `--apply` recomputes from current inputs; changes
since the preview alone do not require refusal. The caller must review the actual
source and target basis and avoid external edits between semantic review and apply.
For a pending source, affirmation concerns the exact proposed source state used by
the invocation. The CLI does not authenticate that review or prove its completion.

Within each invocation, retain input capture and rechecks, complete proposed-catalog
validation, allocation rules, conflict handling, the shared operation lock, atomic
replacement, and guarded journal recovery. Refuse changes during capture/publication
rather than overwrite them. No lock spans separate invocations or controls external
editors, Git, or other worktrees.

### One current interface

Remove the saved-preview/token write interface rather than keep a second publication
mode. Reject obsolete commands and `--preview FILE`/`--token` arguments with structured
usage errors and no writes. Never reinterpret an old preview-only command as a write.
Old preview files are inert caller files; do not migrate or delete them. Document the
breaking write-interface change. Preserve existing read results and the viewer's six
public read operations. Preview and write results must clearly identify their mode,
changed files, and diffs without presenting a token as approval evidence.

The pre-implementation [design review](design-review.md) records model dispositions.
The [interface plan](interface-plan.md) fixes command/result mapping and the shared
publication boundary. These describe the target; public command behavior is not yet changed. The internal
invocation-local publisher is implemented and verified with authoring and maintenance
and relationship-build proposals. Recovery tests exercise the public `recover --apply` command for partial publication
rollback and refusal after a later edit. Direct-publication tests also cover changes to HEAD,
the staged index, retained refs, and conflict-file bytes during execution. The legacy transport adapter now uses that same publisher and preserves Proposal
values through all three callers; changes after its initial
preview comparison report `capture-race`. Public command migration remains open. Public usage tests now isolate missing or
invalid semantic inputs without saved-request tampering; their command names still
need migration. An internal direct-publication check also verifies
refusal when a destination becomes an external symlink after capture; it preserves
the external target and repository state. Pin execution rechecks also retain pending-target
and source-classification rejection; these semantic errors can precede a generic
`capture-race` error when the changed input is no longer valid. A real-process
check also verifies lock exclusion during direct publication recheck and result
handling, with successful reads after lock release.

The shared CLI now has an internal `proposal_result` boundary for token-free
preview/write results and post-write pending state. Public dispatchers do not yet
use it; public command behavior remains unchanged. The result boundary now uses canonical
operation names and has preview/write coverage for every ordinary write family,
including no-op reindex. Internal capture descriptors remain unchanged.

## Scope and exclusions

Cover all three Decisions CLI entry points, their maintained usage/result guidance,
public-interface tests, and governing CLI model records. Reuse existing publication
and validation responsibilities; no new service, component, policy engine, review
ledger, or configuration profile is selected.

No automatic staging/commits, viewer write flow, workflow permission changes,
protocol rewrite, Entities behavior change, storage migration, broad refactor, or
historical-task rewrite. External policy still determines permission to invoke a
write. Git commits and fresh pins remain insufficient evidence of approval.

## Alternatives

- Documentation or a shell wrapper: hides token handling but retains the mandatory
  two-stage mechanism and its maintenance cost.
- Add direct apply beside saved-preview apply: preserves review-time binding but
  keeps two write policies and interfaces. Not selected for this prototype.
- Write by default: fewer characters, but turns inspection into mutation. Rejected.
- Optional preview and direct explicit apply: selected; separates caller review from
  execution safety, with the loss of cross-invocation input binding stated above.

## Acceptance criteria

1. Each ordinary write operation previews without model/index mutation by default
   and succeeds with one `--apply` invocation, with no saved file or token.
2. Missing or invalid semantic inputs fail without writes. Pending targets, invalid
   edges, known conflicts, and invalid allocations retain their existing rejection
   rules. Mechanical maintenance preserves pins and cannot invent review judgments.
3. Preview-then-edit-then-apply uses current valid inputs, not saved output. Documentation
   and tests distinguish this from changes during execution, which still cause refusal.
4. Publication retains lock contention, complete validation, input rechecks, safe
   destinations, unrelated-edit preservation, atomic replacement, and guarded recovery.
   Interrupted writes remain recoverable; later conflicting edits block recovery.
5. Obsolete write syntax fails without mutation. No command stages or commits. Successful
   writes remain pending; successful previews/validation do not establish review.
6. Help, examples, result documentation, and tests agree on the new interface. Existing
   read contracts and bundled viewer reads remain compatible.
7. Record the new CLI choice and explicitly reconcile conflicting current propositions
   using material-revision/replacement rules. Preserve historical task evidence and
   unassessed pins; do not declare requirement satisfaction from structural success.
8. Verification covers each write family plus shared failure/preservation boundaries.
   Record evidence and limits without claiming production readiness or measured savings.
