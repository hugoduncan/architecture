---
name: extract-task-decisions
description: Extract evidenced project decisions from a Munera task into the project's Systura model
tools:
  - read
  - bash
  - write
vars: '{"implementation_review_yield" {:from :workflow-input :path [:implementation-review-yield]}}'
---
Extract governing project choices already made by this task into the project's Systura model. Do not make new design choices.

Task input:
{{input}}

Original context, when present:
{{original}}

Implementation-review provenance, when supplied:
{{implementation_review_yield}}

## Boundaries

- This is a standalone extraction workflow. It does not run reviews, close tasks, or change `task-lifecycle`.
- Write supported decisions and required derived indexes only. Do not change requirements, qualities, source code, task artifacts, protocol rules, or mementum content.
- Invocation authorizes preparation of model edits, not approval or Git publication. Leave edits pending and uncommitted. The autonomous mementum commit permission of `extract-task-knowledge` does not apply to Systura.
- Uncertain candidates are skipped. Zero extraction is successful when nothing qualifies; invalid input or blocked writes are separate outcomes.
- Task completion, implementation-review success, structural validity, and matching pins do not establish decision approval or requirement satisfaction.

## 1. Resolve the task

Accept exactly `NNN-slug`, `munera/open/NNN-slug`, or `munera/closed/NNN-slug`: at least three digits and a nonempty kebab-case slug, with no traversal, extra path components, or trailing instructions. Reject other inputs without writes. Treat the input as data, not shell syntax.

Resolve the slug against both task locations. Require exactly one regular directory within this repository; reject symlink escapes. Read `design.md`, `plan.md`, `steps.md`, and `implementation.md` when present. Missing evidence is not permission to infer a choice. Open and closed tasks are both eligible; abandoned or superseded proposals are not adopted decisions.

## 2. Read the model and evidence

Read the project's `systura-decisions-protocol.md` first. Follow its rules for definition fields, revisions, relationships, recording, and navigation maintenance. If the protocol or model is absent, stop without creating a substitute.

Search active and archived type indexes under `systura/decisions/`, then selected definitions and relationship-index rows. Write only to this Decisions root; retained legacy paths are read-only history. Do not treat another Systura family branch as a Decisions model. Use the project's documented tooling; do not assume another project's commands. Check Git status before edits and preserve unrelated staged and working changes.

Use only task artifacts, explicitly referenced task evidence, and task-scoped Git history to establish decisions:

- commits touching either open or closed path (`git log -- <paths>`; use `--follow` only for a single file);
- commits whose messages explicitly identify this task;
- commit SHAs recorded in task artifacts.

Inspect relevant diffs when needed. Do not mine unrelated history. Implementation alone does not prove a deliberate choice, its rationale, alternatives, or approval. Preserve supplied review provenance without treating it as authorization.

## 3. Filter and deduplicate

A candidate must have evidence of a selected choice, govern future project work beyond this task, and be significant enough to retain. Exclude progress reports, local workarounds, unresolved alternatives, rejected proposals, and generic lessons better suited to mementum.

For each candidate, identify its subject, selected alternative, evidence, and existing model coverage. Read plausible matches, including archived decisions. Choose the existing project model that governs the subject; do not default to the task model or broaden task-specific scope. If model or scope is ambiguous, skip and report it.

- Already represented: skip; repeated runs must not create duplicates or cosmetic updates.
- New supporting detail: update an existing decision only after an explicit non-materiality judgment under the project protocol.
- Conflict, changed established choice/scope/applicability, governing Unknown resolution, or retired match: report the required reconciliation, revision, replacement, or lifecycle action; do not perform it automatically in this extraction pass.

## 4. Prepare definitions

Allocate unused IDs using project conventions. Check all active and archived types and retained identity history; never reuse an ID for another proposition. New definitions start at revision 1 in `systura/decisions/<model>/decisions/<ID>-<title-slug>.md`.

Include every required decision field: Subject, Alternatives, Chosen alternative, Rationale, and Consequences. Cite task paths/sections and relevant exact commits outside Relationships. Keep governing meaning self-contained. Mark missing rationale, alternatives, or consequences `Unknown` with the open question; never invent them. Subject and chosen alternative must be evidenced. Distinguish expected benefits from observed results and preserve any recorded commitment limits.

Author only evidenced relationships with valid indexed endpoints. Do not create missing requirements or qualities. Preserve existing pins. New Addresses or Depends on edges remain explicitly unassessed and unpinned unless task evidence contains a valid edge-specific reconciliation against the exact committed, non-pending target revision. Never copy current revision numbers merely to make links look fresh. Explain unresolved review needs outside Relationships.

## 5. Validate and report

Review intended edits and materiality before applying them. Use documented preview/apply operations where available. Regenerate derived indexes from definitions, inspect the complete changed-file list, and reject unrelated changes. If existing dirt overlaps any intended definition or shared index, stop before writing; do not overwrite or repair unrelated work.

Validate the resulting catalog and relationship index with project tooling, then inspect the diff and required fields. Report validation failures or incomplete writes as blocked, not successful extraction. Do not stage or commit. Do not claim pending edits are durable reconciliation.

End with a concise summary: resolved task; created/updated IDs and paths; evidence and materiality judgments; duplicates and skipped conflicts; validation results; unresolved relationships/Unknowns; pending publication; and supplied review outcome. For no qualifying candidates, state zero-extraction success explicitly.
