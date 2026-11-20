# Project decisions

## P1 — Expose capability groups under a single Decisions entry

- Subject: the public Systura command grammar and retirement of transitional entry points.
- Alternatives: three scoped tools; one flat command tree; one grouped entry with old
  aliases; one grouped entry without aliases.
- Choice: use `python3 scripts/systura.py [GLOBAL_OPTIONS] decisions GROUP OPERATION
  [ARGUMENTS]`, with `review`, `maintain`, and `relationships` groups. Remove old
  executable interfaces without permanent wrappers. Preserve operation names and
  result contracts; no shell installation is selected.
- Rationale: the user explicitly requested the existing entry points as Decisions
  subcommands. One entry supports common discovery without merging capability meaning.
- Consequences: breaking invocation migration for every maintained caller, including
  the viewer. Internal modules may remain but are not alternate public CLIs. Future
  Entities/analysis commands remain unsupported.
- Source: user request; exact file spelling and no-alias policy are task-design choices.
- Model status: selected in this task; record a new enduring decision that replaces
  CLI-D4, then retire CLI-D4 with its next allocated revision. Preserve CLI-D3's choice,
  CLI-D2's execution policy, and incoming references pending explicit review. Do not
  assume a new decision ID before checking active and retained allocations.

## P2 — Give unified command routing one guarded execution owner

- Subject: the public entry/routing component and execution boundary.
- Alternatives: subprocess wrapper; nested legacy dispatch; in-process routing to
  capability handlers under the existing guarded invocation responsibility.
- Choice: a thin public entry/routing component selects protocol, group, and operation.
  One guarded invocation owns admission, locking, journal checks, execution, and
  result construction. No second lock or subprocess-forwarding layer is introduced.
- Rationale: routing must not weaken operation safety or duplicate lifecycle ownership.
- Consequences: compose operation parsers and handlers without preserving independent
  public entry functions. Recovery keeps its explicit journal exception. Dependency
  direction must avoid cycles between shared CLI services and capability modules.
- Source: task design derived from the user's consolidation request and CLI-D2.
- Model status: component creation is recordable. Record the enduring choice and model
  the entry/routing responsibility in a current, purpose-bounded Entities model before
  acceptance. P3 selects UCLI and its boundary, subject to a uniqueness recheck before
  creation. Historical DCLI/SCLI trial revisions remain historical, not automatically
  refreshed implementation claims.

## Recorded disposition

CLI-D5 records P1 and replaces CLI-D4, now retired at revision 2. CLI-D6 records
P2 and P3's modeling choice. UCLI revision 1 is authored with 9 entities and 19 local relationships. New Addresses links
remain unassessed; no pins or approval are inferred from record creation.

## Reconciliation obligations

Retain CLI-R16 prototype maturity, EM-D1 independence, current result contracts, and
viewer public-boundary obligations. Do not invent review pins or infer semantic
approval from tests. Any additional component or changed execution policy requires
an explicit decision and model disposition, not incidental refactoring.

## P3 — Model unified routing separately from historical CLI trials

- Subject: identity and boundary of the Entities model required for unified routing.
- Alternatives: revise DCLI; revise SCLI; create an independent routing-focused model.
- Choice: select model ID `UCLI`, name `Unified CLI routing`, and directory
  `systura/entities/unified-cli-routing/`. Its purpose is to explain how one public
  entry selects a Decisions capability and delegates execution to one guarded
  invocation boundary. Include the public entry, argument/help admission, protocol
  and capability-group routing, the guarded invocation responsibility, and the
  handler/result contracts needed to explain their interactions. Include an entity
  only when that responsibility or contract needs an independent reference.
- Boundary: describe the implemented unified route and its direct contracts, not
  a complete operation inventory or call graph. Exclude publication internals,
  catalog parsing internals, viewer internals, and future Entities/analysis execution.
  The Decisions groups remain distinct capability responsibilities; shared access
  does not imply a shared protocol lifecycle. Define relationships and vocabulary
  locally; do not import DCLI or SCLI entities.
- Rationale: the task requires current routing evidence while preserving the
  historical DCLI/SCLI trials. A separate model can describe this boundary without
  rewriting those trials or claiming to refresh the whole Decisions implementation.
- Consequences: leave DCLI and SCLI unchanged. Author UCLI records against the
  implemented source baseline, with bounded evidence and no runtime-conformance
  claim from record presence. This choice adds no Entities runtime tooling.
- Model status: UCLI revision 1 is authored under the selected boundary. Active,
  archived, and retained model catalogs inspected during this review allocate only
  DCLI and SCLI. Recheck collection-wide uniqueness before creation; report a new
  collision rather than silently reusing an ID. This choice resolves P2's open
  model-identity selection; P2's guarded execution choice is unchanged.
