# Approach

Use standalone HTML/CSS/classic JavaScript under `skills/event-storming/viewer/`.
Classic scripts allow direct `file://` use without fetch/module restrictions.
Separate pure validation/model helpers from DOM rendering and test them with
Node's built-in test runner. Use an explicit JSON model with columns, lanes,
notes, and typed/labeled relationships; do not infer causality from coordinates.

Render note buttons in a scrollable board and SVG connections for the selected
note (optionally all visible relationships). Keep full relationship labels in a
keyboard-accessible detail panel. Search and type filters dim unrelated notes to
preserve spatial context. Import via a file input; export via a local download.
Use textContent for imported text, finite model size limits, and no external assets.

Risks: graph clutter, file-origin browser behavior, excessive imported dimensions,
and confusing hypothetical examples with validated evidence. Mitigate with
selected-note links, classic scripts, bounded schema validation, explicit statuses,
and a persistent session summary. No local persistence or editing in this scope.
