# Definition fields

First line: `# <ID> <Title>`, exactly matching the index. ID contains no whitespace
or square brackets. Entity comes from the directory path; if repeated in content,
it must match. Identity fields must be known.

Use headings or labelled fields. Every field below is required. For an unresolved
value, write `Unknown` and identify the open question; never silently omit it or
treat it as settled. Resolving Unknown requires a version under the
[version rules](versioning.md), not a self-referential SHA or version-counter field.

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
