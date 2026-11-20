# SCLI Vocabulary

## Kind labels

### boundary

A cohesive collection of responsibilities at an invocation boundary, not a filesystem
container or a running process.

### operation

An invocable behavior or callback contract. This label includes factories and
context-managed operations; it does not assert a particular language declaration.

### value-contract

An abstraction describing values exchanged at the boundary, not individual values.

### collaborator

A supporting abstraction outside the shared boundary whose selected behavior is
needed to explain it. This label does not make it part of the boundary.

## Decomposition keys

### responsibilities

Composition of the shared CLI boundary by responsibilities supplied by its own
implementation, including its local result contract. This is not file containment,
execution order, dependency ownership, or a decomposition of the entire CLI.
