# Implementation notes

## 2026-11-12 — Scope and architecture

The repository has no application toolchain. Use dependency-free browser assets
rather than introducing a framework. The skill allows a visual board as the
primary model but requires explicit type labels, evidence distinctions, branch
conditions, and no causal inference from timeline ordering. Preserve these in
the viewer's data format and presentation. No existing munera tasks were present.

## 2026-11-12 — Implementation and verification

Added standalone viewer assets, shared pure model helpers, and a hypothetical
order-handling example. All eight skill note types are supported. Directed,
labeled links are explicit; layout does not establish causality. The detail
panel preserves full relationship conditions and evidence text. Import validates
before replacing the displayed model; export preserves the complete JSON model,
including uninterpreted custom fields. No uploads, automatic persistence, or edits.

Validation limits bound file size, collection sizes, IDs, references, enumerations,
and defined text fields. Imported text uses textContent; evidence is intentionally
not auto-linked. Asynchronous imports have a generation guard so a stale read
cannot overwrite a newer import or an explicitly selected example.

Seven Node tests passed (including 27 invalid-model cases). An existing cached
Playwright installation and installed Chrome exercised the real file:// page:
selection, link navigation, keyboard activation, filtering, zoom, malformed and
oversized imports, schema errors, markup-as-text, download round trip, empty board,
and 390px mobile layout. No network requests or browser script errors occurred.
No dependencies were installed. Syntax checks and git diff --check passed.

Usage and schema documents link from the skill. All EventStorming Markdown files
remain below 1,000 words. Known limits: no editing/collaboration, no Markdown
parser, no bounded-context overlays, and long-range/dense links can overlap notes.
Only Chrome was browser-tested; no assistive-technology verification was performed.
Implementation is complete; task remains open for human review.
