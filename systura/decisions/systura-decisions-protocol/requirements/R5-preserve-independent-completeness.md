# R5 Preserve Independent Completeness

Revision: 1

## Subject

The Systura protocol and its description of its own development.

## Required outcome or constraint

Maintain two independently complete representations of the same Systura design:

- The protocol in `systura-decisions-protocol.md` and `systura-decisions-protocol/` specifies the rules needed
  to author, retrieve, relate, and evolve Systura records without consulting the
  development description.
- The development description in `systura/decisions/` records its requirements, choices,
  rationale, consequences, and quality assessment methods without consulting the
  protocol to supply missing rules or chosen-design details.

Internal supporting files are permitted within each representation. Neither
representation takes precedence over the other; discrepancies require explicit
reconciliation. Completeness is relative to these roles and the recorded design,
not a claim that every development concern is known or captured. Explicit unknowns
must remain visible rather than being silently supplied from the other representation.

## Rationale/source

The user explicitly requires independent completeness. Each representation must
be usable on its own: the protocol for use of Systura, and the development
description for understanding and evaluating its design. This is a constraint,
not merely an incidental consequence of the chosen documentation structure.

## Satisfaction criterion

- Given only the protocol representation, a reader can determine the specified
  record types, required fields, storage and index conventions, relationship
  semantics, and identity/lifecycle rules without consulting `systura/decisions/`.
- Given only the development description, a reader can determine those same
  chosen-design details and their recorded requirements, rationale, consequences,
  and quality assessment methods without consulting the protocol.
- Review corresponding rules in both representations at the same repository
  revision. They agree in meaning; any unresolved discrepancy is identified as
  a failure of this requirement, not resolved by assuming one takes precedence.

These checks require content review; resolving links or matching headings alone
cannot establish independent completeness or agreement.
