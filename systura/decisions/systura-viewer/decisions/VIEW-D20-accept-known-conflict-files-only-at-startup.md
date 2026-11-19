# VIEW-D20 Accept known-conflict files only at startup

Revision: 1

## Subject

Caller-asserted known conflicts.
## Alternatives

Repeatable startup option passed to every read; browser-supplied
files; no support.
## Chosen alternative

A repeatable `--known-conflict FILE` startup option. The
service passes the files to every CLI read. The browser cannot change them.
## Rationale

VIEW-R6 requires known identity conflicts to block confirmation.
Without confirmation, the viewer shows them as evidence errors. Startup-only
configuration keeps browser input away from file paths (VIEW-R13, VIEW-D6).
## Consequences

Restart to change the files. The CLI validates them. A matching
conflict makes a whole `status` stream unavailable, as in
[decision 5](VIEW-D17-keep-structural-and-freshness-findings-as-separate-streams.md).
VIEW-R4 allows this, because unavailable evidence blocks confirmation, not all
exploration: without a catalog error (decision 5), `graph`, `node`, and
`validate` stay available.

## Evidence and review limits

Implemented in task 015. See the [acceptance evidence](../../../../munera/closed/015-systura-viewer-read-only-inspection/evidence-acceptance.md).
Expected benefits are not measured outcomes. Reviewable links remain unassessed
and unpinned; implementation and tests do not establish approval or satisfaction.

## Relationships

- Addresses: [VIEW-R6 — Inspect the Evidence for a Local Link Review](../requirements/VIEW-R6-inspect-the-evidence-for-a-local-link-review.md)
- Addresses: [VIEW-R13 — Keep Local Repository Operations Safe](../requirements/VIEW-R13-keep-local-repository-operations-safe.md)
- Related to: [VIEW-D6 — Bind One Foreground Service to One Worktree](VIEW-D6-bind-one-foreground-service-to-one-worktree.md)
