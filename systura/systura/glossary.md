# Glossary

Systura Decisions model
: The grouping scope for requirements, decisions, qualities, and their relationships.
  D35 selects model in place of entity for this scope. Current CLI results use
  `model` under `systura/2`; viewer labels use Model. The headerless index column
  retains its position and stored values. Optional legacy Entity source declarations
  remain readable; Model is the preferred label. This scope is
  not an entity in Systura Entities. A proposition's Subject remains what it concerns.

Systura Entities model
: An independently maintained entity model under the separate protocol. Matching
  names across protocols imply no identity, linkage, containment, or lifecycle coupling.

proposition
: An individually identified requirement, decision, or quality.

logical identity
: A repository-wide proposition ID, never reassigned to an unrelated proposition.

active / retired
: Location-based lifecycle status, not a claim of approval or applicability.

revision (version)
: In D21, a material revision of a proposition, identified by logical ID and a
  per-proposition sequence number stored as `Revision: N`. Non-material edits can
  share a number; retirement/restoration always advance it. The current definition,
  not the maximum historical number, selects the current revision.

material change
: A reviewer-determined change to governing meaning, such as obligation, choice,
  scope, applicability, criteria, assessment meaning, or substantive relationship
  meaning. It requires revision or logical replacement under the identity rules.

exact document state
: Definition bytes and indexed metadata at a Git commit. Several exact states can
  belong to one material revision. `ID@N` alone need not select one exact state.

relationship basis (pin)
: The target revision last reconciled for a Depends on or Addresses relationship,
  authored in its link, e.g. `R6@2`. Updating it need not materially revise its source.

freshness
: Agreement of a valid target pin with the current target revision. A mismatch is
  stale; an absent pin is unassessed. Freshness does not prove source review,
  validity, approval, satisfaction, or absence of adverse evidence.

git provenance
: Commits and historical paths retaining exact states and basis edits. Exact audit
  citations may use commits; ordinary material revision identity does not depend on them.

legacy version / assessment
: The earlier tooling identified first-parent state-transition commits as versions
  and used separate immutable both-endpoint review events. The bundled Python tools
  now implement D21/D22/D24's numbered revisions and pins (acceptance pending); the
  old SHA/event commands are removed and historical assessment JSON is preserved,
  never read or written. There is no compatibility fallback: revision references are
  decimal numbers, not SHA prefixes.
