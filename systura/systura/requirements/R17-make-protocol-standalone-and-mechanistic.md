# R17 Make Protocol Standalone and Mechanistic

## Subject

The protocol representation in `systura.md` and `systura-protocol/`.

## Required outcome or constraint

The protocol representation must stand alone outside the context of this
repository. A reader given only that representation must be able to understand
and apply its specified mechanisms without consulting this repository's development
propositions, tasks, working memory, conversation history, scripts, or Git history
to supply missing rules or meanings.

Describe the protocol mechanistically: define its terms, records, formats,
operations, preconditions, state transitions, validation rules, outcomes, and
limits. Do not explain why its mechanisms were selected or include design
rationale, alternative evaluations, trade-off arguments, or development history.
Those explanations belong in the independent development description.

Internal supporting documents are permitted within the protocol representation.
State prerequisites and interpret prescribed storage paths relative to the adopting
repository, not this repository. Named tools or examples must not substitute for
the specification of required behavior. This does not prohibit requiring Git or
using an adopting repository's history as part of the specified mechanisms.

The exclusion of protocol-design rationale does not remove rationale fields from
the proposition format: the protocol must still specify required fields and their
meaning, including fields used to record an adopter's own design rationale.

## Rationale/source

The user requires a protocol that stands alone outside this repository and
describes how it works without explaining the rationale for the way it works.
This extends R5's independence from the development description to independence
from the broader originating-repository context, and constrains the protocol's
expository content rather than the content of adopting projects' propositions.

## Satisfaction criterion

- Give a reader only `systura.md` and `systura-protocol/` in a separate context.
  The reader can determine the specified formats, operations, prerequisites,
  state changes, checks, and failure behavior without other originating-repository
  artifacts supplying missing details.
- Review all protocol links, paths, examples, tool references, and history
  references. Internal references resolve within the representation; prescribed
  paths and Git operations have explicit adopting-repository meaning. No required
  behavior is specified solely by an unavailable script or repository artifact.
- Review the entire protocol representation. It states mechanisms and their
  scope and limits, but does not explain their design rationale, rejected
  alternatives, trade-offs, or development history.
- Required proposition rationale fields remain specified. Their presence is not
  treated as permission to include rationale for the protocol's own mechanisms.

These are content-review criteria. Recording this requirement does not establish
that the existing protocol satisfies it.

## Relationships

- Related to: [R5 — Preserve Independent Completeness](R5-preserve-independent-completeness.md)
