# DCLI-invocation Shared CLI invocation and reporting

## Definition

Combines common option parsing, Usage signaling, conflict-locator preparation,
envelope/error construction, and main invocation. Main handles help before decoding;
otherwise decodes, validates worktree root, locks, captures HEAD, checks the journal
unless recovering, and calls the supplied command handler. Caught Usage, CatalogError,
OSError, and UnicodeDecodeError become structured results with exit code 2; normal
handler return selects 0. After releasing the lock it sorts diagnostics, prints JSON,
and returns the integer code. Entry points pass that code to sys.exit.

## Boundary

Not every exception becomes JSON: sorting/serialization/output are outside the
try block. No lock spans help, argument decoding, output, or separate invocations.
The result mapping is printed, not returned by main. Shared declarations are grouped
here instead of importing the finer-grained SCLI entities.

## Identity rationale

Explains the common observable boundary across all public routes.

## Kind labels

- service

## Source locators

- scripts/systura_cli.py — Parser, Usage, parser, known_conflicts, envelope, error_result, main

## Relationships

### part-of DCLI-cli responsibilities

Supplies this responsibility within DCLI-cli.

### uses DCLI-repository-io

Validates the root before locking and obtains HEAD under the lock.

### uses DCLI-coordination

Acquires the operation lock and blocks normal work on an unfinished journal.

### uses DCLI-conflicts

Normalizes supplied conflict file paths relative to process cwd, preserving omitted-option None.

### uses DCLI-result

Constructs common/error results and sorts/serializes handler results to stdout.
