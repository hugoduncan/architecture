# Adopted publication approach

EM-D22 selects a standalone entry at systura-entities-protocol.md and linked subject
pages under systura-entities-protocol/. The entry, eleven subject pages, and examples now exist.
The [coverage matrix](../acceptance-coverage.md) and [closure review](../closure-review.md)
record acceptance evidence; publication alone does not establish satisfaction.

## Structure and authority

Subject pages: model-boundary.md, entity-semantics.md, record-fields.md, vocabulary.md,
relationships.md, storage-and-indexes.md, identifiers-and-references.md,
revisions-and-lifecycle.md, retrieval-and-discovery.md, maintenance.md, validation.md,
and supporting examples under examples/.

The entry supplies purpose/scope/authority, model/entity orientation, an operation
reading table, and implementation/compatibility limits. Keep pages small and linked.

Protocol documents govern use; Decisions records explain requirements/choices;
task artifacts retain process and verification evidence. systura/entities/ is model
data storage, not specification storage. State rules directly, without requiring
EM-D records, tasks 017/018, or Decisions implementation details. Retain rationale
and history in their existing locations.

## Publication pass

1. Consolidate EM-D1 and EM-D3–EM-D21 plus retained entity/link semantics from task 017.
2. Check consistency/completeness. Resolve editorial duplication; surface governing
   conflicts/gaps for decisions rather than silently inventing semantics.
3. Provide standalone examples for FCA/KAOS alternatives with distinct full IDs,
   two composition views, Python/JavaScript/Clojure abstractions (class/method,
   record/protocol, map/functions), unrealised entities, justified shared contracts,
   rename/material change/retire/restore, citations and missing history, and negative
   identity-collision/local-target/record cases.
4. Produce a task-level matrix linking EM-R1–EM-R3 and every acceptance criterion
   to specification sections and example evidence. Separate structural checks,
   semantic review, and unresolved findings.
5. Update entry points and working state after documents exist. Do not claim an
   implemented store, parser, CLI, viewer, or generator.

Publication means writing this repository's specification, not a separate model
publication operation. Defer task closure and affirmative Addresses review until
after specification review. Cross-protocol embedding stays outside this pass.
