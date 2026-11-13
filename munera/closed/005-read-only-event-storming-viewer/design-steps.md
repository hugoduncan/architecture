# Design review follow-ups

- [x] Clarify accepted-board identity and export availability after a renderer
  failure (AC1/AC5; read-only state boundaries, “Import and recovery”). The design
  permits restoring the last usable board or showing an unavailable/start state,
  but does not specify whether the previous board, the newly admitted candidate,
  or no board remains accepted in the latter case. Define the observable outcome
  for successful restoration and unavailable/start fallback, including whether
  export is available and which complete unchanged board it exports. Keep the
  existing best-effort recovery boundary; do not add crash-recovery guarantees.

- [x] Clarify Slice 1's instruction to confirm approval-like custom fields
  “render as uninterpreted source data” (AC4). Does verification require displaying
  arbitrary custom fields, or only preserving them through admission/export
  without deriving approval UI or status? The version-1 format contract promises
  unknown-field retention without interpretation; `viewer.js` renders known
  fields only. Specify whether custom-field display is required and, if so, its
  observable scope/location; otherwise clarify the preservation/noninterpretation
  check in the plan. Keep qualified display of known `session.review` distinct
  from unknown-field handling. These readings imply different implementation and
  browser-test obligations; do not assume a generic custom-field inspector.

  Resolved by plan/steps clarification `118f2ac` and subsequent plan re-review;
  this checkbox is synchronized at closure, not a new design change.
