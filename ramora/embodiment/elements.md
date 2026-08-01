# Embodiment of Project Architecture

The **embodiment of an architecture** is the set of project facts that realize its structural decisions.

A useful abstraction is:

```text
Architecture embodiment
= elements
+ relations
+ boundaries
+ rules
+ runtime organization
```

## 1. Components

The identifiable units into which the project is decomposed:

- modules
- services
- libraries
- processes
- subsystems
- packages
- data stores
- external dependencies
- deployment units

A component is usually characterized by its responsibilities, owned state, provided capabilities, and dependencies.

## 2. State

The information whose existence, location, ownership, and lifecycle affect the system:

- persistent domain state
- transient runtime state
- caches
- configuration
- session state
- queues and event logs
- replicated or derived state
- external system state

Architecturally important questions include who owns the state, who may mutate it, where it is stored, and how consistency is maintained.

## 3. Interfaces

The interaction surfaces between architectural elements:

- function or method APIs
- protocols
- message schemas
- events
- file formats
- database schemas
- network APIs
- command-line interfaces
- user interfaces
- extension points

An interface includes more than its syntax. It also includes semantics, assumptions, error behaviour, compatibility guarantees, and quality expectations.

## 4. Connections and Interactions

The actual relationships between elements:

- calls
- data flows
- control flows
- dependencies
- message exchanges
- subscriptions
- reads and writes
- ownership relationships
- deployment communication paths

Components alone do not define an architecture. Much of the architecture lies in how they are connected.

## 5. Abstractions

The concepts through which the system is understood and manipulated:

- domain concepts
- service boundaries
- resource models
- layers
- pipelines
- actors
- aggregates
- capabilities
- policies
- workflows

Abstractions suppress details and define which distinctions matter. They are embodied by components, interfaces, types, schemas, naming, and enforced invariants.

## 6. Boundaries

The places where different responsibilities, authorities, models, or failure domains meet:

- module boundaries
- process boundaries
- trust boundaries
- transactional boundaries
- consistency boundaries
- deployment boundaries
- team ownership boundaries
- bounded contexts

A boundary determines what may cross it, in what form, and under whose control.

## 7. Constraints and Invariants

The rules the implementation must preserve:

- allowed dependency directions
- layering rules
- ownership rules
- security policies
- consistency requirements
- lifecycle rules
- resource limits
- compatibility constraints
- architectural fitness conditions

Some constraints are enforced mechanically; others exist only as conventions or documentation.

## 8. Allocation

The mapping of logical concepts onto physical or organizational structures:

- responsibilities to components
- components to source files
- components to processes
- processes to machines
- state to storage systems
- work to teams
- capabilities to external services

Allocation connects the conceptual architecture to its concrete implementation and operating environment.

## 9. Runtime Topology and Behaviour

The structure that exists while the system is operating:

- running processes
- threads and tasks
- service instances
- communication channels
- data pipelines
- coordination mechanisms
- startup and shutdown sequences
- failure and recovery paths
- scaling and replication patterns

The static source structure and runtime structure may differ substantially.
