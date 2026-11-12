# Architecture Model

Start here, then read only the documents relevant to the current question.

## Model Purpose

This model provides a concise vocabulary for describing, reasoning about, and evaluating project architecture. It relates architecture to the purpose and context it serves, the project facts that embody it, and the qualities observed from it. It describes architecture rather than prescribing an architectural style or development process.

## Model
The model treats architecture as a decision structure intended to realize a project's purpose within its constraints and environment. Its major concepts relate as follows:

```text
Purpose + Context → Architecture → Embodiment → Observed qualities
```

- [Project purpose](project-purpose.md) — the project mission, outcomes, capabilities, scope, behaviour, value, success criteria, priorities, lifecycle, and expected evolution.
- [Context](context.md) — the human environment, interacting systems, and constraints.
- [Architecture assertion metamodel](meta-model.md) - entity, relation, assertion, and derivation structure for making claims from the ontology.
- [Architectural principles and patterns](principles_and_patterns.md) — general decision rules and recurring structural arrangements.
- [Architectural decisions](decisions.md) — choices that transform context into structure and behaviour.
- [Architectural embodiment](embodiment.md) — the project facts and artifacts that realize those choices.
- [Architectural qualities](qualities.md) — criteria for evaluating fitness, operation, and evolution.
- [LLMs and architectural language](llms-and-architectural-language.md) — a conjecture about why LLMs are weaker at architectural work than local code and test generation.

Each linked overview is an index for its more detailed documents.
