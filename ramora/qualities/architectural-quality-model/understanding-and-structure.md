# Understanding and Structure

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
