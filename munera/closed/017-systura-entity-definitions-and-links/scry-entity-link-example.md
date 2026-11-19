# Scry entity and link design example

This example applies [design.md](design.md) to five Clojure files inspected on
2026-11-18 under `~/projects/hugoduncan/scry/scry-master/src/`, at HEAD `a1ab0e6`.
No source changes were reported there. The optional `src-kaocha/` adapter was not
inspected. The external checkout is a source locator, not a repository dependency.
Entity names are candidates, not allocated identities. Relations follow
[choices 12–14](project-decisions/relationship-vocabulary.md); serialization is open.

## Selected entities

| Entity | Description and boundary | Reason for independent identity |
| --- | --- | --- |
| Scry | Library with CLI for in-process tests and structured results | Defines the system being described |
| Test execution | Component for selecting tests, executing fixtures, and producing results | Coordinates capture and exposes completed-test notifications |
| Capture context | Abstraction combining eligible tests, capture state, event attribution, output routing, and result inspection | Provides an independently used capture boundary |
| CLI orchestration | Component for runner selection, progress, publication, and outcome classification | Connects execution to command-line behavior |
| Result sink | Abstraction combining destination, publication state, completed-entry handling, reconciliation, and failure handling | Used by orchestration as one cohesive publication facility |
| Public run API | Contract for run options, results, and inspection operations | Callers refer to it independently of execution internals |
| Progress callback contract | Contract for synchronous notification with a completed concrete test entry | Execution and callers agree on notification without depending on one callback implementation |
| Run tests | Function exposing a run and retaining its result | Independently called public operation |
| Execute tests | Function executing selected tests with capture | Target of Run tests and an independent runner entry point |

These descriptions use the same concepts as the CLI and viewer examples. Type,
interface, and component aspects need not be exclusive. Capture context and Result
sink are not data-only map types with separate behavior entities.

Run tests is located at `scry.core/run`; Execute tests at `scry.clojure-test/run`.
They warrant separate function identity because callers use their distinct
entry-point contracts. This does not justify extracting every internal helper.

## Abstractions across declarations

Capture context spans `new-context`, context management, event/output handling,
and result inspection in `scry.capture`. Its state representation and operations
jointly define the abstraction. No enclosing class is required.

Result sink spans the map created by `create-result-sink` and operations including
`handle-completed-entry!`, `reconcile-result-sink!`, and `sink-state` in
`scry.cli.results`. Publication configuration, retained state, and operating rules
stay in its description. Those functions are source locators here, not automatically
separate entities. Distinct publication failures and final reconciliation belong
to its contract, not to a detached behavior-only interface.

A source namespace can be independently modeled as a module when module-level
relationships matter. This example does not allocate five module entities merely
because five namespace declarations exist. Dotted names do not establish composition.

## Candidate links

All Part of links explicitly use `logical-structure`: composition by responsibility
within the named application/library. Each row is an outgoing assertion owned by
its source record, not a separate authoritative edge record. This notation is
illustrative; selected identity and scope rules are in
[choices 15–17](project-decisions/link-structure-and-identity.md).


```text
Test execution — Part of {decomposition: logical-structure} → Scry
CLI orchestration — Part of {decomposition: logical-structure} → Scry
Scry — Provides → Public run API
Test execution — Uses → Capture context
CLI orchestration — Uses → Result sink
Test execution — Uses → Progress callback contract
Run tests — Calls → Execute tests
```

`Part of` describes logical composition. `Uses` identifies the abstraction or
contract required by the source, not runtime ownership. `Provides` identifies a
supplied contract without proving conformance. `Calls` describes function-level
invocation, not call-site identities or an execution trace. No inverse/transitive
assertions are inferred. These relations are not proposition `Depends on`.

The CLI supplies callback behavior that operates on the Result sink. The callback
contract does not require a closure entity or a reverse module dependency from the
runner to the CLI. It specifies completed-entry data and notification behavior
together. Its separate identity is justified by the agreement between participants.

## Equivalent modeling treatment, not assumed implementation equivalence

The inspected Result sink uses a map and operating functions. As a synthetic
comparison, **Record-backed result publisher** could combine destination and
publication state with operations implemented through a Clojure protocol.

Describe that record and its protocol implementations as one cohesive abstraction,
just as a class with fields/methods or a map with operating functions. The protocol
need not become a separate entity merely because the source declares it separately.
Independent sharing or references would justify that choice.

This proposed publisher has no claimed implementation in Scry. It tests modeling
flexibility, not a selected replacement, identical behavior, or identity equivalence
between alternative designs. No realisation relationship is introduced.

## Details deliberately kept inside descriptions

Capture isolation is behavior of Capture context; dynamic bindings, Var roots,
macro expansions, and runtime values are not nodes. A function definition is not
split into Var and function-value entities.

Runner substitution and optional Kaocha integration belong in CLI orchestration's
description. The inspected CLI resolves the adapter only when selected; do not
infer an unconditional dependency or a definition for the uninspected adapter.
No binding, resolution-event, parameter, or call-site entities are required.

Sources: `src/scry/core.clj`, `src/scry/clojure_test.clj`, `src/scry/capture.clj`,
`src/scry/cli.clj`, and `src/scry/cli/results.clj`.
