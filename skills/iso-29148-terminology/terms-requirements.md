# Requirements, information, and assurance

The entries below are concise paraphrases with selected qualifications.
Application cautions are separate guidance.

## Properties and information

| Term | Paraphrased meaning and selected qualifications |
| --- | --- |
| Attribute | An inherent property or characteristic of an entity that people or automated means can distinguish qualitatively or quantitatively. Distinguish inherent characteristics from assigned characteristics. |
| Baseline | A configuration-item version formally approved, designated, and fixed at a particular point in its lifecycle, independent of the medium holding it. |
| Business requirements specification | An organized collection of business or mission requirements, covering the problem or opportunity, concepts, required solution conditions, and relationship to the external environment. |
| Condition | A measurable qualitative or quantitative attribute specified for a requirement that identifies the circumstances or event in which that requirement applies. |
| Constraint | An externally imposed restriction affecting a system, its design or implementation, or the process for developing or modifying it. It can restrict or alter the available design choices. |
| Derived requirement | A requirement inferred or deduced as requirements are collected and organized into a particular system configuration and solution. Higher-level requirements can be its parents; the derived requirement is their child. |
| Document | An individually identified information unit intended for human use. It can be an information item or part of a larger one, on paper or electronically; the term does not exclude model-based documentation. |
| Information item | A distinct body of information produced, retained, and delivered for human use. |
| Requirement | A statement expressing a need together with its associated constraints and conditions. Requirements can occur at different system levels and concern a system, software, service, or other item of interest. Expression should be precise and unambiguous. |
| Software requirements specification | An organized collection of essential requirements for software and its external interfaces, including functions, performance, design constraints, and attributes. |
| Stakeholder requirements specification | An organized collection of stakeholder requirements and their relationship to the external environment, including characteristics, context, concepts, constraints, and priorities. |
| System requirements specification | An organized collection of requirements for a system, its operational environments, and external interfaces, including functions, performance, design constraints, and other attributes. |

## Requirements activities and evidence

| Term | Paraphrased meaning and selected qualifications |
| --- | --- |
| Requirements elicitation | Proactive discovery and documentation of customer and end-user needs through systematic techniques, such as structured surveys or prototypes. |
| Requirements engineering | An interdisciplinary function connecting acquirer and supplier domains to establish and maintain requirements for a system, software, or service. Its activities include discovery, analysis, verification, validation, communication, documentation, and management. |
| Requirements management | Lifecycle activities for identifying, documenting, maintaining, communicating, tracing, and tracking requirements for a system, product, or service. |
| Requirements traceability | Identifying and recording the upward derivation paths and downward allocation or flow-down paths within a requirements set. A child can derive from more than one parent. |
| Requirements traceability matrix | A structured information artifact connecting requirements to higher-level requirements or needs, or to lower-level implementation. |
| Requirements validation | Confirmation that individual requirements and the requirements set describe the right system according to stakeholder intent. |
| Requirements verification | Examination confirming that requirements, individually and collectively, are well-formed. This includes reviewing good-requirement characteristics and the organization of the set. |
| Validation | Confirmation using objective evidence that requirements for a particular intended use or application have been satisfied. In a system lifecycle, the concern includes confidence in achieving intended use, goals, and objectives. |
| Verification | Confirmation using objective evidence that specified requirements have been satisfied. In a system lifecycle, a product is compared with its required characteristics, which can include requirements and design descriptions. |

## Application cautions

- **Condition versus constraint:** applicability circumstances are not the same
  as imposed restrictions on the solution or development process.
- **Requirement:** do not drop its associated conditions and constraints when
  simplifying wording. A bare desired capability may omit essential meaning.
- **Baseline:** a saved version or Git commit is not automatically formally
  approved or designated as a baseline.
- **Attribute:** this term is broader than administrative requirement metadata.
- **Traceability:** the definition here describes derivation and flow-down
  within requirements. Broader project links to code, tests, decisions, and
  evidence are useful, but should not replace that scoped definition.
- **Requirements verification/validation:** the object is the requirements
  artifact, not necessarily the implemented system. Preserve the distinction
  from the general verification/validation entries.
- **Specifications:** structured information need not imply a separate file for
  every specification type. Do not infer an artifact-format rule from a term.
