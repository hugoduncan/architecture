# Operations, Performance, Security, and Assurance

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
