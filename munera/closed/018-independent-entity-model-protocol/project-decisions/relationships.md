# Relationship-entry decision

## 15. Use headed relationship entries (EM-D15)

- **Subject:** Authored source-owned relationships.
- **Alternatives:** Headings with prose; Decisions-style linked bullets; one-line
  conditions or independent relationship IDs.
- **Chosen alternative:** One unindented level-three heading per assertion, using
  exact lowercase relation token and bare full target ID, with a required key only
  for part-of. One ASCII space between tokens. Source is the containing entity.
  Prose supplies scope/conditions and is optional only when endpoints/relation
  suffice. Entries end at the next level-three heading or section end; level-one/two
  headings end Relationships. Fenced examples are not assertions. No general prose
  outside entries in that section. Existing link identities, actual local membership,
  typed decomposition keys, Part of cycle rules, and no inverse/transitive generation
  apply. Different conditions share one identity. Derive indexes from headings.
- **Rationale:** The user adopted full-ID headings and multi-line prose rather than
  duplicating names/paths or constraining conditions to one line.
- **Consequences:** No new relation meanings, extension scheme, entity revisions,
  or relationship IDs. Exact token/path rules, repository identifier encoding, and
  operation details remain open. No parser/store or new software component is created.
