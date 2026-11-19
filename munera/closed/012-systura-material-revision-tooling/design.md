# Implement Systura material-revision and pinned-link tooling

## Intent

The stored models now use material revision numbers and pinned relationships, but
Python tooling still treats versions as commit identities and reviews as event streams.
Readers and authors need correct retrieval, direct freshness diagnostics, and safe
explicit edits without fabricated approvals, unnecessary cascades, or lost history.
Success is usable tooling for the current protocol, not compatibility with the retired
SHA/event interface or proof that recorded judgments are true.

## Governing context and ownership

Product scope comes from [CLI-R8–CLI-R15](../../../systura/decisions/systura-cli/INDEX.md),
committed at `70ca6a6`; [allocation map](product-allocation.md) records task coverage.
General constraints are D21–D24@1 and D31@1 (Refines). The independent
[protocol](../../../systura-decisions-protocol.md) specifies operation rules. Reconcile discrepancies
explicitly; neither representation supplies missing meaning to the other.

Task-owned records under `systura/task-012-material-revision-tooling/` refine product
requirements rather than replace them. R19, R24 and R25 advance to revision 2 for added
obligations; trace-only changes retain revisions. R26/R27 and D32 start at revision 1.
Dependencies on unchanged committed choices are pinned after inspection; Addresses
bases remain unassessed, not automatically approved by this reconciliation. Task closure
does not retire propositions. No historical task-010 scope is rewritten.

## Task requirements

- [R19 — Parse Numbered Definitions and Pinned Relationships](../../../systura/decisions/task-012-material-revision-tooling/requirements/R19-parse-numbered-definitions-and-pinned-relationships.md)
- [R20 — Retrieve Material Revisions and Exact Historical Occurrences](../../../systura/decisions/task-012-material-revision-tooling/requirements/R20-retrieve-material-revisions-and-exact-historical-occurrences.md)
- [R21 — Report Direct Pin Freshness Without Approval](../../../systura/decisions/task-012-material-revision-tooling/requirements/R21-report-direct-pin-freshness-without-approval.md)
- [R22 — Record Explicit Revision and Pin Judgments Safely](../../../systura/decisions/task-012-material-revision-tooling/requirements/R22-record-explicit-revision-and-pin-judgments-safely.md)
- [R23 — Preserve Pins Through Navigation and Lifecycle Maintenance](../../../systura/decisions/task-012-material-revision-tooling/requirements/R23-preserve-pins-through-navigation-and-lifecycle-maintenance.md)
- [R24 — Replace SHA and Event Interfaces Without Compatibility Layers](../../../systura/decisions/task-012-material-revision-tooling/requirements/R24-replace-sha-and-event-interfaces-without-compatibility-layers.md)
- [R25 — Demonstrate Protocol Conformance With Real Git Fixtures](../../../systura/decisions/task-012-material-revision-tooling/requirements/R25-demonstrate-protocol-conformance-with-real-git-fixtures.md)

- [R26 — Provide Targeted Catalog Discovery](../../../systura/decisions/task-012-material-revision-tooling/requirements/R26-provide-targeted-catalog-discovery.md)
- [R27 — Export the Complete Proposition Graph as Data](../../../systura/decisions/task-012-material-revision-tooling/requirements/R27-export-the-complete-proposition-graph-as-data.md)

## Implementation decisions

- [D25 — Share One Numbered Catalog and Typed Link Model](../../../systura/decisions/task-012-material-revision-tooling/decisions/D25-share-one-numbered-catalog-and-typed-link-model.md)
- [D26 — Index Retained Numbered Occurrences Per Invocation](../../../systura/decisions/task-012-material-revision-tooling/decisions/D26-index-retained-numbered-occurrences-per-invocation.md)
- [D27 — Expose Freshness Queries and Explicit Authoring Commands](../../../systura/decisions/task-012-material-revision-tooling/decisions/D27-expose-freshness-queries-and-explicit-authoring-commands.md)
- [D28 — Share Guarded Publication Across All Record Writers](../../../systura/decisions/task-012-material-revision-tooling/decisions/D28-share-guarded-publication-across-all-record-writers.md)
- [D29 — Keep Semantic Review Separate From Mechanical Freshness](../../../systura/decisions/task-012-material-revision-tooling/decisions/D29-keep-semantic-review-separate-from-mechanical-freshness.md)
- [D30 — Verify With Real Git and Fault-oriented Acceptance Cases](../../../systura/decisions/task-012-material-revision-tooling/decisions/D30-verify-with-real-git-and-fault-oriented-acceptance-cases.md)

