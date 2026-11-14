# Definition fields

First line: `# <ID> <Title>`, exactly matching the index. ID contains no whitespace
or square brackets. Entity comes from the directory path; if repeated in content,
it must match. Identity fields must be known.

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
