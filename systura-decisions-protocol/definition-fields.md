# Definition fields

First line: `# <ID> <Title>`, exactly matching the index. ID contains no whitespace
or square brackets. Model comes from the directory path. Optional grouping
declarations must match it; see below. Identity fields must be known.

Directly below the heading, separated by blank lines, require exactly one
`Revision: N` metadata line. N is a positive decimal integer without leading zeroes;
new propositions start at 1. It identifies a material revision, not byte-identical
text. Do not treat matching numbers as proof that materiality review occurred.
[Version rules](versioning.md) govern allocation and change classification.

Use headings or labelled fields. Every field below is required. For an unresolved
value, write `Unknown` and identify the open question; never silently omit it or
treat it as settled. Review Unknown resolution for materiality: supplying governing
meaning requires revision/replacement; completing non-governing metadata may retain
the revision. Required identity/revision metadata cannot be Unknown.

| Type | Required fields and meaning |
|---|---|
| Requirement | **Subject:** what must satisfy it. **Required outcome or constraint:** obligation. **Rationale/source:** why it exists and known source. **Satisfaction criterion:** observable satisfaction check. |
| Decision | **Subject:** what the choice governs. **Alternatives:** options considered. **Chosen alternative:** selected option. **Rationale:** why selected. **Consequences:** benefits, costs, limits, trade-offs; distinguish expected from observed. |
| Quality | **Subject:** what is evaluated. **Characteristic:** property evaluated. **Assessment method:** procedure, conditions, measures/units or qualitative rubric. |

A requirement states an obligation; a decision records a governing choice; a quality
defines evaluation, not a target or achievement. Put required thresholds in requirements.

Optional: requirement assumptions/related propositions; decision commitment,
confidence, affected qualities, assumptions/conditional decisions; quality preferred
direction, related propositions, and assessment evidence. Declared relationships
use the [relationship grammar](relationships.md).

[Attachments](attachments.md) supply evidence only, never missing required fields.

## Optional model declaration

The directory determines model membership; Subject states what the proposition
concerns. No grouping field is required. Prefer `Model`; retain `Entity` as a
supported legacy source label, including in archived and retained definitions.
This source compatibility does not permit legacy `entity` keys in current results.

Recognize exactly these labels outside fenced code, indented code, and block quotes:

- An unindented ATX heading of level 2–6 containing only `Model` or `Entity`,
  with optional trailing spaces. Its value is the single nonblank line before
  the next heading of any level or end of file. Blank lines may surround it;
  additional nonblank lines make the declaration invalid.
- An unindented line `Model: value`, `**Model:** value`, or `**Model**: value`,
  and the corresponding forms with `Entity`. A single `- ` list prefix is
  permitted. The complete remainder is the value; continuation lines and trailing
  comments are not supported value syntax.

Trim surrounding spaces and tabs; permit one pair of backticks around the value.
Compare the complete value with the directory component, with case preserved.
Do not interpret paths, links, or prefixes as aliases. Empty, `Unknown`, multiple,
or malformed values are invalid. Tools report `invalid-catalog` with the definition
and declaration line. Unsupported Markdown variants are not alternative field forms.

Every recognized declaration must match, including repeated declarations or both
labels in one definition. Neither label takes precedence. The second index column
must independently match the path. Ordinary prose, Subject text, inline mentions,
and longer headings such as `## Entity behavior` do not declare model membership.
Put discussion of an actual entity under Subject or another descriptive heading.