- [D32 — Project Discovery and Graph Data from Captured Catalogs](../../../systura/decisions/task-012-material-revision-tooling/decisions/D32-project-discovery-and-graph-data-from-captured-catalogs.md)

These choices select a shared catalog/edge representation, per-operation retained-Git
occurrence index, breaking query/authoring commands, one guarded publication mechanism,
explicit external semantic judgment, and real-Git acceptance. No authoritative graph,
persistent revision store, event-schema adapter, or semantic classifier is introduced.

## Scope and architecture

The existing Python modules under `scripts/systura_*.py` own relationship parsing,
Git catalogs/version lookup, old assessment persistence/reports, command dispatch,
navigation, and recoverable maintenance. Existing suites under `tests/test_systura_*.py`
cover these boundaries. Implement the task through those responsibilities; planning
may choose module organization, not duplicate authority or retain obsolete semantics.

- Read current markers and exact staged/worktree state; resolve numbered revisions
  to retained occurrences and optional full-commit selectors; expose history by ID.
- Parse pins and validate requirement-only acyclic Refines edges; keep TSV logical triples. Missing pins are explicit
  diagnostics; malformed references and unavailable bases fail closed.
- Add exact-ID/title discovery, selected content/adjacency, and complete JSON graph
  export from coherent HEAD or explicit working snapshots, including isolated/retired
  nodes and authored pins/Refines. No consumer-side Markdown parsing or internal imports.
- Report direct fresh/stale/unassessed/pending edges without approval or automatic
  transitive staleness. Do not infer source review from matching target numbers.
- Prepare/record reviewed materiality and pin edits with preview-bound apply, captured
  inputs, common serialization, and recoverable publication. New definitions, pending
  source edits, lifecycle advancement, and guarded recovery are in scope.
- Preserve pins during title/path repair and reindex. Remove the live event-ledger
  dependency and obsolete command paths; historical JSON remains untouched.
- Update command help, usage, tests, README, and selected-design implementation status
  after verification. Protocol clarifications require explicit independent reconciliation.

Source materiality, replacement selection, adverse prose, and outgoing review are
human/agent judgments. Tools validate syntax, provenance, exact inputs, and allowed
operations. No read stages/commits/writes; no writer automatically stages or commits.
A pin update is pending until committed. Same-number exact differences are permitted;
known material conflicts block affected operations without claiming automated discovery.

## Acceptance and evidence

Every R19–R27 criterion needs a named test or bounded manual check in a completed
acceptance matrix. [Acceptance scenarios](acceptance-design.md) organize required
coverage without claiming results. Use real temporary repositories and filesystem/CLI
checks; retain applicable safety regressions and replace obsolete semantic assertions.
Include pre-numbering ancestry and numbered corruption, retained refs, merge/rebase/
squash, lifecycle, staged changes, stale preview input, concurrent writers, and recovery.

Read-only verification on the actual adopted repository must handle all indexed entities
and unresolved pins without bulk approval. Original adoption had 63 definitions,
90 pins, and 22 unassessed edges; task records add to these counts. Derive expectations
from the recorded fixture/snapshot, not permanent magic totals. Record exact commands,
complete results, limitations, and remaining nonconformance. Structural checks and
freshness never establish semantic truth, requirement satisfaction, or governance.

## Non-goals

No backward compatibility, general migration framework, re-numbering historical states,
assessment-data deletion, automatic live reviews, semantic replacement of existing
choices, independent KAOS reconciliation, external services, database, general Markdown
parser, authentication, automatic evidence monitoring, inferred relationships, optional
transitive-path report, viewer, filtered/historical graph export, live subscriptions,
write-back API, or combined retired-source governance policy. The 22 existing
unresolved/adverse relationships are not to be cleared as implementation work.

## Risks and readiness

Primary risks are treating non-material bytes as conflicts, mistaking unnumbered
prehistory for corrupt numbered history, accepting stale review inputs, and navigation
silently advancing pins. D25–D30 and D32 address these boundaries without claiming zero risk.
History enumeration may be costly; no unsupported performance target is selected.

Implementation and the recorded R1–R33 follow-ups are complete. Human acceptance
remains pending. The remaining work is the bounded review and acceptance process in
[acceptance review](acceptance-review.md), not another unrestricted implementation
review. Existing requirements remain in force; this process does not waive them.
Any narrower Markdown contract or other governing change needs explicit reconciliation.
