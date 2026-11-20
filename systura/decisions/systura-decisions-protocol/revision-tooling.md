# Revision and pinned-link commands

[Current CLI result contract](../systura-cli/result-contract.md) documents the versioned envelope and operation payloads.

## Implementation boundary

These commands implement
[D21 material revisions](decisions/D21-use-per-proposition-revision-numbers.md),
[D22 local review](decisions/D22-use-revision-pinned-links-for-local-review.md) and
[D24 target pins](decisions/D24-pin-reviewable-relationship-target-revisions.md).
They replace D12/D16 commands without compatibility aliases. Former `assess`, event `check`, `report`, argument-less `history`
and SHA references are rejected as usage errors. Historical
`systura/assessments/*.json` files are preserved byte-for-byte as evidence, now under
`systura/decisions/assessments/`, but are never read or written by these commands.
Retained numbered catalogs remain readable at legacy paths.

Use Python 3.10+ and Git. Use `scripts/systura.py decisions GROUP OPERATION`, where
GROUP is `review`, `maintain`, or `relationships`. Global options precede `decisions`:
`--root /absolute/worktree` (must be the worktree top level; default cwd) and repeatable
`--known-conflict FILE`. Invocations print one JSON object on stdout; success,
including outstanding freshness, exits **0**; every tool-produced error exits **2**.
`--help` prints usage. No command stages or commits. Only the explicit apply commands
below write files.

