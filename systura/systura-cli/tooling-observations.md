# Current-tooling observations for CLI goals

## Scope and provenance

Inspection baseline: Git `e0cc082`, before adding this entity. Sources were the current
Python entry points, parser/version/report logic, navigation/maintenance boundaries,
the current protocol, and the user's request for a separate CLI model. This is bounded
requirements elicitation, not a comprehensive implementation audit or completed product
acceptance evaluation. Proposed requirements are candidate obligations, not claims that
observed implementation choices should be preserved.

## Observed responsibilities and inferred goals

| Inspected surface | Observed capability or constraint | Candidate product goal |
|---|---|---|
| `systura_review.py` help and dispatch | current/resolve, event history, assess, dependency check, relation report; JSON results and errors | CLI-R1 overall operation; CLI-R2 targeted retrieval; CLI-R5 review attention; CLI-R6 automation contract |
| `systura_relationships.py` parsing/rendering/build/check | validate logical targets and metadata; generate sorted edge TSV; validate before atomic replacement; non-writing check | CLI-R2 discovery; CLI-R3 defects and derived-view consistency |
| `systura_maintain.py` help, plan, and journal boundaries | change/retire/restore/reindex/recover; preview and explicit apply; navigation/index derivation; guarded recovery | CLI-R4 controlled low-bookkeeping maintenance |
| Current numbered/pinned protocol | materiality is caller judgment; exact Git states differ from material revisions; direct freshness is not approval | CLI-R2 historical interpretation; CLI-R4 controlled propagation; CLI-R5 honest review limits |
| Separate structural text output and review JSON/error exits | interface behavior differs by operation | CLI-R6 predictable interpretation is a goal, not demonstrated uniformity |

No command generates requirement meaning or offers a create-requirement operation.
The six requirements were authored from intent and inspected responsibilities. Tools
were used to derive indexes and check the new entity's supported structure, not to
invent obligations, accept requirements, or record semantic judgments.

## Executed checks

At the real repository root:

- `python3 scripts/systura_maintain.py --help` and
  `python3 scripts/systura_review.py --help`: exit 0; inspected available operations.
- `python3 scripts/systura_relationships.py check`: exit 1, unknown target ID `D16@1`.
- `python3 scripts/systura_maintain.py reindex`: exit 2, invalid target `D16@1`.

The failures are the known parser gap on existing pinned models, not defects in the
new CLI goal statements. Neither command wrote changes. No existing pin was removed
or transformed to make the old parser succeed.

In an isolated initialized temporary Git repository containing only the new CLI
entity, ran the unchanged scripts with explicit `--root`:

1. Maintenance `reindex` preview: exit 0; exactly two generated index files proposed.
2. Maintenance `--apply reindex`: exit 0; generated six requirement-index rows and
   five Related to logical edges.
3. Relationship `build`: exit 0; five relationships validated.
4. Relationship `check`: exit 0; five relationships validated.

Merged only those generated rows into the shared indexes, preserving all existing
rows and pin-bearing definitions. This is isolated structural evidence for an entity
with no reviewable edges, not full-repository validation by pin-aware tooling. Revision
markers, links, and the shared logical projection were checked separately against the
current protocol; the old tool does not validate material revision semantics.

## Gaps deliberately retained

- Existing tools still use SHA/event semantics and cannot process current pinned models.
- Discovery by content/relationships is partly composed from indexes and generic shell
  tools rather than a complete dedicated search interface.
- No high-level create/generate-requirement operation exists; whether one is needed is
  a later product refinement, not silently selected by the top-level goal.
- Human usability, quantitative effort savings, broad failure recovery, and conformance
  with numbered revisions remain unverified here.

Task 012 remains a separate implementation design. No tool changes, task reallocation,
review completion, or product architecture decisions were made in this pass.
