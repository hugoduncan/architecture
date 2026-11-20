# Record-field decision

## 13. Use fixed Markdown model and entity fields (EM-D13)

- **Subject:** Model headers and common entity records.
- **Alternatives:** Fixed headings/sections; labelled fields or YAML frontmatter;
  kind-specific entity schemas or independent entity revisions.
- **Chosen alternative:** Model heading declares ID/name, followed by one model
  revision. Require Purpose, Subject, Scope, Membership criteria; Origin is optional.
  Entity heading declares full ID/name. Require Definition, Boundary, Identity
  rationale; Kind labels and Source locators are optional bullet lists, and
  Relationships is an optional source-owned section. No entity revision, duplicate
  model declaration, or editable lifecycle field. Use exact case-sensitive
  unindented level-two sections, at most once each, with substantive required content.
  Known IDs/names agree with indexes. Explicit unresolved questions are permitted,
  but Unknown-only definitions and uninterpretable identity/membership are not.
  No frontmatter or alternate field forms; fenced examples do not declare content.
- **Rationale:** The user adopted fixed fields for predictable structural checks and
  one language-independent entity record without mandatory data/behavior partition.
- **Consequences:** Labels do not choose schemas; source locators do not establish
  identity or access permission. Field presence is not semantic adequacy. EM-D14 selects vocabulary entries.
  Relationship entries, remaining key/local-ID/path rules, and operation details remain open. No parser, store, or new software component is implemented.