Optional preview, explicit apply, and no staging/commit remain CLI policy under the
[authorization boundary](../../../systura-decisions-protocol.md#authorization-policy).
Caller permissions and explicit semantic judgments still apply.

The Python tools accept positive decimal revisions with no leading zeroes and
at most 100 digits. This implementation limit applies to markers, relationship
pins, selectors, CLI revision options and conflict entries.
It keeps decimal conversion and JSON output independent of Python's configurable
conversion limit. Larger values return structured errors without changing the
value or repository. Allocation beyond the limit fails before publication.

See [storage layout](storage-layout.md) for canonical writes, retained legacy reads,
and pending-state comparison across the migration.

## Operation coordination

All repository reads, previews, applies, and recovery acquire one exclusive advisory
lock at `git rev-parse --git-path systura-maintenance.lock`. It is independent of the
model and journal; never delete or replace the lock file. Contention returns
`writer-busy` (exit 2), even when the holder is a reader. Help and argument parsing
need no lock. Reads may create this Git-metadata lock file but do not modify model
files or the Git index. The lock is released after each invocation, including errors
or process exit; no human review session holds it.

An unfinished journal blocks all model operations except recovery. Same-directory
temporary files and atomic replacement prevent partial destination-file contents;
recoverable journaling handles multi-file updates. See
[publication and recovery](navigation-maintenance.md#safe-apply-and-recovery).
Avoid conflicting editor or Git activity during operations. Locks coordinate only
cooperating tools in one worktree, not arbitrary external writes or other worktrees.
These are CLI choices, not protocol concurrency requirements.

## Read revisions and history

```sh
python3 scripts/systura.py decisions review current R6 [--state head|working]
python3 scripts/systura.py decisions review resolve R6@2 [--commit FULL_SHA] [--content]
python3 scripts/systura.py decisions review history R6 [--content]
```

Each definition carries exactly one canonical revision marker. `current` reports the
selected revision, lifecycle and path, the committed reference, and `pending` when
staged or worktree state differs from HEAD. New propositions have no committed reference.
`resolve ID@N` returns every retained exact state recorded at revision N; same-number
byte differences are allowed and are not inferred conflicts. `--commit` selects one
occurrence by full object ID. `history` lists every retained numbered occurrence,
including exact pins. Retained history is HEAD plus refs, following all parents.
Replacement objects are ignored. Shallow or grafted history fails closed. Unnumbered
history before numbering adoption is prehistory, not corruption.

## Direct freshness

```sh
python3 scripts/systura.py decisions review status R10 [--state head|working]
python3 scripts/systura.py decisions review status --all
```

Status reads authored Depends on and Addresses edges, not the relationship index. It
reports each direct edge as `pending`, `unassessed` (no pin), `stale` (pin differs from committed target
revision) or `fresh`. Edge errors come first. Freshness is mechanical; it is never
approval. It does not cascade transitively and does not infer source review from
matching numbers. Adverse prose remains visible and is never cleared.

## Discovery and graph data

```sh
python3 scripts/systura.py decisions review find 'title text' [--id] [--state head|working]
python3 scripts/systura.py decisions review node R6 [--content] [--state head|working]
python3 scripts/systura.py decisions review graph [--state head|working]
python3 scripts/systura.py decisions review validate [--state head|working]
```

These read a coherent HEAD (default) or captured working snapshot and fail with
`capture-race` if inputs change during capture. `graph` exports all nodes, including
isolated and retired nodes, and all authored edges with pins and Refines. It has no
filters and no freshness data. Consumers should read JSON, not parse Markdown or
import modules.

## Explicit authoring

Ordinary write commands preview by default. Add `--apply` to compute, validate, and
publish against current inputs in one invocation. A prior preview is optional:

```sh
# Optional inspection; does not bind the later write.
python3 scripts/systura.py decisions review pin D5 depends-on D1 --revision 1 \
  --affirm-reconciled --source-classification non-material
# Explicit publication; no saved response or token is needed.
python3 scripts/systura.py decisions review pin D5 depends-on D1 --revision 1 \
  --affirm-reconciled --source-classification non-material --apply
```

- `pin SRC KIND TARGET --revision N --affirm-reconciled
  --source-classification non-material|prepared-material|new [--prepared-revision N]
  [--apply]`: KIND is `depends-on` or `addresses`. The caller states the source
  classification and reconciliation. The tool checks syntax, provenance and the
  allowed operation, not whether the semantic review occurred.
- `revision ID (--material --reason continuing-requirement|complete-unknown |
  --non-material) [--prepared-revision N] [--apply]`.
- `init-marker ID --path PATH [--apply]`: bounded revision-1 initialization of a
  new definition, its index row and relationship rows.

A later apply uses current inputs, including changes made after an optional preview.
The caller must review the actual source and target basis. For a pending source,
`--affirm-reconciled` concerns the exact proposed source state used by the invocation.
The CLI does not authenticate review or grant permission to write.

Within each invocation, publication rechecks captured inputs under the shared lock
and journal. Execution-time changes or matching known conflicts refuse the write.
Complete catalog validation, allocation rules, atomic replacement, and guarded
recovery remain in force. Writes remain pending; no command stages or commits.
Mechanical operations preserve pins and do not establish relationship review.

The former `preview-pin`, `apply-pin`, `preview-revision`, and `apply-revision`
commands, `preview-init-marker`, and all `--preview`/`--token` options are rejected
with structured usage errors and no model writes. Old saved files are inert caller
files; the CLI does not read, migrate, or delete them. Results identify preview or
write mode and include changed paths and diffs, but no public request or token.
This is a breaking write-interface change; read contracts are unchanged.

Known conflicts are caller assertions:

```json
{"format":"systura-conflicts/1","conflicts":[{"id":"R6","revision":2,"note":"why"}]}
```

Every command, including `recover --apply`, validates the files (`invalid-conflict`).
Matching `ID@N` identities block affected reads and writes with `known-conflict`;
`find`/`node`/`graph`/`validate`, build and recovery do not resolve identities.
Tools never discover semantic conflicts.

## Related capability groups

`systura.py decisions relationships check [--state head|working]` requires the logical
three-column relationship TSV to match exactly; it reports `validate`'s counts plus
`index_matches: true` and rechecks its capture like other reads. `build` previews regeneration, and
`build --apply` publishes regeneration from current inputs. For pin-preserving title/path
changes, retire/restore lifecycle allocation, reindex and `recover --apply`, see
[navigation maintenance](navigation-maintenance.md) and `systura.py decisions maintain --help`.

## Limits

No reviewer authentication, semantic approval, inferred relationships, replacement
selection, transitive-path report, evidence monitoring or retired-source governance
policy is supplied. Cooperating writers serialize; arbitrary editors and Git commands
do not. Capture rechecks are not a global filesystem transaction.
[Attachment-only changes](attachments.md) do not revise propositions. Tests establish
bounded behavior, not semantic truth or requirement satisfaction.
