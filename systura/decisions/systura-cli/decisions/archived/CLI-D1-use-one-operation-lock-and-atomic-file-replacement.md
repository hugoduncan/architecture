# CLI-D1 Use One Operation Lock and Atomic File Replacement

Revision: 2

## Subject

The local CLI coordination and publication mechanism for one worktree.

## Alternatives

- Assume no overlapping processes and omit coordination.
- Lock writers only; let reads and previews observe an operation in progress.
- Use one exclusive operation lock for reads, previews, applies, and recovery.
- Add shared-reader locks, per-file locks, or a persistent coordination service.

## Chosen alternative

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

Retain exact-input checks and preview/apply tokens within publication. Existing
preview/apply remains two CLI invocations; it need not become two viewer confirmations.
Revision-and-pin agreement across human review remains the viewer's separate contract.
This change does not add a public expected-revision/pin confirmation operation.

## Rationale

The user selected one shared lock and atomic replacement to keep local operation
coordination simple. Serializing reads as well as writes avoids exposing intermediate
multi-file updates to cooperating readers. Extending the existing publication design
avoids another lock, transaction service, or evidence-session mechanism.

## Consequences

- Reads and previews now contend with each other. Reads may create the stable lock
  file under Git metadata but do not change model files or the Git index.
- Atomic replacement prevents partial destination contents. Several replacements are
  not one atomic transaction; a crash can leave a partial catalog requiring recovery.
- No power-loss durability guarantee is claimed. Existing journaling and file flushes
  remain; directory synchronization and storage guarantees are not established here.
- Editors and Git do not obey this advisory lock. Avoid conflicting external changes
  during operations; exact-input checks are defensive, not universal race prevention.
- Linked worktrees have independent locks and shared history. This choice does not
  provide cross-worktree allocation or Git coordination.
- This extends the task-012 publication implementation rather than rewriting its
  historical requirements or replacing its guarded-write mechanism. Coordination is
  CLI policy, not a protocol conformance obligation.
- No automatic staging, commit, approval, or model authority moves into the lock file.

Addresses links remain unassessed; no requirement satisfaction is inferred.

## Relationships

- Addresses: [CLI-R17 — Coordinate Local Repository Operations](../../requirements/CLI-R17-coordinate-local-repository-operations.md)
- Related to: [D28 — Share Guarded Publication Across All Record Writers](../../../task-012-material-revision-tooling/decisions/D28-share-guarded-publication-across-all-record-writers.md)
