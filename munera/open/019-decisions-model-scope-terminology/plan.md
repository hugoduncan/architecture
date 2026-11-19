# Approach

This is task creation, not migration execution. D35 selects terminology; the user
must resolve public compatibility and historical-read behavior before code changes.

1. Inventory current grammar, indexes, CLI/schema producers, service/browser consumers,
   tests, skill copies, and maintained documentation. Separate actual entity meaning
   from the legacy grouping term. Read applicable requirements and prototype budgets.
2. Compare compatibility and retained-history options against preservation invariants.
   Record selected policies in project-decisions.md and refine design/plan before execution.
3. Establish before-change catalog and public-read baselines. Define focused positive,
   negative, and historical fixtures without requiring a complete per-clause test suite.
4. Coordinate supported producers and consumers under the selected contract. Update
   protocol and independent development description without silent meaning changes.
5. Verify catalog identity preservation, historical retrieval, maintenance, and viewer
   filtering. Run a terminology audit and the relevant bounded regression checks.
6. Record limits and actual evidence in implementation.md; update current orientation
   only when supported behavior changes. Decide closure after review.

## Risks and controls

- Blind text replacement: classify each use before editing.
- Mixed contracts: select rollout/compatibility before changing producers.
- Historical breakage: test retained-state reads without rewriting past commits.
- False model changes: compare logical metadata and revisions before/after.
- Scope creep: do not migrate directories, entity-model IDs, or decision lifecycles.
- Inconsistent docs: check the root protocol, skill copy, and independent model.

No additional software component is selected by this plan. Record any later
component creation as a Systura development choice.
