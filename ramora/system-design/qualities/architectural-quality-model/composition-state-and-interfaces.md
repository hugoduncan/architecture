# Composition, State, and Interfaces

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
