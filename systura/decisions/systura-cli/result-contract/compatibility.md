# Compatibility and operation boundaries

## Results and source syntax

Results use only `model` at grouping locations: current node/pending record,
find results, node, graph nodes, and retained occurrence metadata. There is no
result alias, negotiation, or old-output mode. The bundled viewer service requires
`systura/2`, a string `model`, and no `entity` key at these locations. Equal dual
keys also fail. Unrelated extra fields retain their existing handling. Literal
content may contain entity terminology. The browser admits only the current result
marker and attaches CLI-error evidence only for that marker. Unversioned transport
failures are separate. Service validation covers its six-read subset, not every CLI
operation. Browser transport represents integers as decimal strings without loss;
the CLI itself emits JSON integers.

Stored indexes remain four-column, headerless `id, model, title, path` TSV files.
Values, directories, IDs, revisions, and relationship pins do not change merely
because result keys changed. Optional authored Model and legacy Entity declarations
remain readable, including in retained sources. Every declaration must match the
path; neither label has precedence. See the exact
[source grammar](../../../../systura-decisions-protocol/definition-fields.md). Subject is separate.

## Retained reads

History and resolve validate current HEAD, staged, and working catalogs before
returning retained occurrences. Pending IDs describe that current context, not
historical edits. Current failures identify the input state; historical failures
identify retained state and the affected commit. Required malformed or unavailable
history fails, rather than returning partial guessed content.

Reachability includes HEAD and retained refs, with all parents. Replacement objects
are ignored; shallow/grafted history is unsupported. Valid unnumbered prehistory is
reported separately, not treated as a numbered occurrence. Resolve selects `ID@N`;
exact selection additionally requires a reachable full commit ID with matching ID
and revision. Same-revision exact states remain distinct. Requested content preserves
original UTF-8 text and provenance; historical catalogs are not rewritten, and old
JSON output is not used as stored history. See the
[historical retrieval rules](../../../../systura-decisions-protocol/versioning.md).

## Decisions storage layouts

Current writes use `systura/decisions/`. The protocol model is
`systura-decisions-protocol`; other model names, logical IDs, pins, command names,
and the `systura/2` result marker are unchanged by the storage move.

Read HEAD, index, working, and retained states from their own validated catalogs.
Legacy `systura/` catalogs remain readable with original indexed paths, model names,
and exact definition content. In particular, a retained protocol occurrence can
still report `model: "systura"`. Do not relabel it with today's model name. An old
HEAD/index and migrated working tree are valid separate inputs; location and model
changes make affected IDs pending even if their material revisions did not change.
Reject two populated Decisions layouts in one state rather than selecting or
merging them. Entities data is outside Decisions catalog discovery. Legacy read
support is not a live legacy write mode or support for old result envelopes.

## Inputs and publication

Ordinary write operations preview by default and publish with explicit `--apply`.
This is a breaking write-interface change within the prototype `systura/2` contract;
read results are unchanged. Removed authoring command names and `--preview FILE`
or `--token` options return structured `usage` errors without writes. Old saved
preview files are inert caller files: the CLI does not load, migrate, or delete them.
Known-conflict files remain `systura-conflicts/1`; the recovery journal is unchanged.
Omitted conflict paths mean no caller-supplied conflict files for this invocation.

Apply computes from current explicit inputs, not saved requests or caller-supplied
diffs. An optional preview does not bind a later write. Changes since preview alone
are not errors; changes during capture or publication still cause refusal. Capture
manifests remain internal. Explicit reconciliation, classification, and revision
inputs remain required where applicable. The caller must review the actual source
and target basis; a successful command does not prove that review or grant permission.
See the [command guide](../../systura-decisions-protocol/revision-tooling.md)
and [maintenance guide](../../systura-decisions-protocol/navigation-maintenance.md).

The [task-012 publication plan](../../../../munera/closed/012-systura-material-revision-tooling/plan/publication.md)
is historical evidence, not the current public input or token contract.

## Current coordination

[CLI-D2](../decisions/CLI-D2-use-optional-preview-and-direct-guarded-apply.md)
selects one exclusive, nonblocking advisory worktree lock for reads, previews,
applies, and recovery. Help and argument parsing need no lock. Busy operations fail
with `writer-busy`; there is no automatic retry. Reads can create the stable lock
file under Git metadata, but do not write model data or stage changes. No lock spans
human review or coordinates editors, Git, or another worktree.

An unfinished journal blocks all operations except recovery. Publication uses
same-directory temporary files and atomic file replacement, with guarded multi-file
recovery. There is no globally atomic multi-file transaction or power-loss guarantee.
Exact-input rechecks remain. No operation automatically stages, commits, approves,
or changes relationship pins during a read.
