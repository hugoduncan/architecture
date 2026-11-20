# CLI source-model trial

Task 018 trial, source baseline `09fdfbff1d9bdd5580f591d642d07c71a7665826`.

## Request and scope

The user requested an Entities model based on `scripts/systura_cli.py`. Created
[SCLI](../../../../systura/entities/cli-boundary/model.md), revision 1, as a pending
source-based model of the shared invocation boundary. It is not a model of the
entire Decisions CLI. No source code or Decisions records were changed. A proposed
expansion to the entire CLI was withdrawn: it had no user authorization.

The model has 14 entities and 21 source-owned relationships. It groups Parser,
parser, and Usage into one abstraction; separates result constructors from the
result value contract; and includes direct collaborators without asserting that
those collaborators are constituents of the shared boundary. Its vocabulary and
catalogs are local to the Entities branch. The empty retired-model catalog makes
both lifecycle catalogs explicit.

## Modeling decision

- Subject: Boundary and granularity of the source-model trial.
- Alternatives: One entity per declaration; a whole-CLI model; a responsibility
  model bounded by the supplied file and selected collaborator contracts.
- Selection: The bounded responsibility model, under new model ID SCLI.
- Rationale: The supplied file coordinates invocation rather than implementing
  every command. Independent references justify selected operations and value
  contracts; parameters, fields, local bindings, and runtime objects do not.
- Consequences: The trial does not evaluate whole-CLI completeness. No implementation
  component is created. Existing software abstractions become modeled entities.
  No new protocol rule or product architecture decision is selected.

## Structural evidence

One-off read-only checks passed for the authored working model: required fields,
identifier grammar, file placement, regular files and symlink exclusion, exact TSV
columns and ordering, catalog/definition agreement, local vocabulary and endpoints,
unique edges, and Part of cycle checks. The collection contains only SCLI and has
no competing active/retired IDs. Source locators exist; the inspected source files
match the baseline commit. These checks are not a reusable validator or proof of
protocol implementation conformance.

The checked pending collection has SHA-256
`2c9c46c17b72402476fb8cee50b354a93a51b0f58ff2bca9b16011811d9ce245`.
This evidence digest was computed over sorted regular files under systura/entities/,
using each root-relative path, NUL, file bytes, and NUL. It identifies trial evidence,
not a protocol exact-commit reference.

## Semantic evidence

A separate reviewer reported no concrete semantic errors for this scope. It checked
all 14 entities and 21 relationships against the declared source boundary. Particular
checks distinguished direct Calls from indirect callback Uses, returned values from
stdout output, and collaborator membership from composition. Diagnostic ordering is
Uses because sorted invokes the callback; main does not call it directly. Main
prints the result mapping and returns an integer code, not the mapping.

The reviewer also reported read-only behavior checks for argument handling, result
construction, ordering, conflict-path preparation, and catalog diagnostics. Locking,
journal handling, and full invocation were inspected, not executed. Its verdict was
to accept the model for this bounded trial, not to approve the protocol as a whole.

## History and limits

The local checkout is not shallow and has no graft file. A reachable-history query
found no earlier files under the managed Entities path. Revision 1 is the proposed
initial allocation. Full historical identity-reuse checks, retained occurrence
retrieval, and allocation-conflict validation were not completed; change/history
validation remains incomplete. The model has no committed occurrence yet.

No concrete protocol gap was found within this trial. Ordering, exception handling,
and unsupported relation needs can remain in prose without inventing relation types.
This does not prove the six relations cover all modeling needs. Task-wide requirement
coverage, publication review, affirmative Addresses review, and closure remain open.
