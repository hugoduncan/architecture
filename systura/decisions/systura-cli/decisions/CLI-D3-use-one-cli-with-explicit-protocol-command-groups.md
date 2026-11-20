# CLI-D3 Use One CLI with Explicit Protocol Command Groups

Revision: 1

## Subject

The public command-line boundary for Systura Decisions, Systura Entities, and future
operations that use both protocols.

## Alternatives

- Provide a separate CLI for each protocol.
- Provide one CLI with a merged command surface and inferred protocol selection.
- Provide one CLI with explicit protocol command groups and separate protocol logic.

## Chosen alternative

Provide one public Systura CLI with explicit `decisions` and `entities` command
groups. Keep protocol implementations and data contracts separate. An operation
on one protocol must not require the other protocol's data. Shared command access
establishes no shared identity, authority, or lifecycle between protocols or models.
Do not infer protocol selection from an ID or an equal model name.

Allow later extensions to add operations that span Decisions and Entities, such as
analysis. These operations belong within the same public CLI, rather than requiring
a separate CLI merely because they use both protocols. Each such operation must
specify its inputs, protocol scope, and result meaning. Shared access does not
supply implicit correspondence between records or models.

This decision selects the public boundary, not a particular package, plugin system,
or shared library. It does not define an analysis algorithm, cross-protocol citation
format, combined write transaction, or common revision scheme. Those choices remain
separate. Existing Decisions commands and consumers remain unchanged until an explicit
implementation and migration define their transition.

## Rationale

The user selected a single CLI after comparing a namespaced interface with separate
CLIs. One command entry supports common discovery while explicit groups retain the
protocol boundary. The user also identified future analysis across Decisions and
Entities as a reason for one CLI: those operations need a public location that is
not restricted to either protocol alone.

## Consequences

Expected benefits are one command-discovery surface, consistent interface conventions,
and a place for future cross-protocol operations. These are expected benefits, not
measured outcomes.

Implementation must preserve independent protocol use despite shared command access.
Similar operation names do not establish equivalent revision, lifecycle, or result
semantics. Existing Decisions infrastructure contains protocol-specific dependencies;
it must not be assumed suitable for Entities merely because it is currently shared
by the Decisions entry points.

The common entry point requires command routing and caller migration work. No Entities
runtime, analysis command, or unified executable is implemented by this record.
This choice does not extend Decisions write policy to Entities or select coordination
and recovery rules for future operations that change both stores.

## Relationships

- Related to: [EM-D1 — Separate Entity Model and Decision Protocols](../../entity-model-protocol/decisions/EM-D1-separate-entity-model-and-decision-protocols.md)
- Related to: [CLI-R1 — Operate Systura Models Reliably from the Command Line](../requirements/CLI-R1-operate-systura-models-reliably-from-the-command-line.md)
