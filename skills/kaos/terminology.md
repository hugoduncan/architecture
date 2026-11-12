# KAOS terminology mappings

Apply the [shared vocabulary](../terminology.md). Retain KAOS meanings inside the
goal model; qualify them when exchanging requirements with other methods.
These mappings are local guidance, not ISO definitions of KAOS concepts.

| Method term | Meaning and mapping |
| --- | --- |
| Goal | Desired behavior or state at any abstraction level. A goal can motivate or express a requirement, but its name alone does not establish a precise obligation or approval. |
| KAOS requirement | Leaf goal assigned to a software agent. This is narrower than the ISO 29148 working meaning of requirement, which is not limited to software or leaf goals. |
| KAOS expectation | Leaf goal assigned to an environment agent. It is an external dependency relative to the software boundary; it may be a system-level or supplier requirement at another boundary. Record scope and source rather than downgrading it to an assumption. |
| Agent | Responsible active software, human, device, or external-system element. Not synonymous with stakeholder; software agents are not stakeholder persons or organizations. |
| Domain property | Descriptive fact or law, distinct from a desired outcome or externally imposed restriction. Preserve evidence and uncertainty. |
| Object / attribute | KAOS domain-model constructs. Define properties of the modeled entity separately from requirement metadata such as priority or status. |
| Refinement / assignment | Can support requirements derivation and allocation once mapped to the requirements set. Goal, operation, obstacle, and evidence links are broader model links, not all requirements traceability. |

State both the system-of-interest and software boundaries. A human or device
outside the software can still be inside the system-of-interest. Keep the KAOS
requirement/expectation classification alongside any wider allocation level.

Check requirement well-formedness and set consistency as requirements verification;
check fit to stakeholder intent as requirements validation. Refinement proofs
establish stated model obligations under assumptions, not implementation
verification or intended-use validation. Record each evidence claim separately.
