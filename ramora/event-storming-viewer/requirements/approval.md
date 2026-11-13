# Approval requirements and Problem Frames extension

> **Superseded historical model.** [S7](../requirements.md) excludes approval; below is not an active contract.

Part of the [viewer requirements](../requirements.md). **S5 confirms inspection
plus approval, excluding board editing. S6 confirms authoritative approval without
authentication or identity verification.** Approval is a decisive sign-off for its
stated snapshot and scope, not merely a comment. Authority comes from the trusted
review process, not proof of identity. Other mechanics remain proposals and are
not implemented. Approval does not establish business truth, consensus, or
authorization outside its stated scope.

## Domains, phenomena, and assumptions

This extends the authoritative [context](context.md), without renaming its IDs.

| ID | Definition | Properties / control / participation |
| --- | --- | --- |
| D7 | Approval record, separate from board assertions | Designed lexical workpiece; M1 creates/updates its values in response to D1. D3 mediates external persistence; D1 and future reviewers consume it. |
| P9 | Confirm approval or withdraw a prior approval, with declared reviewer, scope, meaning, and reason | D1 controls; D3 delivers to M1. Inspection, selection, and export are not approval commands. |
| P10 | Approval-record values and their visible/exported representation | M1 controls record-update outputs to D3/D4; D7 fixes values in an imported record. M1/D1 observe supplied values; D3 controls completed saving. |
| P11 | Claimed reviewer identity, role, authority, and review time | D1 supplies identity/authority declarations to M1; time source must be identified. Actual authority is not directly observed. A local clock is not a trusted timestamp. |
| A6 | The review process trusts approval decisions without authenticating actors or verifying identity | S6 establishes authoritative effect as policy, not proof of who acted. Local attribution and imported records can be forged; no identity assurance or non-repudiation is promised. |

D7 can be exported/reloaded through D3 using P6/P7 alongside D5 or separately;
the packaging is undecided. Existing `session.review` prose in D2 is source text,
not a machine-issued approval record. Approving must not rewrite that text or
change occurrence evidence statuses such as `inferred` to `observed`.

## Proposed world requirements

Requirements derive from S5/S6; safeguards also derive from S2's evidence rules.
Authoritative effect and no identity checks are confirmed; remaining details are proposed.
PF constraint links restrict world records/presentation, not human belief.

| ID | Desired world condition | PF references | PF constrains |
| --- | --- | --- | --- |
| R9 | After explicit confirmation, an authoritative approval record identifies the reviewed snapshot, exact scope, declared reviewer, decision meaning, and recorded time with its provenance. No authentication or identity verification is required. Inspection alone creates no approval. | D1/P9/P11, D2/P2, D7/P10 | D7/P10 |
| R10 | Approval never modifies board assertions. A record applies only to its identified snapshot and scope; different, changed, or unverifiable content is not presented as covered. Filter state alone cannot define or expand approval scope. | D2/P2, D7/P10, D4/P5 | D7/P10, D4/P5 |
| R11 | Reviewers can distinguish absent, approved, withdrawn, and nonmatching/unverifiable approvals, see provenance and assurance limits, and inspect the exact scope. An applicable approval is authoritative within that scope without identity checks; it is not consensus or authority beyond that scope. | D1/P11, D7/P10, D4/P5, D6/P8 | D4/P5 |
| R12 | A permitted withdrawal preserves the original attribution and scope together with the withdrawal reason and attribution. A replacement decision does not silently erase earlier decisions; conflicting imported claims remain distinguishable rather than automatically merged into approval. | D1/P9/P11, D7/P10, D4/P5 | D7/P10, D4/P5 |
| R13 | On successful approval export/reload, the saved/reloaded record preserves decisions, history, provenance, and snapshot binding. Unsaved local changes remain identified as such; cancelled downloads or tab closure do not create a false durability claim. | D7/P10, D3/P3, D5/P7, D4/P5 | D5/P7, D7/P10, D4/P5 |

“Permitted” in R12 requires an agreed process-level withdrawal policy, not
authenticated access control. Snapshot identity must cover
all board values, including custom fields, independent of presentation filters;
the equivalence algorithm and record format are not selected. A digest, if used,
would identify content, not authenticate its approver.

## SP5 · Approval workpiece — Simple Workpieces

D1 is the user, D7 the lexical workpiece, D2 the immutable reference, and M1 the
recording machine. P9 commands change D7, not the board. Information Display
also applies to D4's review-status projection. These are responsibilities, not
new services.

**S-SP5:** Present the exact snapshot/scope and approval meaning for confirmation;
on a valid P9 issue the corresponding P10 record/update. Preserve prior decisions;
reject ambiguous bindings. Present applicable approvals as authoritative without
identity checks. Display declared attribution separately from source evidence.
Export/reload records with their bindings, history, and assurance limits.

**Argument:** Under A1/A2/A4, faithful command handling and value preservation
can establish R9–R13. A6 supplies the policy that gives the decision authoritative
effect. It does not establish authentic attribution or truthful business assertions.

**C5:** a second person imports an edited record claiming the first person's
approval. Structural validation and content matching succeed, yet attribution is
false. S6 deliberately does not require identity-based prevention. Trusted artifact
handling is a process responsibility; test binding and history integrity without
claiming impersonation detection or non-repudiation.

## Composition and checks

- **CO5 / SP1, SP2, SP5:** filtering cannot conceal approval scope or turn partial
  review into whole-board approval. Test filter changes and missing scope IDs.
- **CO6 / SP4, SP5:** import replacement and pending reads cannot retarget a
  confirmation. Test approval during overlapping imports and changed snapshots.
- **CO7 / SP3, SP5:** board export still preserves D2; approval export preserves D7
  separately in meaning. Test save cancellation, reload, withdrawal, conflicting
  records, and unsaved changes before replacement/closure.

These are proposed checks; none has run. No approval capability exists in the
current viewer. Product owner/facilitator are proposed policy owners. Remaining
decisions: approval meaning/granularity, withdrawal rights, conflicting-record
resolution, and retention. S6 resolves authority versus identity assurance; it does
not approve every detailed policy.
