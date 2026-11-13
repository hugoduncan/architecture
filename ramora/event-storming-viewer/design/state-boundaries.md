# Read-only state and implementation boundaries

Part of the [read-only redesign](../design.md), implementing UX4/UX5 and R4–R8.
No approval state, review-record schema, or approval package exists in this design.

## Ownership

| Boundary | Responsibility | Dependency rule |
| --- | --- | --- |
| Board model | Immutable accepted values, structural/reference validation, ID indexes, selectors | No DOM or content-writing commands |
| View controller | Selection, query, filters, zoom/scroll, back/forward history | Read board; change presentation only |
| Board/list/inspector | Consistent projections; emit navigation commands | Shared selectors; no independently authoritative snapshot |
| File adapter | Read generations, staged admission, complete board export | Explicit acceptance; plain-text diagnostics |

Admission checks field types, enumerations, limits, collection-local ID uniqueness,
references, and self-links under the version-1 contract. Accepted means structurally
valid, not factually validated or approved. Business assertions remain unverified.
Imported strings are data; use text rendering, never executable markup or automatic
remote-resource requests. Unknown fields remain uninterpreted and round-trip intact.

## Import and recovery

Stage reads, parse/validation, freezing, and indexes before replacing accepted
content. Reject invalid inputs without losing the current board. Ignore obsolete
read completions, including reads superseded by selecting the example. Reset stale
selection/history on successful replacement, not on filtering.

Structural admission alone does not accept a replacement candidate. If rendering
that candidate fails (file or example), report the failed replacement and attempt
to restore the previous accepted board. On successful restoration, that previous
board remains accepted: board/list/inspector/counts refer to it, and export remains
available for its complete unchanged values, including custom fields and notes
outside filters. Navigation state may reset; unchanged presentation is not promised.

If restoration fails or there is no previous board, no board remains accepted.
The failed candidate is not retained as an accepted or exportable board. Show an
honest unavailable/start state with no active board details or counts and offer
Open board/Explore example to retry. Disable export until a subsequent load
succeeds. Neither recovery outcome reports successful replacement. These are
best-effort outcomes in a responsive browser; crash recovery and arbitrary browser
failures are not guaranteed.

## Export and lifecycle

Export the complete accepted version-1 board, including custom fields and notes
outside current filters. Use the accepted snapshot at export command handling,
including during a pending file read; a failed replacement candidate is never the
export source. With no accepted board, export is disabled and emits no board.
Preserve parsed JSON values, not original formatting.
The exported copy contains no viewer-created approval or review metadata.

A download request is not evidence that a file was saved. No save acknowledgment,
review retention contract, unsaved-review warning, or replacement confirmation is
needed: the viewer creates no content changes to lose. Replacing a board can discard
ephemeral navigation state, not edit the source file.

Boards and view state remain tab-local; reload/closure discards them. Persistence
across reloads is excluded from this design, rather than an implementation blocker.
Local-file startup, offline operation, and no mandatory server/account/build/runtime
dependency remain constraints.

## Verification

Test immutable values through navigation, shared projections, full-value export,
invalid/overlapping imports, renderer recovery, input safety, offline local startup,
and honest lifecycle labels. Inject replacement renderer faults with successful
restoration, failed restoration of an existing board, and no previous board; check
accepted identity, coherent presentation, export payload/availability, and retry.
Check that source review text and custom approval-like
fields cannot create approval actions or computed authoritative status. No snapshot
digest, confirmation binding, review history, or conflict-resolution tests are needed.
