# CLI-R17 Coordinate Local Repository Operations

Revision: 1

## Subject

Coordination and interruption safety of CLI operations on one working repository.

## Required outcome or constraint

Permit only one cooperating CLI repository operation at a time, including reads,
previews, applies, and recovery. Protect model capture through completion of the
operation and its result construction, not the human review interval between
invocations. Report contention explicitly; do not silently mix operations or retry
a judgment against new inputs. Help and argument parsing need no repository lock.

Publish complete file contents, not partially written destination files. Preserve
recoverable multi-file updates and refuse normal model operations after an interrupted
publication until recovery is resolved. Do not claim that several file replacements
form one atomic transaction. Preserve existing input checks and unrelated edits.

This is a CLI policy, not a Systura protocol concurrency rule. The developer must
avoid conflicting external editor, Git, or automation changes during an operation.
No coordination of unrelated tools or separate worktrees is promised.

## Rationale/source

The user selected one independent lock file for all operations together with atomic
file replacement, and explicitly assigned concurrency behavior to the CLI rather
than the protocol. This specializes safe maintenance and predictable failures.

## Satisfaction criterion

- Hold a read operation open; another read, preview, apply, or recovery refuses
  with an explicit contention result, without changing model files.
- Release or terminate the holder; a new operation can run without removing the
  coordination file. Failed operations release ownership too.
- A reader with an old file open sees complete old contents while a new open sees
  complete replacement contents. An interrupted multi-file write remains recoverable.
- Normal reads and writes refuse an unfinished publication journal; recovery can run.
- Help and usage errors remain available without acquiring the repository lock.

These are acceptance checks; see task 013 for implementation evidence and limits.

## Relationships

- Refines: [CLI-R4 — Make Authorized Model Maintenance Safe and Low Effort](CLI-R4-make-authorized-model-maintenance-safe-and-low-effort.md)
- Refines: [CLI-R6 — Provide Predictable Interfaces for People and Automation](CLI-R6-provide-predictable-interfaces-for-people-and-automation.md)
