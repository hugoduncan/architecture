# CLI-D2 Use Optional Preview and Direct Guarded Apply

Revision: 1

## Subject

The Decisions CLI write interaction, navigation maintenance, and local publication.

## Alternatives

- Retain mandatory saved previews and tokens.
- Hide the token exchange in a wrapper.
- Support both saved-preview apply and direct apply.
- Use optional preview and one direct explicit apply.

## Chosen alternative

Select optional preview and direct `--apply` for pin, revision, init-marker, change,
retire, restore, reindex, and relationship build. Without `--apply`, return a
non-mutating preview. Apply computes and validates the proposal from current inputs
in one invocation. Reject obsolete commands and saved-preview/token arguments
without writes. Keep recovery explicit through `recover --apply` and reads read-only.

A preview is not a reservation or approval artifact. A later apply uses current
inputs, not the earlier preview. Retain explicit semantic inputs: reviewed target
revision, affirmative reconciliation, source classification, prepared revision where
required, and materiality with its applicable reason. Do not infer these judgments
from freshness. The caller must review the actual source and target basis, including
the exact proposed pending source, and avoid external edits during review and apply.
Permission comes from adopting policy; the CLI does not authenticate review.

Retain invocation-local capture and rechecks of HEAD, relevant refs, staged catalog,
and exact read/write inputs. Validate the complete proposed catalog before publication.
Refuse changed execution inputs, unsafe destinations, invalid edges, pending targets,
and caller-reported unresolved conflicts. Keep retained/pending allocation checks:
explicit material or lifecycle advance uses the next unused revision; new IDs start
at 1. Non-material maintenance and reindex never advance revisions or pins.

### Coordination and publication

Use one exclusive nonblocking OS advisory lock (`fcntl.flock`) at the worktree's
`git rev-parse --git-path systura-maintenance.lock`. Retain this existing path to
coordinate with the prior writer lock. The lock file is independent of model files
and the recovery journal; never delete or replace it. File existence is not ownership.
Process exit releases the OS lock, including abnormal termination.

The common CLI dispatcher parses arguments, locates the worktree, acquires the lock,
then captures HEAD and model inputs. Hold the lock through operation execution and
result construction, including post-write validation. A busy operation returns the
existing `writer-busy` code and exit 2 even when the holder is a reader. No automatic
wait/retry, shared-reader mode, or lock across human review is introduced. Help and
argument errors do not require a lock.

Use temporary files in each destination directory, flush file data, and atomically
replace destinations with `os.replace`. Preserve file modes. Retain the existing
before/after journal for multi-file publication and guarded recovery. All repository
operations except recovery refuse an unfinished journal with `recovery-required`.
The publisher uses the caller-held lock; do not acquire a second nested writer lock.

### Navigation and lifecycle maintenance

Provide document-authoritative commands for title/path changes, retirement,
restoration, and index regeneration. Definitions remain authored Markdown; derive
proposition index metadata from canonical first-line IDs/titles and definition
locations. Preserve existing TSV schemas and typed relationship syntax. Generate
relationship indexes only after the proposed state passes structural validation.

A preview lists changed files and unified diffs. Explicit apply updates mechanically
implied metadata and navigation without choosing replacements or review outcomes.
Support plain relative inline Markdown links, including fragments, across tracked
and non-ignored repository Markdown files. Include active and archived definitions;
rebase moved definitions' outgoing links and repair incoming paths and canonical
`ID — Title` labels. Preserve custom labels, external URLs, code examples, compact
version references, and assessment JSON. Historical references still resolve through
Git indexes, not rewritten current paths.

Reject affected unsupported link syntax rather than guessing. General Markdown,
HTML, images, reference-style links, encoded destinations, and external documents
remain outside the automatic transformation guarantee. Optional preview exposes
changed files and diffs; it does not bind a later apply.

Reindex may reconcile manually changed headings/paths and add new definitions, but
must not silently delete known IDs or change model/type or lifecycle. Retirement and
restoration preserve identity and allocate a lifecycle revision. Replacement selection
remains separate semantic work. Sort index rows deterministically and retain empty
existing indexes. Mechanical repairs preserve pins and do not record reconciliation.

Guarded recovery restores original bytes only when touched files still match recorded
before/after states; later conflicting edits require manual reconciliation. Preserve
unrelated work. No automatic staging, commits, replacement redirection, or reassessment.

### Applicability

This product choice replaces CLI-D1 and D14. Task-012 R22/R23/D27/D28 remain historical
allocations and evidence, not obligations to retain token exchange in the current CLI.
Their query roles, semantic inputs, allocation, capture, and guarded publication remain;
their cross-invocation token binding does not govern the new interaction. Do not copy
their dependency pins or claim their acceptance scenarios verify this change.
Viewer write confirmation and workflow permission policies are unchanged.

## Rationale

One current interface reduces caller bookkeeping without confusing token possession
with permission or semantic approval. Existing publication and navigation responsibilities
can implement the change without a new service or component. Document authority and
bounded mechanical repair remain separate from semantic decisions.

## Consequences

The write interface breaks; read contracts remain unchanged. Earlier preview inputs no
longer bind a write. Execution checks remain defensive, not universal race prevention.
Editors, Git, and other worktrees do not obey this worktree lock. Reads and previews
contend and may create the stable lock file under Git metadata. Several atomic file
replacements are not a globally atomic transaction. Interrupted writes need recovery;
no power-loss durability guarantee or directory synchronization is established.
Python 3.10+, Git, and Unix `fcntl.flock` remain required, with no new dependencies.
Unsupported references need human attention. No hook is installed. Successful validation,
commit, or pin agreement does not establish approval, satisfaction, measured savings,
or production readiness. This is the selected target; task 022 runtime work remains open.

## Relationships

- Replaces: [CLI-D1 — Use One Operation Lock and Atomic File Replacement](archived/CLI-D1-use-one-operation-lock-and-atomic-file-replacement.md)
- Replaces: [D14 — Automate Navigation and Index Maintenance](../../systura-decisions-protocol/decisions/archived/D14-automate-navigation-and-index-maintenance.md)
- Addresses: [CLI-R4 — Make Authorized Model Maintenance Safe and Low Effort](../requirements/CLI-R4-make-authorized-model-maintenance-safe-and-low-effort.md)
- Addresses: [CLI-R11 — Apply Explicit Changes Against Reviewed Inputs](../requirements/CLI-R11-apply-explicit-changes-against-reviewed-inputs.md)
- Addresses: [CLI-R17 — Coordinate Local Repository Operations](../requirements/CLI-R17-coordinate-local-repository-operations.md)
- Addresses: [R7 — Minimize Mechanical Maintenance](../../systura-decisions-protocol/requirements/R7-minimize-mechanical-maintenance.md)
- Addresses: [R4 — Preserve Relationship Integrity](../../systura-decisions-protocol/requirements/R4-preserve-relationship-integrity.md)
- Depends on: [D10 — Maintain Document Authority](../../systura-decisions-protocol/decisions/D10-maintain-document-authority.md)
- Affects: [Q2 — Maintenance Cost](../../systura-decisions-protocol/qualities/Q2-maintenance-cost.md)
