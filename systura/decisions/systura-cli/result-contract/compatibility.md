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

The result change does not version inputs. Publication requests remain `version: 1`,
known-conflict files remain `systura-conflicts/1`, and the recovery journal is unchanged.
Saved-preview loading extracts `request` and `token`; it does not validate the outer
`format`. An old wrapper alone therefore does not invalidate a saved request. This
is not permission to accept old read results. Request schema, operation, repository,
capture, proposal, and token checks still apply. Apply reconstructs the proposal
from fresh inputs, not caller-supplied diffs. Tokens bind inputs, not authorization
or reconciliation judgments. See the [command guide](../../systura-decisions-protocol/revision-tooling.md)
and [maintenance guide](../../systura-decisions-protocol/navigation-maintenance.md).

The [task-012 publication plan](../../../../munera/closed/012-systura-material-revision-tooling/plan/publication.md)
records the unchanged request/capture shapes and canonical token encoding. Its old
lock sequence is historical, not current operation policy.

## Current coordination

[CLI-D1](../decisions/archived/CLI-D1-use-one-operation-lock-and-atomic-file-replacement.md)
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
