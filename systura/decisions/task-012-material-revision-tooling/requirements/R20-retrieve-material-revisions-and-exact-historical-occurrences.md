# R20 Retrieve Material Revisions and Exact Historical Occurrences

Revision: 1

## Subject

Current revision identity and retained Git occurrence retrieval.

## Required outcome or constraint

Read current revision from the committed definition, never first-parent change commits
or maximum historical number. Resolve ID@N to all retained occurrences with provenance,
metadata, and optional content; permit non-material exact-state differences within N.
Exact full-commit selection must match ID/N and derive paths from historical indexes.
History(ID) exposes exact states and pins, not assessment-event streams. Numbered
identity survives ancestry-only rewriting while exact provenance remains contingent
on retention. Pre-numbering history is not retroactively assigned revision numbers.
Validate relevant history; reject shallow/grafted, missing, inconsistent, or unavailable
bases, ignore replacement objects, and never silently choose HEAD or an arbitrary file.

## Rationale/source

Its retained-Git occurrence rules specialize CLI historical retrieval.

Task 012 implements the material-revision/pinned-link protocol selected by D21–D24.
This is a task-owned implementation obligation, not a new general protocol rule.
The cited committed decision bases were inspected for this allocation; the task
record is implementation design, not conformance evidence. Changed records remain
pending until committed; product traceability does not imply parent satisfaction.

## Satisfaction criterion

- Return both exact states when a basis-only edit retains a revision; exact commit
  selection returns the selected state's historical path/content, including after moves.
- Rebase, merge, and cherry-pick an unchanged numbered revision without identity churn.
- Select current revision from the definition even with a higher allocation on another ref.
- Traverse the real pre-numbering ancestry without converting SHA refs to numbered ones;
  malformed numbered catalogs must not be skipped as supposedly old format.
- Retrieve a retained intermediate occurrence after squash via a retained ref; fail when
  its only state is lost. Distinguish absent ID/revision, exact-commit mismatch, and
  unknown logical ID; reject shallow history and synthetic replacement provenance.

## Relationships

- Depends on: [D21@1 — Use Per-proposition Revision Numbers](../../systura-decisions-protocol/decisions/D21-use-per-proposition-revision-numbers.md)
- Refines: [CLI-R9 — Retrieve Revision History Without Guessing Exact Content](../../systura-cli/requirements/CLI-R9-retrieve-revision-history-without-guessing-exact-content.md)
