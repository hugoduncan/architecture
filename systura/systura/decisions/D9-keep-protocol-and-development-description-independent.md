# D9 Keep Protocol and Development Description Independent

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

Maintain an independently complete protocol in `systura.md` and supporting files
under `systura-protocol/`, and an independently complete development description
under `systura/`. Readers may follow links within either representation, but need
not consult the other to supply missing rules, choices, or field definitions.

Make the protocol usable outside this repository with only `systura.md` and
`systura-protocol/`. Specify terms, records, formats, operations, preconditions,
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

The protocol representation now states adopting-repository prerequisites and paths,
self-contained version/review/maintenance operations, event persistence, and reporting
contracts. Script-specific invocations and protocol-design history are excluded;
the former prototype narrative is retained as development evidence. Required adopter
rationale fields remain specified.

An isolated-copy check verifies internal document links and the absence of local
script paths. This is bounded documentation evidence, not an independent implementation
interoperability test or a successful appropriateness assessment. No runtime behavior
or existing review judgment was changed.

## Relationships

- Addresses: [R0 — Record System Develepmont as First Class Entities](../requirements/R0-record-system-develepmont-as-first-class-entities.md)
- Addresses: [R5 — Preserve Independent Completeness](../requirements/R5-preserve-independent-completeness.md)
- Addresses: [R17 — Make Protocol Standalone and Mechanistic](../requirements/R17-make-protocol-standalone-and-mechanistic.md)
- Affects: [Q1 — LLM Context Usage](../qualities/Q1-llm-context-usage.md)
- Affects: [Q2 — Maintenance Cost](../qualities/Q2-maintenance-cost.md)
