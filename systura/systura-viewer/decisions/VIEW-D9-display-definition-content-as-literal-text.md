# VIEW-D9 Display Definition Content as Literal Text

Revision: 1

## Subject

Definition rendering in the Systura viewer.

## Alternatives

- Display definition content as literal text.
- Render sanitized Markdown.
- Embed authored HTML.

## Chosen alternative

Display CLI-provided definition content as text, not HTML. Do not interpret authored
markup as executable content or active links. Use structured CLI relationship data
for relationship navigation, not links parsed from the definition content.

## Rationale

Literal text preserves the supplied content with a small, non-executable rendering
boundary. It supports definition inspection without allowing authored markup to
run scripts or request external resources.

## Consequences

A smaller rendering boundary is an expected benefit, not a measured result.
Markdown formatting remains visible rather than rendered. Users navigate model
relationships through the separate structured relationship controls.

This choice contributes to local safety and offline use but does not replace
service request validation, packaged asset delivery, or network verification.
Rendering tests do not establish complete exploration, safety, or offline support.
The Addresses links identify intended contributions and remain unassessed and
unpinned; no requirement satisfaction is inferred.

## Relationships

- Addresses: [VIEW-R2 — Explore Propositions Without Losing Context](../requirements/VIEW-R2-explore-propositions-without-losing-context.md)
- Addresses: [VIEW-R13 — Keep Local Repository Operations Safe](../requirements/VIEW-R13-keep-local-repository-operations-safe.md)
- Addresses: [VIEW-R20 — Operate Locally Without Hosted Dependencies](../requirements/VIEW-R20-operate-locally-without-hosted-dependencies.md)
