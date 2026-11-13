# Inspection interaction design

Part of the [read-only redesign](../design.md). These are intended interactions;
implementation evidence does not yet establish all usability outcomes. They
implement UX1–UX3 and R1–R4/R6–R8 without editing or approval.

## 1. Orient and open

Start with **Open board** and **Explore example**, a brief local-file explanation,
and a link to the format guide. Never confuse the example with the user's work.
After successful loading, show the title, business question, Current/Proposed,
counts, and an explicit Source review label. Scope, exclusions, participant
coverage, missing voices, and notation remain one action away in Board information.
Unknown or unrecorded values stay visibly qualified; no implied stakeholder review.

Validate before replacing the active snapshot. While loading, keep the previous
board available with “Opening …”. Errors identify the failing field/reference
when available, retain the selected file name as text, and offer retry. Read or admission
failure must not dismiss the old inspector or discard the accepted board; renderer
failures follow the recovery outcomes below. Empty valid
boards get “No notes recorded,” not a broken canvas or fabricated workflow.

## 2. Find a note

Search title, ID, description, owner, evidence, status, and type using the existing
matching semantics. Add explicit evidence-status filtering; keep type filtering.
Show query/filter chips, result count, and **Clear filters**. Results include ID,
type, full title, evidence status, and lane/column location. Stable ordering follows
board lane/column order and source occurrence order, not inferred causality.

A result button selects and reveals that note, updates the inspector, and adds a
navigation-history entry. Board positions do not reflow when filtering. Reduce
emphasis through border/background treatment rather than making text unreadable.
The list can show matching results only, but always states the total and offers
return to all notes. Zero results explain active filters and provide clearing;
it does not imply an empty board.

Selection may remain outside current filters; label that state and offer **Show
selected note**. Neither selection nor filtering changes board content.

## 3. Read and follow a story

Inspector hierarchy: ID/type → complete title → evidence status → description →
incoming/outgoing relationships → evidence and responsible party. Fields wrap;
long prose expands in place. Never require hover to obtain full information.
Source review claims are explicitly labeled as author-supplied text, not endorsements.

Each relationship row reads as a sentence with direction, label, condition, and
linked occurrence. “E2 precedes E3 if …” is not rewritten as “E2 causes E3.”
Conditions are text, not inferred executable business logic. Relationships remain
inspectable even when an endpoint is outside filters or the viewport.

Following a relationship selects the target and records the origin. **Back**
restores selection and viewport without clearing filters; **Forward** retraces
where available. At branches, offer each recorded alternative explicitly. Never
synthesize a single happy path or auto-advance by causal inference. A visit trail
is navigation history, not evidence of validation or a business-event sequence.

## 4. Navigate the board

Keep lane and column headers visible during scroll. Scrollbars, touch scrolling,
and keyboard navigation remain available; panning never means dragging notes.
Controls: **Fit board**, **Fit selection**, **100%**, zoom in/out, and **Show
selection**. Fit can provide an overview below readable scale; the inspector and
list remain unscaled, with an explicit overview indicator. Do not override normal
browser zoom. Zoom anchors to the selection or viewport center, not the top-left.

Draw selected-note relationships by default, routed away from note interiors where
possible. All-links mode is optional and warns of density. If endpoints are outside
view, show location/reveal actions in the inspector instead of implying a missing
relationship. Layout positions follow the source model. Dynamic card heights or
routing must never alter temporal order or invent semantics.

## 5. Keyboard and narrow screens

Use native labeled buttons, inputs, headings, and lists. Provide skip links to
results, board, and inspector. Search results use ordinary focusable links
or buttons with stable order. A canvas navigation enhancement must have an
equivalent list path; do not require tabbing through every canvas card.

On desktop, selecting a note updates the inspector without unexpectedly moving
focus; offer **Read details** to move focus deliberately. On narrow screens,
selection opens the Details view and focuses its heading; Back restores the
originating item and position. Board/List/Details switches preserve selection,
query, and scroll positions. Do not leave details below a tall offscreen board.

No approval or editing dialogs exist. Result counts use a restrained live announcement. Loading does
not repeatedly steal focus. Text type/status labels accompany color; reduced
motion is honored. Proposed minimum controls are 44×44 CSS pixels; prototype
contrast, text reflow, and 200% browser zoom before claiming accessibility.

## Recovery without loss of context

**Clear filters** changes only filters. **Reset viewport** changes only pan/zoom.
**Back** changes navigation history. **Open example** replaces the loaded board
through the same staged admission path as opening another file. No unsaved-review
guard is needed because no content or review records can be changed. If rendering
a replacement fails, report the failure and try to restore the previous accepted
board. When restored, all inspection surfaces refer to that board and export
remains available for its complete unchanged values; navigation state may reset.
If restoration fails or no previous board exists, no board remains accepted:
show an unavailable/start state with no active board details or counts, disable
export, and offer Open board/Explore example to retry. The failed candidate is
never exportable. See [state boundaries](state-boundaries.md) for the shared
recovery contract. Crash recovery guarantees remain outside the agreed scope.
