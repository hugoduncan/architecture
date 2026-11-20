# UCLI Unified CLI routing

Revision: 1

## Purpose

Explain how one public entry selects a Decisions capability and delegates execution
to one guarded invocation boundary.

## Subject

The repository-local unified Systura CLI route implemented in Python.

## Scope

Include the public entry, argument/help admission, protocol and capability-group
routing, guarded invocation, and direct handler/result contracts. Keep the three
Decisions capabilities distinct. Exclude a complete operation inventory or call
graph, publication and catalog parsing internals, viewer internals, and future
Entities or analysis execution. Shared access does not imply shared protocol lifecycle.

## Membership criteria

Include a responsibility or contract only when it needs independent reference to
explain this route or its direct interactions. Do not allocate entities for individual
arguments, call sites, or runtime values. All definitions and vocabulary are local;
no DCLI or SCLI definitions are imported or changed.

## Origin

Task 024, choices P2/P3 and Decisions record CLI-D6. Source baseline in this repository:
`f83d8a04e6636849c244dccc638dd9ae5514d6b4`. All entity source locators refer to that
commit, not implicitly to the latest source. Revision 1 is a new independent model.
Source inspection supports these bounded descriptions; model presence does not prove
runtime conformance, semantic approval, or production readiness. Entities and analysis
commands are not implemented. Historical DCLI/SCLI models remain independent.
