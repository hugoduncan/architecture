# D38 Separate Protocol Paths Within the Systura Family

Revision: 1

## Subject

Protocol document locations, Decisions storage, and family orientation.

## Alternatives

Retain generic Systura paths; use top-level `systura-decisions/`; use protocol-specific
branches under the Systura family directory.

## Chosen alternative

Use `systura/` as the family directory. Keep `systura/INDEX.md` as family orientation,
not a third protocol authority. Store Decisions catalogs, model descriptions,
guides, and supporting material under `systura/decisions/`; its `INDEX.md` is the
Decisions development entry. Index locations and definition rules are stated fully
in D36 and D37.

Name the standalone protocol entry `systura-decisions-protocol.md` and its detail
directory `systura-decisions-protocol/`. Rename the Decisions protocol's development
model from `systura` to `systura-decisions-protocol`, giving it the location
`systura/decisions/systura-decisions-protocol/`. Keep unrelated model names unchanged.
Protocol and development description remain independently complete; neither inherits
missing rules or design choices from the other.

Decisions records about Systura Entities remain under Decisions storage. Storage
follows the protocol used, not the subject described. `systura/entities/` is a
proposed location only: Entities storage format, internal layout, and supporting
tools remain undecided. Do not create an Entities store as part of this migration.
Shared family placement establishes no shared identity, links, authority, containment,
or lifecycle between protocols or same-named models.

Keep logical proposition IDs, CLI command names, product names, result marker
`systura/2`, relationship targets, and pins unchanged, except for the explicit new
storage decisions and retirement of their predecessors. Rebase current navigation
without rewriting Git history or frozen evidence. Current writes use the new layout.
Read retained commits, HEAD, and staged baselines at their original indexed paths,
with original model values and exact content. Compare those states with migrated
working files without treating path changes as clean. Reject ambiguous catalogs
with both populated layouts rather than merge or silently prefer one.

D34 selected public naming without selecting a technical migration. Its explicit
future-migration boundary is satisfied by this separate choice. D35 selected the
model terminology migration performed in task 019; its preservation clauses still
describe that migration. This new choice does not rewrite either earlier decision
or claim that task 019 moved paths. D1 and D2 prescribe the former canonical storage
locations; D36 and D37 replace them and retire them explicitly. Incoming references
remain attached to their original logical targets and need separate review.

## Rationale

After task 019, the user requested explicit Decisions document and storage names,
then selected the family-directory arrangement over a top-level Decisions store.
The arrangement makes protocol ownership visible while leaving the unfinished
Entities design independent. Historical admission is necessary for retained reads
and pending-state comparison, not a second supported current write format.

## Consequences

The migration requires coordinated storage, parser, capture, history, maintenance,
viewer-fixture, navigation, skill, and documentation changes. Existing callers must
use new paths for writes. Historical results can contain old paths and model names;
consumers must not reinterpret them as current aliases. No new command, result
schema, or general migration service is selected. Structural checks and tests do
not establish review approval or settle existing dependency judgments.

## Relationships

- Related to: [D34 — Name the Family Systura with Decisions and Entities Protocols](D34-name-the-family-systura-with-decisions-and-entities-protocols.md)
- Related to: [D35 — Call the Decisions Grouping Scope a Model](D35-call-the-decisions-grouping-scope-a-model.md)
- Related to: [D36 — Store Decision Indexes in the Family Decisions Branch](D36-store-decision-indexes-in-the-family-decisions-branch.md)
- Related to: [D37 — Store Separate Propositions in the Decisions Branch](D37-store-separate-propositions-in-the-decisions-branch.md)
- Related to: [D9 — Keep Protocol and Development Description Independent](D9-keep-protocol-and-development-description-independent.md)
