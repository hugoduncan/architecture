# Architectural Quality Model

Every project has an architecture, whether deliberately designed or emergent. An architecture can be evaluated through qualities describing how well the system’s structure supports its purpose, operation, and evolution.

## 1. Comprehensibility

How readily people can form an accurate mental model of the system.

- **Local understandability** — a component can be understood without reading most of the system.
- **Conceptual integrity** — similar problems are solved in similar ways.
- **Explicitness** — important assumptions, dependencies, state transitions, and policies are visible.
- **Navigability** — it is easy to locate the code or component responsible for a behaviour.
- **Traceability** — architectural elements can be related to requirements, decisions, and runtime behaviour.

## 2. Simplicity

How little structural complexity is required to satisfy the system’s needs.

- **Minimality** — unnecessary components, layers, abstractions, and mechanisms are absent.
- **Essential complexity** — complexity corresponds to the domain rather than accidental implementation detail.
- **Uniformity** — the architecture uses a small number of recurring concepts and interaction patterns.
- **Low indirection** — behaviour does not require following excessive chains of delegation.
- **Appropriate abstraction** — abstractions remove meaningful duplication without hiding necessary distinctions.

Simplicity is not merely having few components. A larger architecture can be simpler if its components have clearer responsibilities and relationships.

## 3. Modularity

How effectively the system is decomposed into meaningful parts.

- **Cohesion** — each component contains closely related responsibilities.
- **Separation of concerns** — distinct concerns can be reasoned about independently.
- **Encapsulation** — implementation details and mutable state are contained.
- **Clear boundaries** — component ownership and responsibilities are unambiguous.
- **Stable abstractions** — dependencies cross boundaries through concepts less volatile than their implementations.

## 4. Dependency Quality

How architectural elements depend on one another.

- **Low coupling** — changes do not propagate unnecessarily.
- **Dependency locality** — most dependencies remain within a bounded area.
- **Directional clarity** — dependencies follow an understandable and preferably acyclic direction.
- **Replaceability** — one implementation can be replaced without restructuring unrelated parts.
- **Dependency economy** — components depend only on what they actually require.
- **Controlled reachability** — components cannot arbitrarily access unrelated state or services.

## 5. Changeability

How well the architecture accommodates expected evolution.

- **Modifiability** — existing behaviour can be changed with limited effort and impact.
- **Extensibility** — new behaviour can be added without rewriting stable parts.
- **Requirement robustness** — likely new requirements fit the existing decomposition.
- **Locality of change** — one conceptual change affects a small, predictable set of elements.
- **Reversibility** — consequential decisions can be changed without prohibitive cost.
- **Evolvability** — the architecture can move through a sequence of viable intermediate states.
- **Migration support** — old and new structures can coexist during change.

“Robust to new requirements” normally means robust to plausible classes of requirements, not arbitrary future requirements.

## 6. Behavioural Correctness

How reliably the structure preserves intended system behaviour.

- **Correctness** — the architecture permits the required behaviour to be implemented accurately.
- **Invariant preservation** — domain and system invariants have clear enforcement points.
- **Consistency** — related operations observe compatible rules and state.
- **Determinism where required** — behaviour is predictable under equivalent conditions.
- **Semantic completeness** — important domain concepts are represented rather than hidden in incidental code.

## 7. Reliability and Resilience

How the architecture behaves when components, inputs, or environments fail.

- **Fault containment** — failures remain within bounded areas.
- **Graceful degradation** — partial failure does not unnecessarily become total failure.
- **Recoverability** — the system can restore valid service and state.
- **Redundancy where justified** — critical behaviour is not dependent on a single fragile element.
- **Idempotence and retry safety** — interrupted operations can be retried safely where needed.
- **Failure visibility** — faults are detectable and diagnosable.
- **Robustness** — invalid inputs and unexpected conditions do not produce uncontrolled behaviour.

## 8. Operability

How effectively the system can be run in production.

- **Observability** — internal state and behaviour can be inferred from outputs, logs, metrics, and traces.
- **Diagnosability** — faults can be traced to causes.
- **Controllability** — operators can safely configure, pause, restart, isolate, or recover the system.
- **Deployability** — changes can be released with manageable risk.
- **Configurability** — operational variation does not require source changes.
- **Capacity visibility** — resource saturation and performance limits can be detected.
- **Operational simplicity** — routine operation does not require excessive expertise or manual coordination.

