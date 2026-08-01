# Architectural Context
Every project has an architecture, whether by design or emergent. To evaluate an architecture we need to know the context under which the system operates.  The context is defined by the human environment, the systems that use or interact with this project, the purpose of the project, and constraints on the project.


## Context model

These concepts can be summarized as four sets:

C=⟨H,S,P,K⟩

where:

H is the human environment
S is the set of interacting systems
P is the project’s purpose
K is the set of constraints

A more structured decomposition is:

H=⟨stakeholders,roles,capabilities,activities,organization,expectations,risks⟩
S=⟨systems,relationships,interfaces,semantics,dynamics,dependencies,environment,failures⟩
P=⟨mission,outcomes,capabilities,scope,behaviour,value,success,priorities,lifecycle,evolution⟩
K=⟨resources,technology,operations,performance,data,security,law,organization,compatibility,time,quality,risk,irreversibility⟩

The architecture can then be evaluated as a decision structure intended to realize P, within K, while operating among H and S.


## Detailed documents

- [Human environment](context/human-environment.md) — stakeholders, roles, capabilities, activities, organizations, expectations, and risks.
- [Interacting systems](context/interacting-systems.md) — external systems, interfaces, semantics, dependencies, environment, and failures.
- [Project purpose](context/project-purpose.md) — mission, outcomes, capabilities, scope, value, success, lifecycle, and evolution.
- [Project constraints](context/project-constraints.md) — resource, technical, operational, data, security, legal, organizational, temporal, quality, and risk limits.
