# D9 Keep Protocol and Development Description Independent

## Subject

Completeness of the Systura protocol and its description of its own development.

## Alternatives

- Let the protocol supply details omitted from the development description.
- Let development records supply rules omitted from the protocol.
- Maintain two independently complete representations.

## Chosen alternative

Maintain an independently complete protocol in `systura.md` and supporting files
under `systura-protocol/`, and an independently complete development description
under `systura/`. Readers may follow links within either representation, but need
not consult the other to supply missing rules, choices, or field definitions.

Neither representation takes precedence over the other. Review changes in both
and reconcile discrepancies explicitly rather than inheriting content silently.
Independence is completeness of each representation, not permission to describe
incompatible versions of Systura without explanation.

## Rationale

R5 records the user requirement that each representation be complete independently. The
protocol specifies use of Systura; the development description records its
requirements, choices, rationale, consequences, and qualities. Referencing an
external current specification as a substitute for a recorded choice would make
that choice's meaning change invisibly when the specification changes.

## Consequences

Some details are intentionally repeated, including field definitions and
relationship syntax. Changes require cross-review, increasing maintenance cost
and creating drift risk. Each representation can be read and evaluated without
loading the other. No automated equivalence check or precedence rule is introduced.

## Relationships

- Addresses: [R0 — Record System Develepmont as First Class Entities](../requirements/R0-record-system-develepmont-as-first-class-entities.md)
- Addresses: [R5 — Preserve Independent Completeness](../requirements/R5-preserve-independent-completeness.md)
- Affects: [Q1 — LLM Context Usage](../qualities/Q1-llm-context-usage.md)
- Affects: [Q2 — Maintenance Cost](../qualities/Q2-maintenance-cost.md)
