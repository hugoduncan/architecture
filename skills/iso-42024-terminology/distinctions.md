# Application distinctions

Locally authored guidance and examples based on the working paraphrases.
These are not quotations, additional ISO definitions, or compliance tests.

## Architecture, architecting, design, and description

- **Architecture:** the entity's fundamental concepts and essential properties
  in context, not merely a drawing or document.
- **Architecting:** the activity concerned with that architecture.
- **Architecture design:** the information for creating, changing, or
  understanding the architecture.
- **Architecture information package:** a work product carrying that design
  and supporting information for further work.
- **Architecture description:** a purpose-specific expression of architecture.

Example: a service's isolation boundaries and essential fault-containment
properties concern its architecture. Analysing and selecting those boundaries
is architecting. The resulting design information can be carried in an
information package and expressed in a description for operations staff.
Changing that description alone does not establish a change to the running
service. Nor does the absence of documentation establish absence of architecture.

Do not force one file per concept: distinctions concern meaning and role,
not mandatory document layouts.

## Architecture design and solution design

Architecture design supplies information about the architecture; engineering
elaborates it into solution design with implementation particulars. The
corresponding information packages carry those designs for subsequent work.
A solution description expresses the solution entity.

Example: isolation and recovery boundaries can inform the architecture design;
implementation-specific deployment settings can elaborate the solution design.
Do not classify every configuration decision as non-architectural: significance
depends on the entity and its scope, not the file type or programming level.

## Architecting principle and architecture principle

Ask what is governed: **the architecting effort**, or **the architecture and
realisation of the entity**?

Example: “make stakeholder concerns explicit when evaluating alternatives”
guides architecting. “isolate tenant data across all processing paths” can be
a project architecture principle. These examples are not prescribed ISO rules.

## Entity of interest, solution entity, environment, and context

State the entity boundary before using these terms. The solution entity adds
entities needed to sustain the entity of interest over its life. Environment
names external circumstances potentially relevant to a domain; context selects
those bearing on the particular entity.

Example: a service may be the entity of interest, with support and deployment
capabilities considered in the solution entity. Applicable regulation belongs
in its context. Whether a hosting platform is internal or external depends on
the chosen boundary; do not assign it universally.

An **enterprise** here is an undertaking, not necessarily a corporation. A
**system** can include people and services as well as software and equipment.

## Concern, perspective, aspect, and dimension

- **Concern:** what matters to or affects a stakeholder.
- **Stakeholder perspective:** the lens used to consider the entity.
- **Aspect:** a facet of the entity selected for examination.
- **Dimension:** a coherent grouping of aspects.

Example: an operator may approach a service through an operational perspective,
be concerned about recovery time, and examine its recovery behaviour. These
are related, not interchangeable. Do not convert a concern into a quantified
requirement without a separate decision and supporting evidence.

## Viewpoint, view, model, and metamodel

A **viewpoint** supplies conventions; a **view** is an expression addressing
concerns under those conventions. A **model** represents entities; a
**metamodel** specifies the modelling concepts and their relationships.

Example: conventions for showing dependencies and interpreting arrow direction
belong to a viewpoint. A service-specific dependency view applies conventions.
A model of those dependencies uses concepts such as service and dependency;
a metamodel specifies those concepts and permitted relations. Diagram colours
alone are concrete notation, not a complete abstract syntax.

## Framework, reference architecture, and reference model

A framework establishes architecture-work conventions and practices. A
reference architecture provides a shared architectural approach. A reference
model supplies a reusable representation for recurring situations. They can
support each other but do not become equivalent through reuse.

## Life cycle phase, stage, and life history

A phase groups focused activities; a stage marks evolutionary progress toward
an achievement milestone. Life history records actual phase occurrences,
possibly grouped into overlapping actual stages. Life cycle covers the entity
from conception to the end of existence.

Example: analysis activities may recur during multiple stages. A record of
what actually happened is life history, not just the planned lifecycle model.
Do not assume every phase occurs once, that stages cannot overlap, or that
phase and stage are interchangeable labels.
