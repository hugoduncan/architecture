# Decisions family storage layout

## Goal and source

The user requested a path migration after task 019. Use `systura/` as the
family directory, with Decisions storage under `systura/decisions/`. This makes
the protocol boundary visible without selecting an Entities storage format.

## Selected scope

- Rename `systura.md` to `systura-decisions-protocol.md` and
  `systura-protocol/` to `systura-decisions-protocol/`.
- Move Decisions catalogs, definitions, model guides, and supporting material from
  `systura/` into `systura/decisions/`. Keep `systura/INDEX.md` as the family index;
  provide Decisions-specific orientation within its new storage directory.
- Rename the Decisions protocol model from `systura` to
  `systura-decisions-protocol`: its destination is
  `systura/decisions/systura-decisions-protocol/`.
- Keep Decisions records about Entities in the Decisions branch. Record
  `systura/entities/` as a proposed location in task 018, not a selected layout,
  implemented store, or cross-protocol identity/link/lifecycle rule.
- Update current tools, tests, standalone skill packaging, agent/workflow guidance,
  indexes, navigation, and maintained documentation as one migration.
- Keep command names, product names, result marker `systura/2`, logical IDs,
  existing pins, and unrelated model names unchanged. No general migration command
  or live legacy write mode is required.

## Preservation and validity

Retained Git states must remain readable at their indexed original paths, with
original model metadata and exact content. The current reader must handle an old
HEAD/index and migrated working tree, and mixed old/new retained history. Historical
layout admission is required behavior, not a temporary current-write alias.
Reject malformed, ambiguous, and unsafe catalogs; do not silently select one of two
populated Decisions layouts. Entities content must not be parsed as Decisions.

Classify changed propositions under Systura revision rules. Mechanical location and
navigation changes can retain revisions; materially changed governing decisions
need replacement/retirement, not silent rewriting. Record the path choice in the
model and make any necessary retirement explicit. Preserve unresolved relationship
judgments; do not manufacture approval or advance incoming pins.

Keep closed-task records, frozen fixtures, retained evidence, and dated observations
as historical material. Repair navigational links where appropriate without changing
what their original commands/results claimed. Do not rewrite Git history.

## Acceptance

1. Current protocol entry, detail directory, catalog roots, and protocol model use
   the selected names. Family orientation links to the Decisions description and
   explains that Entities storage is undecided.
2. CLI reads, authoring/maintenance, graph export, and viewer integration use the
   new layout. Pending-state comparison works across the migration.
3. Real-Git tests prove exact retained reads across old/new layouts, archived records,
   model rename, and unchanged revision states; checks reject mixed-layout catalogs
   and unsafe paths and exclude Entities records.
4. Indexes, typed relationships, supported navigation, skill symlinks, and current
   documentation are coherent. No obsolete active instructions require old paths.
5. Existing regression suites pass, or failures and unavailable checks are reported
   explicitly. Verification includes old HEAD with new working state and maintenance
   in a clean migrated fixture. No relationship approval is inferred from tests.

No Entities implementation, cross-protocol linking, command rename, new product
component, or unrelated cleanup is in scope. Leave work uncommitted and the task
open unless the user separately authorizes closure or commit.
