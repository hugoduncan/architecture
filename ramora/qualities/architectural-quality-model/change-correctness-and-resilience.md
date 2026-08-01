# Change, Correctness, and Resilience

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
