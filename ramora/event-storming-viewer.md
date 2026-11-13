# EventStorming viewer design

This describes the implemented viewer using the [system-design model](system-design/INDEX.md).
Facts are source-observed; benefits are intended unless tested, not stakeholder approval.
Embodiment below describes task 001, predating task 004 inspection changes.
Task 005 includes synchronization after verification.
See the [read-only usability redesign](event-storming-viewer/design.md) for desired changes, separate from
this implementation description.

## Requirements analysis

[Domain vocabulary](event-storming-viewer/domain-vocabulary.md) consolidates terms and requirement traces.

[Draft requirements](event-storming-viewer/requirements.md) applies Problem Frames to the viewer's
world outcomes, domains, shared phenomena, candidate interface specifications,
and correctness/composition concerns. The user confirmed completely read-only
inspection with no approval capabilities (S7). The earlier
[approval analysis](event-storming-viewer/requirements/approval.md) and mixed
[KAOS analysis](event-storming-viewer/requirements/kaos.md) are historical, superseded
models, not current implementation obligations.

## Purpose and success

Help facilitators, domain reviewers, and AI-assisted analysts inspect an
EventStorming model without installing a toolchain. Preserve business language,
alternative outcomes, unknowns, evidence, and review limits while making the
model easier to navigate than a table.

Capabilities: display eight explicit note types, timeline columns and lanes;
trace labeled relationships; inspect evidence and ownership; search, filter,
zoom, and import/export JSON. Success means opening from disk, inspecting
relationships without inventing causality, and rejecting invalid imports without
losing the displayed board.

Current implementation is a read-only companion to the [skill](../skills/event-storming/SKILL.md).
Editing, collaboration, Markdown parsing, event execution, automatic domain
validation, and nested architecture-boundary visualization are excluded.
Semantic fidelity and low operating cost take priority over layout sophistication.
User learning, adoption, and workshop effectiveness have not been measured.

## Context and constraints

- **Human environment:** authors supply board files; reviewers interpret them;
  domain experts resolve disagreements. The viewer cannot confer consensus.
  Evidence, owner, and review text are assertions supplied by authors.
- **Interacting systems:** the browser provides DOM/SVG rendering, local file
  selection, and downloads. JSON-producing tools exchange files, not live calls.
  There is no application server, database, account, or external whiteboard API.
- **Operating constraints:** assets remain together, JavaScript is enabled, and
  the browser supports the APIs used. Modern-browser portability is intended;
  only Chrome has recorded browser verification.
- **Risks:** imported files are untrusted; missing evidence may be mistaken for
  validation; dense graphs obscure relationships; reloads discard the loaded view.

## Architectural decisions

These choices are implemented commitments for the current viewer, not immutable
constraints on future designs. Rationale derives from the
[implementation record](../munera/open/001-event-storming-viewer/implementation.md).

| Decision | Purpose/context → choice | Consequence and trade-off |
| --- | --- | --- |
| D1 · Local deployment | No toolchain → static HTML/CSS and ordered, deferred classic scripts rather than a framework/server | Supports direct `file://` use without module/fetch restrictions; manual DOM coordination remains |
| D2 · Separate rules from presentation | Safe change → pure model helpers, with browser orchestration depending on them | Rules test independently in Node; renderer and interaction logic remain coupled in one script |
| D3 · Explicit interchange | Preserve meaning → versioned JSON with occurrence IDs, types, statuses, and directed labeled links | Structural checks and round trips are possible; authors must produce JSON, and validation cannot establish business truth |
| D4 · Ephemeral state | Low operational/privacy burden → tab-local model and explicit export, not automatic persistence | No application uploads or storage service; users must retain files and reload manually |
| D5 · Context-preserving presentation | Legibility → typed note buttons, detail panel, selected-note links, dimmed filter misses | Keyboard interaction and spatial context remain available; long-range links can overlap and filtered notes remain navigable |

D2 applies separation of concerns; D3 applies explicitness and constrained state;
D4 applies minimality. These principles motivate decisions, not guaranteed quality
outcomes. No distributed architectural pattern is required.

## Embodiment, ownership, and interaction

| Artifact | Responsibility and dependency |
| --- | --- |
| [index.html](../skills/event-storming/viewer/index.html) | Entry point, controls, and deferred script ordering |
| [model.js](../skills/event-storming/viewer/model.js) | Validation, type vocabulary, matching, and explicit connection lookup; no DOM dependency |
| [sample.js](../skills/event-storming/viewer/sample.js) | Hypothetical, unvalidated demonstration data |
| [viewer.js](../skills/event-storming/viewer/viewer.js) | Browser orchestration; depends on model helpers, sample, and browser APIs |
| [style.css](../skills/event-storming/viewer/style.css) | Type colors, responsive presentation, focus visibility, and geometry styling |

One page executes in one browser tab. `viewer.js` owns the loaded model reference,
selected ID, derived position/button maps, dimensions, and import-generation
counter. Controls hold filter, zoom, and link-display values. There is no editing
path: filtering and selection change presentation, not model data. Script and CSS
geometry are coupled and must change together.

```text
Local file → size check → asynchronous read → generation check
           → JSON parse → model validation → replace model → render/reset view
Selection/filter/zoom → derived presentation
Loaded model → JSON serialization → Blob → browser download
```

The [version-1 contract](../skills/event-storming/viewer/data-format.md) is the
external interface. `model.js` enforces collection/text limits, valid enumerations,
unique IDs, and references. The file handler enforces 2 MiB. Parse/validation
failure retains the previous model; a generation guard ignores stale reads.
This is not transactional recovery from arbitrary rendering failures.

Imported text crosses into DOM/SVG only as text, not HTML; evidence is not
auto-linked. Unknown JSON fields survive export but are not interpreted.
Placement never creates links. Validation enforces one declared behavior per
board, not semantic consistency of its contents.

## Qualities, evidence, and evolution

[Model tests](../skills/event-storming/viewer/tests/model.test.cjs) cover schema
rejection, supported types, matching, explicit connections, and round trips.
[Browser checks](../skills/event-storming/viewer/tests/browser-smoke.cjs) cover
local loading, keyboard selection, navigation, filters, zoom, import failures,
text safety, export, and mobile width. Task 001 records seven passing model tests
and Chrome smoke checks with no network requests or script errors.

This evidence is scoped to those cases. It is not accessibility certification,
cross-browser assurance, maximum-size performance evidence, or a security audit.
Dense-link readability and workshop usability remain unverified.

Preserve explicit semantic links, plain-text rendering, validation-before-replacement,
and complete-model export when evolving the viewer. New schema versions need
explicit compatibility/migration decisions; current validation rejects them.
Approval capabilities are excluded by the current user decision (S7), including
review-record mutation, computed approval status, and review-package export. Board
editing and collaboration are also excluded. Source review text is not endorsement;
complete unchanged-board export remains part of read-only inspection.
