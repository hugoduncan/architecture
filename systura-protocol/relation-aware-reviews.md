# Relation-aware review design

Selected design, implemented by the revision commands with real-Git acceptance tests.

Use one review mechanism with distinct relationship kinds. Depends on asks whether
the source remains valid/applicable under its target; Addresses asks whether a
decision remains appropriate for a requirement. Neither establishes satisfaction.
Use `valid`/`invalid` for Depends on and `appropriate`/`not-appropriate` for Addresses.
An adverse outcome does not automatically edit, replace, or retire a proposition.

### Versions and authority

Provide Python-standard-library commands for current-version lookup, historical
resolution, review recording/history, and currency reporting. Retain Markdown
authority and compact Git references. Resolve historical paths through committed
indexes; validate identities, locations, and unique commit objects. Reject shallow,
unavailable, or inconsistent history rather than infer missing states.

Current version is the latest proposition-state transition along HEAD's first-parent
history. State includes definition content and indexed identity, title, path, type,
entity, and active/retired location. A merge differing from its first parent creates
a version, even when importing branch content. Explicit historical references may
identify transitions on other retained branches. Unrelated commits do not revise
propositions. Compare staged and working states with HEAD; pending endpoint changes
cannot receive current reviews. Both reviewed endpoints must be current committed
versions, and the source must currently declare the selected relationship.

### Review identity and persistence

Identify each review stream by `(source ID, relation, target ID)`, not endpoints
alone. Review events retain both endpoint versions. A review or supersession in
one stream cannot clear another, including another relation between the same IDs.

Store immutable JSON events at `systura/assessments/<event-id>.json`, outside
proposition definitions/indexes. New events use schema 2: retain schema 1's `id`,
`source`, `target`, `outcome`, `note`, `created`, and `supersedes` fields; add
`relation`, restricted to `depends-on` or `addresses`. Endpoint objects retain
compact `ref` and automatically resolved full `commit`. Require a nonempty explanation
and a relation-appropriate outcome. Event IDs are not proposition IDs.

Read existing schema-1 events as Depends on only, preserving their bytes and
valid/invalid meanings. Do not migrate or rewrite them. Schema-2 dependency reviews
may supersede schema-1 predecessors in the same stream; Addresses reviews cannot.
Reject unsupported schemas, relation/outcome combinations, and cross-stream predecessors.
Validate the declared relation at the historical source version.

Predecessor links, not timestamps, order reviews. Multiple unsuperseded events in
one stream are a conflict until an explicit review supersedes all observed tips.
Retain predecessors; reject missing predecessors and cycles. Publish atomically
without overwrite using an exclusive cooperating-writer lock. Never automatically
stage, commit, approve, or infer outcomes. Commit additions separately for durability.
Validate unchanged retention across all HEAD ancestors and merge parents; correct
mistakes through new events, not modifications or deletions. Retained full identities
verify reference resolution; abbreviation recovery remains a separate design gap.

### Currency and reporting

Read authored relationships, not a potentially stale generated index. Report Depends
on and Addresses separately, including every edge with active/retired endpoint status.
For either kind, absent review is unassessed, uncommitted endpoint change is pending,
and multiple tips are conflicting. A changed source or target version requires new
review. Thus every new requirement version triggers Addresses reconsideration,
including wording corrections and Unknown resolution. A matching affirmative event
is reviewed; a matching adverse event is invalid or not-appropriate respectively.
Retain earlier bases/outcomes. Reconsideration may confirm an unchanged decision
without editing its definition or clearing other outstanding reviews.

Expose indirect affected paths for Depends on only. Addresses review needs are direct;
do not infer transitive impact or convert them into validity dependencies. Report
removed/retargeted reviewed relationships separately, preserving their typed identity.
Uncommitted review evidence must remain visibly pending, not durable reviewed support.

Keep dependency-only check results explicitly scoped. Do not publish a combined
current-governance clean verdict until the retired-source blocking policy is decided.
Unknown: whether outstanding reviews of retired decisions should block that verdict.
Their reviews must remain visible; do not silently exclude or declare them blocking.


## Implementation boundary

Current commands write schema 2, read schema 1 unchanged, and support Addresses
reviews plus a separate report without a combined clean verdict. Older tools do
not support schema-2 events. See [usage](revision-tooling.md) for invocation,
status vocabulary, durability, and dependency-only check exits.
Git and Python 3.10+ remain required, without a database or additional packages.
Stable-worktree and cooperating-writer limits remain. Discarded ancestry, reviewer
authentication, undeclared relationships, normative-support tracking, and evidence
monitoring remain outside scope. Navigation maintenance is separate.
