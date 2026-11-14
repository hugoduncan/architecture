# CLI-R1 Operate Systura Models Reliably from the Command Line

Revision: 1

## Subject

The Systura CLI as a product used by people, agents, and automated repository workflows.

## Required outcome or constraint

Provide a command-line means to inspect and maintain Systura models according to
the protocol, without requiring callers to reproduce its mechanical bookkeeping or
use a separate authoritative model. Support an inspect, explicitly change, verify,
and inspect-again cycle over repository records and retained history. Keep semantic
judgments and authorization with the caller; commands must not manufacture approval.

The product comprises the command capabilities, not a particular executable name or
module layout. Protocol conformance is an intended outcome, not a claim that the
current SHA/event implementation already supports material revisions and pins.

## Rationale/source

The user requested a persistent systura-cli model starting with big-picture CLI goals.
This candidate product requirement is derived from the current command responsibilities
and intended protocol behavior, not an assertion that observed implementation choices
are mandatory. See [tooling observations](../tooling-observations.md) for the bounded
inspection and current gaps. Task-012 implementation obligations are separately scoped.

## Satisfaction criterion

- In a representative repository, a caller can find relevant records, inspect their
  state and relationships, make an authorized supported change, and verify the result
  using the CLI's documented operations and authoritative files.
- The cycle leaves identities, relationships, history, and unrelated work intact;
  unavailable information or unsupported actions produce explicit limitations.
- Demonstrate the cycle for both a human inspecting output and an automated caller
  consuming it, without either treating command success as semantic approval.

These are proposed acceptance scenarios, not executed evidence or measured benefits.
