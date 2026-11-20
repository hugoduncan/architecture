# Adopted validation cases

These are design cases for EM-D21, not an implemented Entities validator.

- Validate one working model: check collection-level identity uniqueness, but do not
  claim unrelated model content passed. Identify the working state and model scope.
- Stale indexes, undeclared keys, absent endpoints, duplicate identities, unsafe
  paths, or Part of cycles fail structural checks without silent repair.
- Prose fields exist but fail to explain a cohesive abstraction: structural presence
  does not establish semantic adequacy. Report semantic findings separately.
- A change retains its revision without a required materiality judgment: change
  validation is incomplete, not justified by the unchanged marker.
- Retirement without its required revision advance fails the lifecycle change check.
  A later revision does not resolve an earlier known allocation conflict.
- A structural-only request does not establish history or exact-reference availability.
  Missing relevant history fails a requested history check under EM-D8.
- Separately supplied semantic evidence names another occurrence: it cannot establish
  review of the requested occurrence or proposed before/after change.
- Two independently identified models disagree: this is not by itself invalidity.
- A check reports passed structural results and incomplete semantic review separately;
  it cannot label an incomplete requested review successful completed validation.
- Findings identify affected IDs/locations when available. Reports distinguish checks
  not performed from passed checks and preserve the selected comparison basis.
- Validation does not repair indexes, allocate revisions, reconcile replicas, or
  create approval fields or a mandatory review ledger.
