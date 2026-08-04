# LLMs and Architectural Language

## Conjecture

LLMs are effective at code and tests in the small, but less effective at architectural work, because architectural work depends on language that is weakly defined and used across multiple levels of abstraction.

## Claim

For local code generation, the target language is comparatively formal:

- Syntax is explicit.
- Types, APIs, and tests constrain acceptable output.
- Feedback is executable.
- The scope is usually bounded by nearby files and symbols.

For architectural work, the target language is less constrained:

- Terms such as component, service, layer, module, boundary, interface, capability, domain, and responsibility are context-dependent.
- The same terms are used for conceptual, logical, implementation, deployment, organizational, and operational structures.
- A statement may be valid at one abstraction level and misleading at another.
- Fitness depends on purpose, constraints, change pressure, tradeoffs, and future interpretation.

Thus the architectural task is not only to produce text about structure. It is to maintain a coherent mapping between purpose, constraints, decisions, embodiment, and qualities across abstraction levels.

## Mechanism

Let architectural language be:

L=⟨terms,levels,mappings,constraints,interpretations⟩

where:

- terms are the names used for architectural concepts.
- levels are abstraction and detail levels.
- mappings relate statements at one level to statements at another.
- constraints determine which mappings are valid.
- interpretations are the meanings assigned by humans, tools, and project artifacts.

The conjecture is that L is usually underspecified. When L is underspecified, an LLM can generate plausible architectural statements without preserving the mappings required for architectural correctness.

This produces common failure modes:

- Level collapse: treating conceptual, implementation, and deployment structures as the same structure.
- Term drift: using the same architectural term with different meanings in adjacent claims.
- False decomposition: naming parts without specifying responsibility, boundaries, dependency rules, or invariants.
- Pattern substitution: applying a named pattern where the context, forces, or consequences do not match.
- Unchecked tradeoffs: asserting benefits without identifying the qualities made worse.
- Non-operational decisions: stating an architectural preference without commitment, scope, verification, or effect on embodiment.

For a possible empirical test, see [Testability](llms-and-architectural-language/testability.md).

## Consequence

LLMs can assist architecture when the architectural language is made explicit:

- Define the meaning of architectural terms for the project.
- Separate conceptual, logical, implementation, deployment, and operational views.
- State mappings between views.
- Record decisions with rationale, assumptions, scope, commitment, and affected qualities.
- Tie claims to observable embodiment and evaluable qualities.

The conjecture predicts that LLM performance on architectural tasks improves as architectural language becomes more formal, view-specific, and constrained by project facts.
