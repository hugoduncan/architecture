# DCLI Vocabulary

## Kind labels

### system

The whole command-line software whose responsibilities this model explains.

### command-family

A public entry point and its related command routes, including argument admission
and dispatch. This is not one runtime command invocation.

### service

A cohesive group of cooperating operations and, where useful, associated data.
A service can span declarations or share a source module with another service.

### operation

An independently referable callable behavior with input/output or sequencing rules.

### value-contract

A description of values exchanged between modeled responsibilities, not field nodes,
particular runtime values, or a guarantee that every supplied value is valid.

## Decomposition keys

### responsibilities

Composition of software responsibilities within the Decisions CLI. A child supplies
part of its parent's responsibility; this is not directory containment, execution
order, dependency ownership, or independent model membership.
