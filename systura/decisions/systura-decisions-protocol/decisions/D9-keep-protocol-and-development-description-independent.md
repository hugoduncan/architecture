# D9 Keep Protocol and Development Description Independent

Revision: 1

## Subject

Independent completeness and content boundaries of the Systura protocol and its
description of its own development.

## Alternatives

- Let the protocol supply details omitted from the development description.
- Let development records supply rules omitted from the protocol.
- Maintain independently readable representations that still rely on originating-
  repository context or mix protocol mechanisms with their design rationale.
- Maintain a standalone mechanistic protocol and an independently complete
  development description containing requirements, choices, and design reasoning.

## Chosen alternative

Maintain an independently complete protocol in `systura-decisions-protocol.md` and supporting files
under `systura-decisions-protocol/`, and an independently complete development description
under `systura/decisions/`. Readers may follow links within either representation, but need
not consult the other to supply missing rules, choices, or field definitions.

Make the protocol usable outside this repository with only `systura-decisions-protocol.md` and
`systura-decisions-protocol/`. Specify terms, records, formats, operations, preconditions,
state transitions, validation, outcomes, and limits within that representation.
State prerequisites explicitly; prescribed paths and Git operations refer to the
adopting repository. Originating-repository scripts, history, tasks, working memory,
and conversations must not supply missing rules. Named tools and examples may
illustrate behavior but must not substitute for its specification.

Keep protocol exposition mechanistic. Place explanations of protocol-design
rationale, alternatives, trade-offs, and development history in the development
description, not in the protocol representation. Continue to specify proposition
rationale fields: this boundary excludes rationale for the protocol's mechanisms,
not rationale recorded by adopters in their own propositions.

Separate adoption and descriptive orientation into `systure-README.md`, not the
protocol. The README is not a third authority for operational rules. Keep only rules
needed by the adopting repository in `systura-decisions-protocol.md` and its detail documents; exclude
protocol-maintainer instructions, implementation status, and design-evaluation material.

Use a short operational entry point with task-specific detail links. State rules
concisely in one primary location and load details only when applicable. Preserve
all required meanings and safeguards; do not use cryptic compression or move required
behavior into the README. This clarifies the existing mechanistic boundary rather
than selecting a different record, version, or review mechanism.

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

R17 requires independence from the broader originating-repository context and
mechanistic exposition. A self-contained behavioral specification allows the
protocol to be applied without reconstructing this project's implementation or
history. Keeping design reasoning in the development description separates
instructions for use from explanations of how the design was selected.

## Consequences

Some details are intentionally repeated, including field definitions and
relationship syntax. Changes require cross-review, increasing maintenance cost
and creating drift risk. Each representation can be read and evaluated without
loading the other. No automated equivalence check or precedence rule is introduced.

The protocol needs isolation review as well as cross-representation review.
Repository-local commands cannot serve as the only definition of required behavior;
their behavior must be specified independently. Historical and explanatory material
must be kept outside the protocol representation. Protocol readers will not receive
the design rationale there; readers evaluating the design use the development
description. No packaging format or new tooling implementation is selected here.

## Implementation status

`systure-README.md` now contains adoption, orientation, implementation guidance,
maturity, and evaluation guidance. The protocol entry point routes operation-specific
reads; definitions, evidence, review guidance, and relationship rules are condensed.
Protocol-maintainer exposition and repeated acceptance narratives are excluded;
operational rules remain within the protocol. Required adopter rationale fields remain.

Word counts and isolated link checks measure document size and packaging only, not
LLM token savings, independent interoperability, or a successful appropriateness
assessment. No runtime behavior or existing review judgment was changed.

## Baseline review status

Reviewed pins use committed target baseline 1; unpinned reviewable links remain
unassessed. See [scoped findings](../../baseline-adoption/INDEX.md).
No material source change or archived-choice reactivation is implied.

## Relationships

- Addresses: [R0@1 — Record System Develepmont as First Class Entities](../requirements/R0-record-system-develepmont-as-first-class-entities.md)
- Addresses: [R5@1 — Preserve Independent Completeness](../requirements/R5-preserve-independent-completeness.md)
- Addresses: [R17@1 — Make Protocol Standalone and Mechanistic](../requirements/R17-make-protocol-standalone-and-mechanistic.md)
- Affects: [Q1 — LLM Context Usage](../qualities/Q1-llm-context-usage.md)
- Affects: [Q2 — Maintenance Cost](../qualities/Q2-maintenance-cost.md)
