# D16 Provide Relation-aware Review Tooling

Revision: 1

## Subject

Git-backed version resolution and durable, relation-specific review of Depends on
and Addresses assertions.

## Alternatives

- Keep dependency-only tooling and review Addresses informally.
- Build a separate reconsideration ledger with independent persistence rules.
- Extend one immutable-event mechanism with relation-specific identities and judgments.

## Chosen alternative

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

## Rationale

R10 requires reconsideration without additional Depends on assertions. Reusing durable
storage avoids parallel ledgers; relation-specific streams prevent compatibility
judgments from being mistaken for requirement appropriateness. Reviewing either
changed endpoint prevents a judgment about yesterday's decision from approving today's.
D12's material-scope replacement rule requires this successor rather than silently
expanding D13. Existing history remains interpretable without rewriting evidence.

## Consequences

Git and Python 3.10+ remain required; no database or new packages. Stable-worktree and
cooperating-writer limits remain: locks do not control arbitrary editors/Git commands;
inspect interrupted locks. Discarded ancestry, reviewer authentication, undeclared
relationships, normative-support tracking, and evidence monitoring remain outside scope.
D14 separately supplies bounded navigation maintenance. Conservative version checks
can increase review work; no measured maintenance saving is claimed.

Task 010 implements schema-2 writing/loading with schema-1 read compatibility,
Addresses reviews, and separate reports, verified with real-Git acceptance fixtures.
Dependency check remains scoped; no combined governance verdict is implemented.
Commands, durability limits, and exit status are documented in [usage](../../revision-tooling.md).

## Baseline review status

Initial numbered baseline, not historical renumbering. Links are unassessed without
pins pending committed targets. See [review findings](../../../baseline-adoption/INDEX.md).
No approval or current support is inferred, including for archived assertions.

## Relationships

- Replaces: [D13 — Provide Git-backed Assessment Tooling](D13-provide-git-backed-assessment-tooling.md)
- Addresses: [R6 — Detect Outdated Information](../../requirements/R6-detect-outdated-information.md)
- Addresses: [R7 — Minimize Mechanical Maintenance](../../requirements/R7-minimize-mechanical-maintenance.md)
- Addresses: [R8 — Keep References Compact](../../requirements/R8-keep-references-compact.md)
- Addresses: [R10 — Identify Decisions Needing Reconsideration](../../requirements/R10-identify-decisions-needing-reconsideration.md)
- Depends on: [D12 — Use Compact Git Version References](D12-use-compact-git-version-references.md)
- Depends on: [D10 — Maintain Document Authority](../D10-maintain-document-authority.md)
- Affects: [Q1 — LLM Context Usage](../../qualities/Q1-llm-context-usage.md)
- Affects: [Q2 — Maintenance Cost](../../qualities/Q2-maintenance-cost.md)
