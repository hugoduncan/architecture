# SCLI-invoke Invoke and report one operation

## Definition

Uses supplied argv, or process arguments when absent. A -h or --help token before
-- prints the supplied documentation and returns 0 without argument decoding or
repository locking. Otherwise it calls the supplied argument decoder, resolves the
worktree root, acquires the operation lock, captures HEAD, and checks for an unfinished
journal unless the decoded operation is recover. It then directly invokes the command
handler with decoded arguments and a context containing root and head.

Successful handler return selects code 0. Usage and CatalogError, plus OSError and
UnicodeDecodeError raised inside the guarded block, produce structured errors with
code 2. CatalogError contributes its diagnostic and detail. The operation lock is
released before diagnostic sorting and JSON output. The boundary prints the result
with sorted JSON keys and returns the integer code, not the result object.

## Boundary

Does not implement commands, acquire a lock for help/decoding, or keep the lock during
human review or output. Unexpected exceptions are not translated. Sorting and JSON
serialization are outside the guarded block; malformed handler results or output
failures there can escape. The argument decoder is a supplied callable; there is no
claim that invoke directly calls the local parser factory. Exit codes are described
here without separate scalar-value entities.

## Identity rationale

Owns the observable ordering, coordination, and reporting boundary shared by entry points.

## Kind labels

- operation

## Source locators

- scripts/systura_cli.py — main

## Relationships

### part-of SCLI-boundary responsibilities

Supplies this responsibility within the shared CLI boundary.

### uses SCLI-argument-parser

Catches the Usage signal when argument decoding or the handler raises it; the supplied decoder may use the shared parser.

### uses SCLI-repository-access

Resolves the root before locking, then captures repository HEAD under the lock.

### calls SCLI-operation-lock

Calls the context-managed lock operation after worktree-root validation; the with block covers HEAD capture, journal checking, and handler execution.

### calls SCLI-journal-guard

Directly checks the journal under the lock except when operation equals recover.

### calls SCLI-command-handler

Directly invokes the supplied handler after repository checks; help and earlier failures bypass it.

### calls SCLI-build-error

Constructs a result for the four caught exception categories.

### uses SCLI-diagnostic-order

Supplies diagnostic_order as the sorting key; sorting invokes it for each result diagnostic. This is indirect callback use, not a direct call by invoke.

### uses SCLI-catalog-error

Catches this failure abstraction and obtains its code, detail, text, and diagnostic.

### uses SCLI-result

Sorts diagnostics and serializes the result to stdout; does not return this value.
