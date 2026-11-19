# CLI-R2 Make Relevant Model Information Accessible

Revision: 1

## Subject

CLI access to proposition content, relationships, lifecycle, and historical context.

## Required outcome or constraint

Let callers obtain the information needed for a specific modeling question without
manually reading every definition or reconstructing paths and history themselves.
Support targeted inspection of propositions and their declared incoming/outgoing
relationships, distinguishing active/retired, current/pending, and historical states.
Do not silently substitute current content for an unavailable historical basis.

A material revision can contain several exact document states. Retrieval must expose
that distinction when it matters to the question, rather than present an arbitrary
occurrence as uniquely identified. Discovery concerns recorded identities and explicit
relationships, not inferred semantic relevance or undeclared dependencies.

## Rationale/source

The user requested a persistent systura-cli model starting with big-picture CLI goals.
This candidate product requirement is derived from the current command responsibilities
and intended protocol behavior, not an assertion that observed implementation choices
are mandatory. See [tooling observations](../tooling-observations.md) for the bounded
inspection and current gaps. Task-012 implementation obligations are separately scoped.

## Satisfaction criterion

- Starting from an ID, retrieve its definition, lifecycle, and declared neighbors
  without an exhaustive caller-authored scan of definitions.
- Inspect a retained earlier basis after a rename or move; preserve historical identity
  and explain multiple exact occurrences rather than guessing one.
- Unknown IDs, absent history, and pending edits are distinguishable from empty
  relationships or a committed current state.

These are proposed acceptance scenarios, not executed evidence or measured benefits.

## Relationships

- Related to: [CLI-R1 — Operate Systura Models Reliably from the Command Line](CLI-R1-operate-systura-models-reliably-from-the-command-line.md)
