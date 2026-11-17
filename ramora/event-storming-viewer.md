# EventStorming viewer design

This describes the implemented viewer using the [system-design model](system-design/INDEX.md).
Facts are source-observed; benefits are intended unless tested. The user accepted
the current implementation for their use on 2026-11-12; this is not a general
usability/accessibility claim. See the [read-only redesign](event-storming-viewer/design.md)
and [task 005 evidence](../munera/closed/005-read-only-event-storming-viewer/implementation.md).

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
  Chrome, Chromium, Firefox, and Playwright WebKit have recorded verification;
  actual Safari and assistive technologies remain unverified.
- **Risks:** imported files are untrusted; missing evidence may be mistaken for
  validation; dense graphs obscure relationships; reloads discard the loaded view.

## Architectural decisions

These choices are implemented commitments for the current viewer, not immutable
constraints on future designs. Rationale derives from the
[initial implementation record](../munera/closed/001-event-storming-viewer/implementation.md)
and task 005 evidence linked above.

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
| [model.js](../skills/event-storming/viewer/model.js) | Admission/freezing, indexes, immutable view transitions, shared projections, validation and explicit connection lookup; no DOM dependency |
| [sample.js](../skills/event-storming/viewer/sample.js) | Hypothetical, unvalidated demonstration data |
| [viewer.js](../skills/event-storming/viewer/viewer.js) | Browser orchestration; depends on model helpers, sample, and browser APIs |
| [style.css](../skills/event-storming/viewer/style.css) | Type colors, responsive presentation, focus visibility, and geometry styling |

One page executes in one browser tab. `viewer.js` owns the accepted board/index,
ephemeral view state, derived position/button maps, dimensions, and import-generation
counter. Model transitions update selection, filters, zoom, and selection history;
shared projections synchronize board, results list, inspector, and counts. Browser
scroll position remains presentation state. There is no editing or approval path.
Script and CSS geometry are coupled and must change together.

```text
Local file → size check → asynchronous read → generation check
           → parse/validate/clone/freeze/index → render/reset → accept
Selection/filter/zoom → shared view projections
Accepted board → JSON serialization → Blob → download request (not verified saving)
```

The [version-1 contract](../skills/event-storming/viewer/data-format.md) is the
external interface. `model.js` enforces collection/text limits, valid enumerations,
unique IDs, and references. The file handler enforces 2 MiB. Parse/validation
failure retains the previous model; a generation guard ignores stale reads.
Renderer failure attempts to restore the prior accepted board and its export;
failed restoration clears acceptance and disables export. Recovery may reset view
state and does not promise resilience to arbitrary browser failures or crashes.

Imported text crosses into DOM/SVG only as text, not HTML; evidence is not
auto-linked. Unknown JSON fields survive export but are not interpreted.
Placement never creates links. Validation enforces one declared behavior per
board, not semantic consistency of its contents.

## Qualities, evidence, and evolution

Task 005 records 36 passing [model tests](../skills/event-storming/viewer/tests/model.test.cjs)
and seven [browser suites](../skills/event-storming/viewer/README.md#tests) covering
inspection, boundaries, lifecycle/recovery, synchronized projections, orientation,
and unchanged export. All passed on Chrome 157.0.8103.51, Chromium 158.0.8127.18,
Firefox 159.0, and Playwright WebKit 27.2 under `file://`.

This evidence is scoped to those cases, not accessibility certification, universal
browser assurance, maximum-size performance evidence, or a security audit. Actual
Safari, screen readers, representative-user comprehension, and quantitative
performance remain unverified. The user accepted these limits for current use;
U1–U6 candidate targets are not claimed as achieved.

Preserve explicit semantic links, plain-text rendering, validation-before-replacement,
and complete-model export when evolving the viewer. New schema versions need
explicit compatibility/migration decisions; current validation rejects them.
Approval capabilities are excluded by the current user decision (S7), including
review-record mutation, computed approval status, and review-package export. Board
editing and collaboration are also excluded. Source review text is not endorsement;
complete unchanged-board export remains part of read-only inspection.
