# EM-D16 — Identifier and path grammar

2026-11-19: The user adopted and authorized committing ASCII token grammars and
exact managed paths. Recorded EM-D16 at revision 1. Model IDs retain their selected
uppercase grammar; local IDs, vocabulary keys, and model-directory names use the
selected lowercase grammar. Full entity IDs split at the first hyphen. No silent
case conversion or path normalization. Reserved archived placement, exact filenames,
fixed layout depth, and rejection of unsafe or symlinked path components are explicit.

Updated design, examples, decisions, steps, family guidance, and orientation. Moved
the retained entity-content section to a linked design detail to keep the entry
small; its meaning is unchanged. EM-D15 receives only navigation to EM-D16 and retains
revision 1. EM-D16 adds unassessed Addresses links to EM-R2 and EM-R3; no existing
pin changes. No parser, store, or software component is created.

Catalog validation and regenerated relationship-index checks pass: 175 records,
436 edges, and 148 incomplete pins. Local Markdown targets and whitespace checks
pass. Design cases cover valid/invalid tokens, prefix splitting, typed namespaces,
reserved names, exact paths, unsafe components, parent symlinks, historical state,
Unicode names, and descriptive source locators. These are design checks, not parser
or filesystem conformance tests or complete requirement satisfaction.

External repository identification will be proposed after this commit, as requested;
it is not adopted by this decision. Extensions and operation details remain open.
