# Implementation

## 2026-11-13 — scope and approach

Proceeding with the user-approved typed-link/derived-index recommendation.
Existing Systura files are untracked user work; preserve their unrelated content
and do not commit without instruction. Implementation plan precedes code changes.

## 2026-11-13 — implementation and verification

Added relationship syntax/semantics in systura/relationships.md and linked it from
the protocol (both under 1,000 words). Added R3/R4 and D4/D5; indexed all eleven
propositions. D1, D2, and R2 now expose their existing rationale/quality links as
typed assertions. No unrelated old decision/quality field migration was made.

scripts/systura_relationships.py provides build/check with --root. It validates
active and archived proposition indexes, identity/location and index coverage,
strict relationship sections, target IDs/titles/paths, relation endpoint types,
and duplicate edges. The sorted derived index includes historical edges without
inference or duplicated status. Build validates before atomic replacement; check
is read-only. Generation is manual, not installed in CI or a Git hook.

Verification: Python 3.14.6, 14/14 standard-library unittest cases passed (real temp
files, no mocks). Covered incoming/outgoing discovery, deterministic generation,
empty graphs, invalid metadata/links/labels/types, duplicate IDs/edges, unindexed
records, fenced examples, read-only CLI freshness checks and failure preservation,
and retirement/restoration preserving incoming/outgoing edges. Repository build
and check report 12 relationships. Python 3.10 minimum is specified but not tested
on that interpreter. No quantitative context-saving claim or general Markdown/
proposition-field validation is made.