## 9. Performance and Resource Efficiency

How well the architecture meets workload requirements.

- **Latency**
- **Throughput**
- **Scalability**
- **Concurrency**
- **Resource efficiency**
- **Load proportionality** — resource use changes reasonably with workload.
- **Predictability** — performance variance and tail latency remain controlled.
- **Elasticity** — resources can be added or removed as demand changes.

The relevant measures depend on the system. A batch compiler, interactive editor, database, and embedded controller require different performance qualities.

## 10. Security and Privacy

How the architecture limits unauthorized or unintended behaviour.

- **Least privilege**
- **Isolation**
- **Attack-surface minimization**
- **Trust-boundary clarity**
- **Authentication and authorization integrity**
- **Data confidentiality**
- **Data integrity**
- **Auditability**
- **Privacy minimization**
- **Secure failure behaviour**

Security is architectural because authority, information flow, trust, and isolation are structural properties.

## 11. Testability and Verifiability

How readily claims about the system can be checked.

- **Component testability**
- **Isolation of effects**
- **Controllable dependencies**
- **Observable outcomes**
- **Reproducibility**
- **Invariant checkability**
- **Formal analyzability**, where justified
- **Architectural conformance** — the implementation can be checked against intended boundaries and dependency rules.

## 12. Reusability and Composability

How effectively architectural elements can participate in new contexts.

- **Composability** — components can be combined without hidden interaction.
- **Context independence** — components do not depend unnecessarily on one deployment or workflow.
- **Interface generality** — interfaces express stable concepts without becoming excessively generic.
- **Policy/mechanism separation** — behaviour can vary without duplicating infrastructure.
- **Interoperability** — the system can integrate with relevant external systems and standards.

Reusability is not always desirable. Making a component reusable can increase abstraction and complexity. It should be evaluated against actual expected reuse.

## 13. Data and State Quality

How clearly and safely the architecture represents and manages state.

- **State ownership** — every piece of mutable state has a clear authority.
- **Single source of truth** — authoritative representations are identifiable.
- **Lifecycle clarity** — creation, transition, retention, and deletion are defined.
- **Consistency-model clarity** — transactional and eventual-consistency boundaries are explicit.
- **Data integrity**
- **Schema evolvability**
- **Information locality**
- **Controlled duplication**

## 14. Interface Quality

How well components interact.

- **Semantic clarity** — interfaces express what operations mean, not merely how they are transported.
- **Narrowness** — interfaces expose no more than necessary.
- **Completeness** — required operations can be performed without bypassing the interface.
- **Stability**
- **Compatibility**
- **Error-model clarity**
- **Temporal clarity** — ordering, concurrency, timeout, retry, and lifecycle expectations are explicit.
- **Protocol coherence** — interactions form understandable workflows rather than arbitrary call sequences.

## 15. Alignment with the Domain and Purpose

How well the architecture reflects the problem being solved.

- **Domain correspondence** — important domain concepts appear as architectural concepts.
- **Responsibility alignment** — component boundaries correspond to ownership, policy, or business capability.
- **Purpose fitness** — the architecture prioritizes the qualities that matter for the project.
- **Constraint fitness** — it works within organizational, regulatory, technical, and economic constraints.
- **Rate-of-change alignment** — things that change together are grouped appropriately; things that change independently are separated.
- **Organizational congruence** — ownership and communication structures support the architectural boundaries.

## 16. Economic Quality

How well architectural value compares with its cost.

- **Implementation cost**
- **Operating cost**
- **Change cost**
- **Coordination cost**
- **Learning cost**
- **Risk exposure**
- **Time to value**
- **Option value** — the architecture preserves useful future choices.
- **Complexity budget** — architectural sophistication is justified by corresponding benefit.

## 17. Sustainability

How well the architecture remains viable over time.

- **Maintainability**
- **Technology longevity**
- **Dependency sustainability**
- **Knowledge continuity**
- **Incremental replaceability**
- **Resistance to architectural erosion**
- **Documentation durability**
- **Environmental efficiency**, where relevant.
