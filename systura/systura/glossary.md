# Glossary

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
: The still-operative protocol/tools identify first-parent state-transition commits
  as versions and use separate immutable both-endpoint review events. D21/D22/D24
  select a different design, not yet implemented. Numeric SHA prefixes can overlap
  revision-number syntax; migration must not guess or rewrite historical evidence.
