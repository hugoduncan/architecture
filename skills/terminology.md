# Shared requirements and architecture vocabulary

Apply this guidance across the method skills. It uses the working paraphrases in
[ISO 29148 terminology](iso-29148-terminology/SKILL.md) (2018) and
[ISO 42024 terminology](iso-42024-terminology/SKILL.md) (DIS, not a verified final
edition). These local mappings are not normative definitions or a conformance
assessment. Method-specific terms retain their meanings; qualify them when they
differ from the shared vocabulary. For exact wording, consult the stated standard.

## Scope and context

- **Entity of interest:** the subject of architecting or engineering. Use
  **system-of-interest** when that subject is a system; it can include people,
  services, equipment, and software. State its boundary rather than assuming
  it is identical to the software under development.
- **Environment:** external entities and circumstances potentially relevant to
  a domain. **Context:** those relevant to the particular entity. A software
  environment can include elements inside a wider system-of-interest.
- **Stakeholder:** identify the person, role, or organization and their interest
  in the subject. Users and operators are stakeholder roles, not synonyms for
  all stakeholders. A method's agent or actor is not automatically a stakeholder.
- **Concern:** what matters to or affects a stakeholder. A **stakeholder
  perspective** is a way of considering the entity, not an architecture viewpoint.
- **Life cycle:** the entity's existence from conception to its end. A **life
  cycle phase** groups focused activities; a **life cycle stage** marks
  evolutionary progress toward a milestone. A workflow step or business-process
  segment is not automatically either.

## Requirements and evidence

- **Requirement:** a statement expressing a need with its associated constraints
  and conditions. Preserve scope, source, allocation, and proposal/approval status.
  Goals, events, concerns, scenarios, and design options are not automatically
  requirements. They can supply evidence for eliciting or expressing them.
- **Condition:** circumstances or an event specifying when a requirement applies.
  **Constraint:** an externally imposed restriction on the system, solution, or
  development process. Record its source. Keep analytical restrictions and
  candidate design choices distinct from imposed system constraints.
- **Attribute:** a distinguishable property or characteristic of an entity.
  Administrative metadata and method-specific mathematical attributes need explicit
  labels; neither exhausts this meaning.
- **Requirements traceability:** derivation and allocation paths within a
  requirements set. Retain these separately from broader project links to
  concepts, groups, decisions, code, tests, and evidence.
- **Baseline:** a formally approved, designated, fixed configuration-item version.
  A saved model or comparison setup alone is not a baseline.
- **Requirements verification:** check whether requirements are well-formed,
  individually and as a set. **Requirements validation:** check whether they
  express stakeholder intent for the right system.
- **Verification:** evidence that specified requirements are satisfied.
  **Validation:** evidence of suitability for the particular intended use.
  Name the object, reference, method, and evidence for either claim. Arithmetic
  or closure checks alone do not validate requirements or an architecture.
  Approval, review, verification, and validation are separate statuses.

## Architecture and representations

**Architecture** concerns fundamental concepts and essential properties embodied
in an entity in context. **Architecting** is the work concerned with it.
**Architecture design** is information for creating, changing, or understanding
that architecture; **solution design** elaborates implementation particulars.
An **architecture description** is a purpose-specific work product expressing
architecture, not the architecture itself. Absence of a description does not
establish absence of architecture.

A **model** represents entities under relevant conditions. An **architecture
view** addresses concerns through an architectural expression; an **architecture
viewpoint** supplies its conventions. A diagram, table, partition, or domain model
is not automatically an architecture view or a complete architecture description.
Candidate boundaries remain hypotheses until supported by relevant evidence.

Quality attributes, tactics, bounded contexts, aggregates, goals, and mathematical
constructs below are method or general engineering vocabulary, not additional
ISO definitions. Preserve local definitions and unresolved mappings rather than
forcing equivalent names onto different concepts.
