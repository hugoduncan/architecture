---
name: entity-context
description: Explain and apply requirements-engineering terminology associated with wntity context. Use to define or compare terms, build a glossary, review terminology in requirements documents, or distinguish context requirements.
---

#  Entity Context

Every entity has an architecture, whether by design or emergent. To evaluate an architecture we need to know the context under which the entity operates. The context is defined by the human environment, the systems that use or interact with the entity, and constraints on the entity.


## Context model

These concepts can be summarized as three sets:

C=⟨H,S,K⟩

where:

H is the human environment
S is the set of interacting systems
K is the set of constraints

A more structured decomposition is:

H=⟨stakeholders,roles,capabilities,activities,organization,expectations,risks⟩
S=⟨systems,relationships,interfaces,semantics,dynamics,dependencies,environment,failures⟩
K=⟨maturity,criticality,resources,technology,operations,performance,data,security,law,organization,compatibility,time,quality,risk,irreversibility⟩

The architecture can then be evaluated within K while operating among H and S. The separate entity purpose defines what that architecture is intended to realize.


## Detailed documents

- [Human environment](human-environment.md) — stakeholders, roles, capabilities, activities, organizations, expectations, and risks.
- [Interacting systems](interacting-systems.md) — external systems, interfaces, semantics, dependencies, environment, and failures.
- [Constraints](constraints.md) — maturity, criticality, resource, technical, operational, data, security, legal, organizational, temporal, quality, and risk limits.
