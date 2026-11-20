# SCLI-command-handler Command handler callback contract

## Definition

An invocable command-specific behavior supplied to the shared boundary. It accepts
decoded arguments and repository context, performs its selected operation, and returns
a result mapping with diagnostics suitable for sorting and JSON output. Normal return
is reported with exit code 0. It can instead raise a failure handled by the boundary.

## Boundary

Defines the role of the run callback, not a runtime callback value or the individual
review, relationship, and maintenance command implementations. Includes no command
payload schema or guarantee that all callback implementations satisfy the contract.

## Identity rationale

Makes the delegated operation and its returned value independently referable without extracting command internals.

## Kind labels

- operation
- collaborator

## Source locators

- scripts/systura_cli.py — main: run(args, context)

## Relationships

### returns SCLI-result

On normal return, supplies the mapping that invoke sorts and prints.
