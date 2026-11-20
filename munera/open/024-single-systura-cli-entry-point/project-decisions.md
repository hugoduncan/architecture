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
  acceptance. Record model identity after duplicate/scope checks. Historical DCLI/SCLI
  trial revisions remain historical, not automatically refreshed implementation claims.

## Reconciliation obligations

Retain CLI-R16 prototype maturity, EM-D1 independence, current result contracts, and
viewer public-boundary obligations. Do not invent review pins or infer semantic
approval from tests. Any additional component or changed execution policy requires
an explicit decision and model disposition, not incidental refactoring.
