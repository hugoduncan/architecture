# UCLI-invocation Guarded invocation owner

## Definition

Handle informational help and argument errors before repository access. For valid execution, locate the worktree, acquire one operation lock, resolve HEAD, check the journal barrier, and invoke routing while holding ownership through handler result construction. Release ownership on completion or failure. Serialize the resulting envelope and return the exit code.

## Boundary

Validated maintain recover --apply bypasses the ordinary unfinished-journal refusal, not the lock or recovery checks. JSON serialization and diagnostic sorting follow lock release; error envelopes can be constructed after release. Excludes publication internals and human review between invocations.

## Identity rationale

Identifies the single execution owner so routing cannot be confused with nested dispatch.

## Kind labels

- responsibility

## Source locators

- Baseline `f83d8a04e6636849c244dccc638dd9ae5514d6b4`: `scripts/systura_cli.py::main, error_result`.

## Relationships

### uses UCLI-admission

Invoke help selection or argument validation before repository lookup.

### calls UCLI-routing

Invoke the supplied routing callback under operation ownership.

### uses UCLI-handler-input

Construct root and HEAD context for the guarded handler call.

### uses UCLI-result

Serialize success or error dictionaries using the shared result contract.
