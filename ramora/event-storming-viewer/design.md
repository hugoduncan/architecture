# EventStorming viewer: usability redesign

**Proposed design, not implemented or user-validated.** This describes a desired
successor to the [current architecture](../event-storming-viewer.md), not a claim about current
capabilities. It responds to the user's report that usability is lacking.

## Purpose and boundary

Make inspection a guided sequence: **orient → find → understand → decide → keep**.
A reviewer should understand where they are, what a note means, how it relates
to other notes, and exactly what an approval covers without managing the canvas.

Preserve the confirmed scope: inspect immutable board content and record
**authoritative approval without authentication or identity verification**.
Do not introduce board editing, automatic business-truth validation, collaboration,
or inferred service boundaries. Local browser operation remains the design basis.

Use the [domain vocabulary](domain-vocabulary.md), [R1–R8](requirements.md),
[approval requirements](requirements/approval.md), and
[KAOS model](requirements/kaos.md) as semantic constraints. Proposed approval
policies are not settled by drawing their controls.

## Current friction and evidence

The following implementation facts come from
[HTML](../../skills/event-storming/viewer/index.html),
[CSS](../../skills/event-storming/viewer/style.css), and
[interaction code](../../skills/event-storming/viewer/viewer.js).
Their usability consequences are hypotheses, not measured user-study findings.

| Fact | Suspected consequence | Proposed response |
| --- | --- | --- |
| Fixed 204×126px notes; three-line title clipping; zoom scales text | Reading requires repeated selection or tiny text | Readable detail view and synchronized list; fit is navigation, not reading |
| Search dims notes without a navigable result list | Finding a match still requires spatial hunting | Result list with counts, location, and direct reveal |
| Non-sticky lane/column headings; fixed zoom choices; no fit/recenter | Reviewers lose orientation while scrolling | Persistent coordinates, fit/selection controls, return history |
| Edges can overlap notes; full conditions appear only in details | Following a story becomes visually ambiguous | Selected-neighborhood links plus authoritative relationship list |
| At narrow widths, details move below the board | Selection can change information outside the viewport | Explicit Board/List/Details navigation with focus management |
| Reset clears search, selection, zoom, and scroll together | Recovery destroys useful context | Separate clear filters, reset viewport, and back actions |
| Approval is absent | Inspection cannot conclude with the requested decision | Separate review flow and review artifact lifecycle |

## Proposed workspace

```text
Board title · Current/Proposed · Source review: Draft
Open board   Board information   Review: Not approved   Export ▾
────────────────────────────────────────────────────────────────
Find notes…   Type ▾   Evidence ▾   Clear filters   Board | List
────────────────────────────────────────────────────────────────
Results/outline │ Board viewport                │ Inspector
lanes & matches │ sticky lanes/columns           │ full title
                 │ selected note + nearby links   │ evidence/status
                 │ Fit · 100% · Show selection    │ relationships
────────────────────────────────────────────────────────────────
Selected: E3 · Payment outcome / Success    Back    Review board
```

This is a conceptual desktop layout, not a pixel specification. Results and
inspector can collapse; the viewport gets remaining space. Board metadata uses
progressive disclosure instead of occupying the first screen. Current/proposed,
source-review qualification, and approval state remain distinct and accessible.
At narrow widths, use the same state through full-width views, not three shrunken
panes. The sample is explicitly labeled and opened deliberately from the start view.

## Design decisions and trade-offs

| ID | Choice and causal rationale | Trace / cost |
| --- | --- | --- |
| UX1 | Board and list are synchronized projections of one immutable snapshot: spatial understanding and efficient reading are complementary. | R1/R3; KG4/KG5. More presentation paths to test. |
| UX2 | Search yields explicit results; board retains nonmatching context. Separate navigation from filtering and approval scope. | R3/R10; KG5/KG8. State coordination required. |
| UX3 | Keep inspector legible at all board zoom levels; default to selected links, with complete textual relations always available. | R1/R2; KG4. Less simultaneous graph detail. |
| UX4 | Treat approval as a deliberate review action, not a color change or note-status toggle. | R9–R12; KG8–KG10. Confirmation adds justified friction. |
| UX5 | Stage imports and preserve independent board, view, and review state. Describe export as a request, not proof of saving. | R4/R5/R13; KG6/KG11/KG12. More lifecycle states. |

Keeping the current canvas with cosmetic changes is cheaper but leaves discovery
and navigation problems intact. Replacing it with only a table loses spatial
stories. A full whiteboard editor adds excluded scope. The dual-view design is
the recommended candidate, not yet validated.

## Detailed design and delivery

- [Inspection interactions](design/inspection.md): journeys, navigation, responsive
  behavior, keyboard access, and failure states.
- [Approval and implementation boundaries](design/approval-and-state.md): review
  flow, state ownership, interfaces, retention, and migration.
- [Usability scenarios and checks](design/validation.md): candidate measures,
  evidence limits, risk tests, and decision gates.

Implement inspection improvements first, retaining version-1 board compatibility.
Prototype search/list/inspector navigation before graph-routing refinements.
Add approval only after its scope/meaning and record policy are agreed; then test
cross-view and import/approval races before release. No new framework is required.

**Next design decision:** review the inspection interaction proposal and choose
whole-board versus partial approval. Whole-board-only is recommended for the first
approval implementation, not assumed accepted.
