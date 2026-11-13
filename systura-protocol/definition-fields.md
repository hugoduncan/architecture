# Proposition definition fields

Every proposition definition must identify:

- **ID** — the proposition's stable identifier.
- **Entity of interest** — the system or other entity the proposition concerns.
- **Title** — an informative description of the proposition for search purposes.

The first line must be exactly `# <ID> <Title>`, matching the index. IDs must
contain no whitespace or square brackets. The entity of interest is supplied
by the definition's directory path; if also stated in the content, it must match
the path. These identity fields must be known.

The type-specific fields below are mandatory unless labelled optional. Use
Markdown headings or labelled fields to make them identifiable. A required
field whose value is unresolved must say `Unknown` and identify the open
question rather than be omitted. An unknown value records incompleteness;
it does not establish satisfaction, assessment results, or a settled choice.
Resolving an unknown value retains its logical ID but requires a new version.
Every requirement-definition content change also requires a new version.
Optional fields may be omitted. Follow the [version procedure](versioning.md) after
such changes; do not add a self-referential commit SHA or version counter to the
mandatory identity fields.

## Requirements

A requirement states something its subject must satisfy.

Each requirement definition needs:

- **Subject** — what must satisfy the requirement, within the entity of interest.
- **Required outcome or constraint** — the obligation to be satisfied.
- **Rationale/source** — why the requirement exists and, when known, where it
  comes from.
- **Satisfaction criterion** — an observable condition or check for determining
  whether the requirement is satisfied.

Assumptions and related propositions are optional.

## Decisions

A decision records a choice governing development or the system.

Each decision definition needs:

- **Subject** — what the choice governs, within the entity of interest.
- **Alternatives** — the options considered.
- **Chosen alternative** — the selected option.
- **Rationale** — why that option was selected.
- **Consequences** — expected benefits, costs, limitations, and trade-offs;
  distinguish expectations from observed outcomes.

Commitment, confidence, affected qualities, assumptions, and decisions on
which the choice is conditional are optional.

Resolving an `Unknown` value retains the proposition ID, including selecting an
initially unknown alternative, but requires a new version. Changing an already
established value is governed by the [version rules](versioning.md).

## Qualities

A quality is a characteristic used to evaluate its subject. A quality definition
does not by itself impose a target or claim that a target has been achieved.

Each quality definition needs:

- **Subject** — what is evaluated, within the entity of interest.
- **Characteristic** — the property of interest.
- **Assessment method** — how the characteristic is assessed, including the
  relevant conditions and any measure, unit, or qualitative rubric used.

Preferred direction, related requirements or decisions, and assessment evidence
are optional. Required thresholds or targets belong in requirements.


## Evidence attachments

[Attachments](attachments.md) supply evidence, not omitted required fields or
governing rules. Attachment-only changes do not revise the proposition. Editing
evidence or links within the definition still follows the normal version rules.
