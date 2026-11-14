# Version and review operations

These are operation contracts, not executable command lines. An implementation must
supply its invocation interface; no originating-repository script is required.
Inputs refer to the adopting Git worktree root. Operations return structured results;
JSON is the interchange representation. Operational errors must be explicit, not
empty successful results. No operation automatically stages, commits, changes
proposition definitions, or invents review judgments.

## Read operations

- **current(ID):** validate committed, staged, and working catalogs; return identity,
  metadata, lifecycle, the current committed version/reference (null for a
  new proposition), and a pending flag. Unknown IDs fail. Displayed committed
  references never include pending edits.
- **resolve(reference, include-content=false):** apply the complete
  [version-resolution procedure](versioning.md); return full commit, compact reference,
  identity, metadata, and lifecycle. Include historical definition content only when
  requested.
- **history:** validate and return original review-event objects, retaining their
  schemas and fields. Supersession determines ordering, not timestamps; no chronological
  return order is required.
- **check** and **report:** follow the [reporting contract](review-reporting.md).

## Assess operation

Inputs are source reference, target reference, explicit outcome, nonblank explanation,
and relation (default `depends-on`). `depends-on` accepts `valid` or `invalid`;
`addresses` accepts `appropriate` or `not-appropriate`. Reject unsupported relations
or incompatible outcomes. Do not infer relation from endpoint types.

1. Acquire exclusive cooperating-writer ownership at
   `systura/assessments/.write-lock` by creating it only if absent. Reject symlinked
   assessment directories. If the lock exists, fail; inspect interrupted ownership
   before manually removing a stale lock.
2. Validate all existing events and their immutable retention using the
   [event format and integrity rules](review-events.md).
3. Capture HEAD and committed/staged/working catalogs. Resolve both references.
   Require current committed versions with no pending endpoint changes. Require the
   source currently to declare the selected relationship to the target. Retired
   endpoints are permitted.
4. Construct a schema-2 event with a fresh unique event ID, both compact references
   and full commits, supplied relation/outcome/explanation, creation timestamp, and
   all currently unsuperseded event IDs in that stream as `supersedes`.
5. Recheck HEAD and catalogs before publication. If they changed, fail and retry
   from a fresh state; do not publish a review on the captured stale state.
6. Write complete UTF-8 JSON to a temporary regular file in the assessment directory,
   flush and synchronize its content, then publish atomically at `<event-id>.json`
   without overwriting an existing path. Atomic non-overwriting hard-link publication
   is one permitted mechanism. Remove the temporary file and release owned lock on
   completion or failure.
7. Return the new event. Leave it uncommitted and visibly non-durable until an
   authorized Git commit retains it. Commit additions separately from assessed
   proposition changes.

The lock coordinates cooperating review writers only. Use a stable worktree;
it does not exclude arbitrary editors or Git operations. Filesystem publication
is not a Git commit. An adverse judgment does not edit, replace, or retire a
proposition. Corrections append events; never edit/delete committed review bytes.

## Errors and limits

Fail on malformed catalogs or relationships, unresolved references, unsupported
schemas, incompatible outcomes, missing/cross-stream predecessors, cycles,
immutable-event mutation, concurrent state changes, or publication failures.
No failure may silently approve a review or return a clean state.

If exposed as command-line operations, successful current/resolve/history/assess
exit 0 and operational failures exit 2. Check and report use their separate exit
contracts. JSON errors go to stderr; successful results go to stdout.

No reviewer authentication, undeclared relationship discovery, replacement inference,
discarded-ancestry audit, or automatic evidence monitoring is provided.
[Attachment-only changes](attachments.md) do not revise propositions, but adverse
evidence can require another judgment. Automatic normative-support tracking and
abbreviation repair are unspecified. Navigation maintenance is a separate operation.
