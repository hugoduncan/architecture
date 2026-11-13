# Design review follow-ups

- [ ] Clarify accepted-board identity and export availability after a renderer
  failure (AC1/AC5; read-only state boundaries, “Import and recovery”). The design
  permits restoring the last usable board or showing an unavailable/start state,
  but does not specify whether the previous board, the newly admitted candidate,
  or no board remains accepted in the latter case. Define the observable outcome
  for successful restoration and unavailable/start fallback, including whether
  export is available and which complete unchanged board it exports. Keep the
  existing best-effort recovery boundary; do not add crash-recovery guarantees.
