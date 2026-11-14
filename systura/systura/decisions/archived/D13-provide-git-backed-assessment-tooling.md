# D13 Provide Git-backed Assessment Tooling

Revision: 1

Retired: replaced by [D16](D16-provide-relation-aware-review-tooling.md).
This records the historical dependency-only design. D16 selects the relation-aware
successor implemented by task 010; existing schema-1 evidence remains unchanged.

## Subject

Operational resolution of proposition versions and durable dependency assessment.

## Alternatives

- Continue manual Git lookup and unstandardized review notes.
- Adopt the prototype's sequential snapshot ledger.
- Resolve Git versions directly and store separate immutable assessment events.

## Chosen alternative

Provide Python-standard-library commands for current-version lookup, historical
resolution, assessment recording/history, and currency checking. Retain document
authority and D12's compact Git references. Derive historical paths from committed
indexes; validate identities, locations, and commit-object uniqueness. Reject shallow
history and unavailable or inconsistent historical records, not infer missing states.

Define current version provenance as the latest proposition-state transition along
first-parent history. State includes definition content and indexed identity, path,
type, entity, and active/retired location. A merge differing from its first parent
creates a version even when it imports existing branch content. An explicit reference
may identify a version on another retained branch, but assessments require current
HEAD endpoint versions. Unrelated commits do not create versions. Compare working
and staged state with HEAD; pending endpoint edits cannot receive current assessments.

Store authored review outcomes as immutable version-1 JSON events at
`systura/assessments/<event-id>.json`, outside proposition definitions and indexes.
Each event contains source/target compact references plus automatically retained full
commit identities, valid/invalid outcome, explanation, timestamp, and superseded
event IDs. Full identities are internal verification evidence, not author-entered
path/title duplication. The assessment event ID is not a proposition ID.

Explicit predecessor links order reassessments, not wall-clock timestamps. Multiple
unsuperseded events for one dependency are a conflict until a new explicit assessment
supersedes all observed tips. Keep prior events. Publish atomically without overwrite,
using an exclusive cooperating-writer lock; never automatically commit or approve.
Commit assessment additions separately to make them durable. Validate event retention across all HEAD ancestors and merge parents. Treat
modified/deleted committed events as errors; fix mistakes with new events instead of rewriting history.

Check authored Depends on edges, not a potentially stale generated index. Report
unassessed, pending, changed-basis, invalid, conflicting, or reviewed states, plus
endpoint lifecycle status and indirect affected paths. Report removed/retargeted
assessed edges separately. A reviewed edge is not proof of semantic truth or chain
validity; outstanding upstream reviews remain visible downstream. Uncommitted
assessment evidence prevents a clean durable-check result.

## Rationale

The user requested closure of the revision/assessment tooling gap. Git already retains
versions; separate evidence avoids review-only proposition revisions. Immutable events
allow ordinary Git merging without silently choosing a winner between concurrent
assessments. This operationalizes D12 rather than adopting the prototype ledger.

## Consequences

Commands require Git and Python 3.10+. No database, dependency packages, automatic
commits, reviewer authentication, or general Markdown evidence inference is introduced.
Commands read historical indexes and definitions; performance depends on repository
history. First-parent provenance is explicit and conservative around merges.

Working-tree structural errors fail closed. The lock coordinates these commands, not
external editors or Git operations; use a stable worktree. Interrupted writers can
leave a lock requiring inspection. History rewrites that discard ancestors, undeclared dependencies, and changes to external supporting files are not
solved by this tool. Navigation-link maintenance remains manual. R6/R7/R8 satisfaction
is limited to recorded dependency/version behavior, not universal correctness or
measured maintenance savings. See [tooling usage](../../revision-tooling.md).

## Baseline review status

Initial numbered baseline, not historical renumbering. Links are unassessed without
pins pending committed targets. See [review findings](../../../baseline-adoption/INDEX.md).
No approval or current support is inferred, including for archived assertions.

## Relationships

- Addresses: [R6 — Detect Outdated Information](../../requirements/R6-detect-outdated-information.md)
- Addresses: [R7 — Minimize Mechanical Maintenance](../../requirements/R7-minimize-mechanical-maintenance.md)
- Addresses: [R8 — Keep References Compact](../../requirements/R8-keep-references-compact.md)
- Depends on: [D12 — Use Compact Git Version References](D12-use-compact-git-version-references.md)
- Depends on: [D10 — Maintain Document Authority](../D10-maintain-document-authority.md)
- Affects: [Q1 — LLM Context Usage](../../qualities/Q1-llm-context-usage.md)
- Affects: [Q2 — Maintenance Cost](../../qualities/Q2-maintenance-cost.md)
