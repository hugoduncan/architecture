# VIEW-D2 Check Material Revisions and Pins Before Confirmation

Revision: 1

## Historical CLI applicability notice

The CLI token and CLI-D1 references below describe the publication interface that
existed when this choice was recorded. They are historical, not instructions to
use the current CLI. [CLI-D2](../../systura-cli/decisions/CLI-D2-use-optional-preview-and-direct-guarded-apply.md)
replaces CLI-D1; task 022 removed saved-preview/token transport and uses optional
preview or current-input direct `--apply`. See the
[current contract](../../systura-cli/result-contract.md) and
[viewer integration boundary](../INDEX/integration-boundary.md).

This notice corrects the external CLI basis only. It does not change the selected
viewer checks, explicit human confirmation, or prohibition on staging and commits.
Invocation-local rechecks, validation, locking, and recovery remain CLI safeguards.
Binding the viewer's expected edge, old pin, endpoint revisions, and non-pending
state to publication remains required and unverified through public interfaces.
Direct apply does not supply that deferred guarantee. Viewer writes remain deferred;
revision 1 and the unassessed relationships below are unchanged.

## Subject

The mechanism for checking that a link confirmation still applies to the model
reviewed by the developer.

## Alternatives

- Bind the whole review to exact captured files with a general evidence-session or
  shared-snapshot interface.
- Check the reviewed edge, material revisions, and selected pin at confirmation,
  while retaining the CLI's publication safeguards.
- Update the pin without checking the reviewed values. This can publish a judgment
  against a different source, target revision, or relationship.

## Chosen alternative

Use material-revision and pin checks for this local prototype. The user selected
this simpler mechanism and accepted that it does not establish exact-text identity.

When opening a link review, retain the selected repository/worktree, source ID and
revision, relationship kind, target ID, existing target pin, and current target
revision shown. Obtain model and evidence data through public CLI operations.
Keep this small review context in disposable viewer state; do not introduce a
persistent session, a viewer session token, or a general capture API.

On the developer's explicit confirmation, check that:

1. The selected repository/worktree is unchanged.
2. The same source/kind/target edge exists with the same stored pin.
3. Source and target material revisions match those shown during review.
4. Both endpoints remain committed and non-pending, including staged-only changes.
5. Required evidence is available and no known identity conflict blocks the operation.

If any check fails, do not write. Ask the developer to refresh, inspect, and confirm
again. Otherwise, request the selected pin update to the reviewed target revision.
The affirmative reconciliation and non-material classification remain human judgments;
matching numbers do not supply them.

Bind these checks to the state used for CLI publication. Preserve existing CLI
preview/apply tokens, exact-input rechecks, validation, locking, and recovery within
that operation. A check against an unrelated earlier read is insufficient. Internal
preview/apply adds no user-facing diff or second approval step. Do not stage or commit.

## Rationale

A general model-and-evidence session mechanism adds complexity beyond the prototype's
needs. Material revisions are the model's meaning-level references. Comparing them,
together with the edge and old pin, provides a bounded check that is easy to explain.
Manual refresh is sufficient; the viewer shows last-loaded observations rather than
continuously synchronized or atomically captured model state.

## Consequences

- No shared snapshot across graph, status, definitions, and history is required.
  Keep provenance and compare applicable review values; do not claim atomicity.
- Committed non-material text changes, review-note changes, and updates to other pins
  can pass these checks. The review is against material revisions, not necessarily
  the same exact text. Known adverse issues are not cleared by matching numbers.
- Pending endpoint edits still block this workflow even if their revisions match.
  Missing history and conflicting identities remain errors, not approval.
- A source/target revision or selected-pin change requires renewed review. Unrelated
  commits or a changed HEAD alone do not invalidate revision-level agreement.
- Same-number material conflicts cannot be detected by numeric comparison alone;
  valid revision discipline and explicit known-conflict handling remain necessary.
- The CLI retains its stronger safeguards during publication. Its current public
  preview/apply support does not by itself prove that all expected-value checks above
  can be bound to that publication. That integration must be verified before acceptance;
  no private parsing or check-then-write race is an acceptable substitute.
- This is a viewer design choice. D33 now leaves concurrency behavior to protocol
  implementations, so the protocol no longer requires exact-input agreement across
  the review interval. CLI-D1 retains operation-level input checks and publication
  safeguards. Public-interface binding of the viewer's expected values is still
  required; a fresh preview alone does not establish that binding.

No implementation, satisfaction, or measured reduction in effort is claimed.
Addresses links below remain unassessed; committing the revised requirements does
not itself reconcile these links or supply reviewed pins.

## Relationships

- Addresses: [VIEW-R4 — Identify Model State and Evidence Scope](../requirements/VIEW-R4-identify-model-state-and-evidence-scope.md)
- Addresses: [VIEW-R8 — Apply Review Updates to the Working Repository](../requirements/VIEW-R8-apply-review-updates-to-the-working-repository.md)
- Addresses: [VIEW-R12 — Make Loading and Failure States Explicit](../requirements/VIEW-R12-make-loading-and-failure-states-explicit.md)
- Addresses: [VIEW-R16 — Use the Systura CLI for Model Operations](../requirements/VIEW-R16-use-the-systura-cli-for-model-operations.md)
- Addresses: [VIEW-R18 — Coexist with Editors and Git Operations](../requirements/VIEW-R18-coexist-with-editors-and-git-operations.md)
