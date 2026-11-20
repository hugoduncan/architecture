# Plan

1. [018-independent-entity-model-protocol](open/018-independent-entity-model-protocol/design.md)
   — define Systura Entities for multiple purpose-bounded entity models with
   lifecycle independent of Systura Decisions. Selected: short semantic model IDs,
   full prefixed entity IDs, local links/vocabulary, and explicit membership rules.
   Whole-model material revisions follow the Decisions pattern: revision numbers,
   pending edits, and retained Git occurrences for exact content. Meaning-based
   materiality, whole-model retirement/restoration, and Decisions-style retrieval
   rules are selected. Replica integration requires explicit review and stops on
   identity/material allocation conflicts. ID-at-model-revision citations use separate
   exact-commit context; model links remain bare full IDs. EM-D11 selects Markdown
   definitions and derived indexes under `systura/entities/`, with whole-model
   archive placement. EM-D12 selects exact TSV columns; EM-D13 selects model/entity
   fields; EM-D14 selects typed vocabulary sections and EM-D15 selects headed
   relationship entries. EM-D16 selects exact token/path grammar; EM-D17 selects
   external repository context without mandatory encoding. EM-D18 closes the initial
   six-relation set; EM-D19 selects scoped read-only discovery and EM-D20 selects
   preview/apply maintenance. EM-D21 separates validation categories and evidence.
   EM-D22 selects the publication approach. Next: consolidate standalone rules and
   examples, then review requirement/acceptance coverage. Task 017 closed as superseded,
   not as implemented. Family naming is selected; tool implementation remains
   outside the completed design work.

2. [021-separate-approval-policy-from-decisions-protocol](open/021-separate-approval-policy-from-decisions-protocol/design.md)
   — move authorization and confirmation policy out of Systura Decisions while
   preserving explicit review judgments, validation, and pending-state semantics.
   Keep existing tool and workflow gates as local policy. Design and execution
   artifacts are ready; implementation has not started.

Closed tasks are in [closed/](closed/).
