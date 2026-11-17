---
name: decisions
description: Explain wntity decisions.
---

# Decisions

Architectural decisions specify how the system will respond to its features and constraints. At the most abstract level, they determine what exists, how responsibilities are distributed, how parts interact, and how the architecture may change.

These decision types can be compressed into six fundamental questions:

- What exists? Components, abstractions, data, interfaces, resources.
- Who is responsible? Responsibility, authority, ownership, lifecycle.
- How is it separated? Decomposition, boundaries, dependency rules, trust zones.
- How does it interact? Communication, coordination, control flow, consistency.
- Where and through what does it operate? Deployment, allocation, technology, infrastructure.
- How does it remain fit over time? Quality tactics, failure handling, evolution, verification, governance.

Thus, an architectural decision can be represented approximately as:

d=⟨subject,chosen alternative,rationale,affected qualities,assumptions,scope,commitment⟩

For the full decision taxonomy, see [Types of architectural decisions](types-of-architectural-decisions.md).

The collection of decisions transforms the problem context into the architectural embodiment:

Embodiment = Realize(Features, Constraints, Decisions)

The embodiment is therefore not itself the complete architecture. It is the structural and behavioural consequence of the architectural decisions under the given context.
