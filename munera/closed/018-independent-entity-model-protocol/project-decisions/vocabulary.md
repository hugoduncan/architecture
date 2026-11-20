# Vocabulary format decision

## 14. Use model-local vocabulary sections (EM-D14)

- **Subject:** Vocabulary format and resolution of kind labels/decomposition keys.
- **Alternatives:** Separate typed local sections; one namespace; external authority
  or independent vocabulary revisions.
- **Chosen alternative:** Heading `# <model-id> Vocabulary`; exactly one Kind labels
  section then one Decomposition keys section. Entries are level-three key headings
  with substantive prose; sections may be empty. Keys are case-sensitive and unique
  within category/model, with same spelling across categories allowed. Resolve uses
  against their category in the same model occurrence. Unused entries are allowed;
  Unknown-only entries are not. No frontmatter, alternate forms, or vocabulary
  revision; fenced examples are not declarations. Local meaning governs even when
  external sources are cited. Apply EM-D6 to changes and explicitly review key renames.
- **Rationale:** The user adopted typed local namespaces for existing vocabulary uses
  without global key uniqueness or shared mutable authority.
- **Consequences:** Definition presence does not assign labels or assert membership.
  Labels do not choose schemas or permissions. Relationship entries, exact token/path
  grammar, and operation details remain open. The existing vocabulary component is
  refined; no parser or software component is implemented.
