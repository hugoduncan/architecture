# Types of Architectural Decisions

Architectural decisions specify how a system responds to its features and constraints. They determine what exists, how responsibilities are distributed, how parts interact, and how the architecture can evolve.

## 1. Scope Decisions

Determine what the project is responsible for and what remains outside it.

Examples:

- Supported use cases
- System boundaries
- Build-versus-buy choices
- Reliance on external services

## 2. Responsibility Decisions

Assign required behaviour and knowledge to architectural elements.

Examples:

- Which component validates input
- Which component owns scheduling
- Which component performs authorization
- Which component calculates pricing

## 3. Decomposition Decisions

Determine how the system is divided into components, modules, services, layers, processes, or other units.

Examples:

- Modular monolith versus services
- Functional versus domain-oriented decomposition
- Layered versus feature-oriented organization

## 4. Boundary Decisions

Determine where separation is introduced and what is hidden behind each boundary.

Examples:

- Public versus private implementation
- Domain boundaries
- Trust boundaries
- Process boundaries

## 5. Abstraction Decisions

Determine which concepts are represented explicitly and which details are suppressed.

Examples:

- Repository abstraction
- Event abstraction
- Virtual filesystem
- Domain entity
- Protocol-neutral message

## 6. Ownership Decisions

Determine which element is authoritative for particular state, rules, schemas, identifiers, or resources.

Examples:

- System of record
- Schema owner
- Lifecycle owner
- Service responsible for customer identity

## 7. Interface Decisions

Determine how architectural elements expose capabilities to one another.

Examples:

- APIs
- Function contracts
- Commands
- Events
- Query interfaces
- Extension points

## 8. Dependency Decisions

Determine which elements may depend on which others and in what direction.

Examples:

- Dependency inversion
- Layer ordering
- Permitted module references
- Isolation of external dependencies

## 9. Communication Decisions

Determine how information and requests move between elements.

Examples:

- Synchronous calls
- Asynchronous messaging
- Publish-subscribe
- Shared memory
- Batch files

## 10. Coordination and Control-Flow Decisions

Determine how multi-step behaviour is ordered and coordinated.

Examples:

- Orchestration versus choreography
- Workflow engines
- State machines
- Transactions
- Sagas

## 11. State Decisions

Determine what state exists, where it resides, and how its lifecycle is managed.

Examples:

- Persistent versus transient state
- Centralized versus distributed state
- Session ownership
- Caching

## 12. Data-Model Decisions

Determine how domain and operational information is represented.

Examples:

- Schemas
- Entities
- Value objects
- Event records
- Normalization
- Identifiers
- Temporal representation

## 13. Consistency and Concurrency Decisions

Determine what guarantees hold when state is accessed or changed concurrently.

Examples:

- Serializability
- Eventual consistency
- Optimistic locking
- Idempotency
- Conflict resolution

## 14. Resource-Allocation Decisions

Determine how computation, storage, bandwidth, time, and other limited resources are assigned.

Examples:

- Thread pools
- Memory limits
- Queue capacities
- Connection pools
- CPU placement

## 15. Deployment and Distribution Decisions

Determine where architectural elements execute and how they are mapped onto infrastructure.

Examples:

- Processes
- Containers
- Regions
- Edge nodes
- Replicas
- Failure domains

## 16. Technology Decisions

Select concrete implementation mechanisms.

Examples:

- Programming language
- Database
- Framework
- Message broker
- Serialization format
- Cloud service

## 17. Quality-Tactic Decisions

Introduce mechanisms intended to achieve particular architectural qualities.

Examples:

- Replication for availability
- Caching for latency
- Isolation for security
- Modularity for modifiability

## 18. Failure-Handling Decisions

Determine how faults are detected, contained, communicated, and recovered from.

Examples:

- Retries
- Timeouts
- Circuit breakers
- Rollback
- Graceful degradation
- Reconciliation

## 19. Security and Trust Decisions

Determine identities, authorities, permissions, trust assumptions, and protection mechanisms.

Examples:

- Authentication boundaries
- Authorization model
- Encryption
- Secret ownership
- Audit logging

## 20. Observability Decisions

Determine what internal behaviour can be inspected and how operational understanding is obtained.

Examples:

- Logs
- Metrics
- Traces
- Health checks
- Audit records
- Diagnostic interfaces

## 21. Evolution Decisions

Determine how the system can change while preserving required behaviour and compatibility.

Examples:

- Versioning
- Migration mechanisms
- Feature flags
- Extension models
- Deprecation policy

## 22. Variability Decisions

Determine which aspects are fixed and which may differ between deployments, users, products, or environments.

Examples:

- Configuration
- Plugins
- Policy injection
- Product-line variation
- Runtime selection

## 23. Verification Decisions

Determine how architectural assumptions, interfaces, and qualities will be checked.

Examples:

- Contract tests
- Performance tests
- Architecture rules
- Model checking
- Fault injection

## 24. Governance Decisions

Determine how future architectural choices are made, recorded, reviewed, and enforced.

Examples:

- Architectural decision records
- Ownership rules
- Review processes
- Dependency policies

## 25. Irreversibility and Commitment Decisions

Determine where the project deliberately commits and where it preserves options.

Examples:

- Adopting a proprietary platform
- Publishing a public API
- Choosing a difficult-to-change data model
- Postponing a technology choice
