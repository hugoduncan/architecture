# Identifier and path decision

## 16. Restrict identifiers and managed paths (EM-D16)

- **Subject:** ID, key, directory-token, and managed-path grammar.
- **Alternatives:** Restricted ASCII/exact paths; arbitrary Unicode tokens; automatic
  normalization of invalid inputs.
- **Chosen alternative:** Model IDs use `[A-Z][A-Z0-9]*`; local IDs, vocabulary keys,
  and model-directory names use `[a-z][a-z0-9]*(?:-[a-z0-9]+)*`, matched in full.
  Split full entity IDs at the first hyphen. Compare exactly, without lowercasing
  or normalization; preserve existing identity and namespace rules. Reserve archived
  for the lifecycle container. Follow fixed storage filenames and depth. Catalog
  paths are repository-root-relative with /, exact case/spelling, and no absolute,
  backslash, empty, dot/dot-dot, query, or fragment forms. No symlink components.
  Entity filenames match their full ID plus .md. Historical checks use that state.
- **Rationale:** The user adopted unambiguous tokens for references and filenames,
  while retaining normal Unicode prose and names.
- **Consequences:** No silent target substitution. Names still meet TSV constraints;
  source locators remain descriptive, not managed paths or access instructions.
  Repository identification and operation details remain open. No new software
  component, parser, or store is created.
