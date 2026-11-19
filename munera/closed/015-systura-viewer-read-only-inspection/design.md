# Systura viewer read-only inspection

## Intent

Complete the read-only part of the Systura viewer. A developer must be able to
find propositions by facet, inspect consistency findings, and examine the evidence
for one reviewable link in the browser. The developer must not need to run CLI
commands or read JSON for these tasks. Success means that every read-only viewer
obligation in scope works against real CLI reads, and the viewer makes no judgment.
The viewer stays a prototype. Review judgments and pin writes stay deferred.

## Problem

Task 014 delivers a skeleton: search, literal detail, relationship traversal, and
manual refresh, through `graph` and `node` in working state only. The central
product purpose is not supported yet. A developer cannot see which links are stale,
pending, or unassessed. A developer cannot compare a retained pinned basis with the
current target. To do this now, the developer runs `status`, `resolve`, and `history`
by hand and reads JSON.

The underlying issue is evidence from separate reads. Each CLI call is a separate
observation. A commit between two reads can make their values disagree. The viewer
must show this disagreement. It must not merge values from different reads into one
apparent fact, and it must not convert mechanical findings into a verdict.

## Context

Enclosing purposes and qualities from the
[viewer model](../../../systura/decisions/systura-viewer/INDEX.md):

1. VIEW-R1: explore a model, its links, and its consistency findings.
2. VIEW-R2/R3: facet filters, counts, overview, relationship semantics.
3. VIEW-R4: committed or working state, pending state, per-read provenance,
   revision agreement of review evidence.
4. VIEW-R5/R10: structural findings separate from freshness; traceable,
   prioritized summaries; no approval verdict.
5. VIEW-R6: link evidence with retained basis, current target, and occurrence choice.
6. VIEW-R9/R11/R12: semantic representation, basic accessibility, explicit states.
7. VIEW-R13–R20: local safety, prototype maturity, public CLI reads, repository
   authority, external edits, compatibility, offline operation.
8. VIEW-D4–D10 and VIEW-D12: current stack, transport, lifecycle, CLI invocation,
   direct semantic inputs, literal text, HTTP boundary, browser baseline.

Coverage is partial. VIEW-R7/R8 and the write parts of VIEW-R1/R12/R13/R18 are
not addressed. The [CLI contract](../../../systura/decisions/systura-decisions-protocol/revision-tooling.md)
supplies all reads.

**Base:** task 014 is closed. This task extends the task-014 code and tests in
their current state. It keeps all task-014 behavior unless this design
changes it explicitly.

## Minimum concepts

- **Observation:** one CLI read result with its repository, HEAD, state, scope,
  and load time. Every displayed model value comes from exactly one observation.
- **State selection:** `working` (default) or `head`, for model reads.
- **Facet filter:** entity, type, lifecycle, and search, applied to the list.
- **Finding:** one item of a finding stream. The structural stream comes from
  `validate`. The freshness stream comes from `status --all`. The streams stay separate.
- **Edge key:** source ID, kind, and target ID. It identifies a relationship in
  every read and representation.
- **Link evidence:** the set of reads for one reviewable edge key, with an
  agreement check over their shared values.
- **Occurrence:** one retained exact state of `ID@N`, with its commit provenance.
- **Representation:** the rendering of a proposition, relationship, finding, or
  occurrence for one intent: `overview`, `list-item`, `detail`, or `review`.

## Ownership and invariants

The CLI owns model interpretation, freshness status, and history. The repository and
Git are authoritative. The service owns the fixed read allowlist, input validation,
serialized execution, and startup configuration. Serialized execution runs one read
at a time, so viewer reads do not contend for the CLI lock. The service has no read
queue, send order, or drop rule. The browser owns read scheduling: the read queue,
its send order and drop rule, and the region generation counters (see
[execution and ordering](design/read-boundary.md#execution-and-ordering) and
[refresh regions](design/read-boundary.md#refresh-regions)). Apart from this, the
browser owns only disposable state: state selection, filters, selection, Back
history, open evidence, and occurrence choice.

1. The viewer reads model data only through the public CLI reads in the
   [read boundary](design/read-boundary.md). It does not parse model files or indexes.
2. A displayed field has one source observation. Comparisons between observations
   are displayed as comparisons, with each value and its source.
3. The viewer makes no approval, satisfaction, eligibility, or transitive verdict.
   It shows CLI statuses and reasons as supplied.
4. No route or allowlisted operation can write. No confirmation control exists.
5. All definition content, current or historical, is literal text (VIEW-D9).
6. Proposition ID and edge key do not change between representations.

## Selected design

These documents are part of this design:

- [Read boundary](design/read-boundary.md): allowed CLI reads, startup options,
  validation, ordering, and refresh.
- [Exploration and findings](design/exploration-and-findings.md): state selection,
  filters, overview, relationships, findings, detail freshness, and history.
- [Link evidence](design/link-evidence.md): opening, Close and focus, evidence
  reads, agreement check, occurrence choice, and comparison layout.
- [Semantic presentation](design/semantic-presentation.md): vocabulary, regions,
  precedence, fallback, priority, and styling hooks.
- [Acceptance](design/acceptance.md): the criteria that define done.

[Project decisions](project-decisions.md) list the product choices for Systura
handoff. [Task decisions](task-decisions.md) list scope and verification choices.

## Out of scope and adjacent work

- Review judgments, “No source change needed”, pin writes, write tokens, and
  publication binding (VIEW-R7/R8, VIEW-D2/D3). These form the write task.
- Authoring of unresolved/adverse review prose. Existing prose is read as definition text.
- Whole-model spatial graph layout. This task provides a model summary and a
  selected-proposition neighborhood diagram only.
- Computed paths, computed text diffs, Markdown rendering, imported snapshots,
  automatic watching, saved preferences, and performance targets.
- CLI changes. For example, `status --all` fails as a whole on one
  `revision-unavailable` or `known-conflict` edge. Per-edge reporting is a possible
  CLI task, not part of this task.
- Other browsers, spoken screen-reader checks, and browser-wide network silence.

## Acceptance

[Acceptance criteria](design/acceptance.md) are part of this design. In summary:
real CLI, process, HTTP, and browser evidence covers state and provenance, filters
and overview, relationship labels, findings, detail freshness and history, link
evidence, semantic presentation, failures and ordering, safety, basic accessibility,
preservation and offline operation, and the Systura handoff. No confirmation
control or write route exists. This task does not establish full viewer
conformance, approval, or production readiness.
