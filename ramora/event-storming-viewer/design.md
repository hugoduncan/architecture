# EventStorming viewer: read-only usability redesign

**Confirmed scope: read-only inspection, with no approval capabilities.**
The inspection workspace is partly evidenced by
[task 004](../../munera/closed/004-event-storming-viewer-redesign/implementation.md).
This document describes intended behavior, not a claim that every interaction or
usability outcome has been verified. See the [architecture](../event-storming-viewer.md)
and [task 005](../../munera/closed/005-read-only-event-storming-viewer/design.md).

## Purpose and boundary

Make inspection a guided sequence: **orient → find → understand → follow**.
Readers should understand where they are, what a note means, and how it relates
to other notes without managing the canvas.

Read-only means board assertions and source metadata are immutable. Navigation,
selection, search, filters, zoom, and view history may change presentation only.
Opening local boards and exporting complete unchanged board values remain allowed;
export creates a copy, not an edit or sign-off. There is no automatic persistence
of boards or view state across reloads.

Exclude approval actions, confirmation, records, status computation, withdrawal,
conflict resolution, review packages, approval-specific save guards, and approval
policy. No board editing, collaboration, authentication, business-truth validation,
or inferred service boundaries. Local static browser operation remains the basis.

Author-supplied `session.review` and evidence statuses remain inspectable as source
claims, not viewer endorsements. Unknown fields survive board export without
interpretation as approval records. The viewer never confers authority.

Use [R1–R8](requirements.md), the [domain vocabulary](domain-vocabulary.md), and
[inspection interactions](design/inspection.md) as constraints. The earlier
approval proposal is outside scope, not deferred behind policy decisions.

## Friction and intended responses

These are baseline observations and design hypotheses, not measured user outcomes.
The inspection implementation is accepted by the user for current use (2026-11-12).
The [validation plan](design/validation.md) retains unmeasured candidate outcomes;
acceptance does not establish measured usability improvement.

| Baseline friction | Intended response |
| --- | --- |
| Clipped card titles and zoom-scaled text | Full readable inspector and synchronized list |
| Search requires spatial hunting | Ordered results, counts, location, and reveal |
| Loss of orientation while scrolling | Persistent context, fit/reveal, and navigation history |
| Overlapping edges and hidden conditions | Complete textual relationships and branch alternatives |
| Details below a tall board on narrow screens | Accessible Board/List/Details navigation |
| One reset destroys unrelated context | Separate filter and viewport resets |

## Workspace

```text
Board title · Current/Proposed · Source review (from file)
Open board   Board information   Export board
Find notes…   Type ▾   Evidence ▾   Clear filters
Results/list │ Board viewport               │ Inspector
matches      │ selected note + nearby links │ full text/evidence
             │ Fit · Zoom · Reveal          │ relationships
Selected: E3 · Payment outcome / Success     Back · Forward
```

This is a conceptual layout. At narrow widths, preserve access to all three
surfaces without shrinking text or hiding required detail. The example is labeled
hypothetical and opens deliberately. No review or approval controls are present.

## Design decisions

| ID | Choice and rationale | Trace / cost |
| --- | --- | --- |
| UX1 | Board/list/inspector share one immutable snapshot and view state. Spatial reading and text inspection complement each other. | R1/R3; consistency tests across projections |
| UX2 | Search yields explicit results while the board retains nonmatching context. Selection and filtering never alter values. | R3; navigation/filter coordination |
| UX3 | Inspector text stays readable at every board zoom; complete relationships remain available without hover. | R1/R2; less simultaneous graphical detail |
| UX4 | Entirely read-only content: no approval or other authored review state. Source claims are qualified, never endorsed. | S7; smaller state model and no approval lifecycle |
| UX5 | Stage imports; keep board and view ownership separate; export full values and describe downloads honestly. | R4/R5/R8; read races and renderer recovery tests |

Cosmetic-only canvas changes leave discovery problems intact; a table-only viewer
loses spatial stories. Synchronized views preserve both at a consistency cost.
No new framework or runtime dependency is required.

## Delivery and remaining decisions

- [Inspection interactions](design/inspection.md): navigation, access, recovery.
- [State boundaries](design/state-boundaries.md): immutable content, ephemeral view,
  admission, export, and safe rendering.
- [Validation](design/validation.md): candidate targets and evidence limits.

Preserve version-1 board compatibility and complete custom-field round trips.
Approval gates G1–G4 are removed. The user resolved G5 by accepting the current
implementation for their use, waiving further studies as task-closure prerequisites.
Broader support criteria and usability/accessibility/performance targets remain
unestablished. Automated checks do not establish improved usability.
