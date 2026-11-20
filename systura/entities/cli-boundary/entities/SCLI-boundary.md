# SCLI-boundary Shared invocation boundary

## Definition

Shared support for Decisions command entry points: argument handling, common result
construction, repository operation coordination, and JSON/exit-code reporting.
The boundary delegates command-specific work rather than implementing it.

## Boundary

Includes the responsibilities defined in scripts/systura_cli.py. Excludes the
command implementations and the internals of its repository, publication, and
conflict collaborators. Python imports alone do not establish composition.

## Identity rationale

Provides the whole against which the selected responsibility decomposition is interpreted.

## Kind labels

- boundary

## Source locators

- scripts/systura_cli.py — module
