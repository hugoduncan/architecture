# Browser-based EventStorming viewer

Provide a visual companion to `skills/event-storming`, currently a Markdown-only
method skill. Users should be able to inspect domain events, commands, policies,
actors, information, external systems, aggregates, and hot spots without installing
a toolchain.

## Acceptance

- Open locally in a modern browser without a server, build, or network dependency.
- Include a clearly hypothetical, unvalidated sample with alternative outcomes.
- Show a timeline with lanes, explicit note types, and labeled relationships;
  distinguish placement/order from causality.
- Inspect evidence, status, ownership, and connected notes; search and filter.
- Load validated JSON and export the current model. Reject invalid input without
  losing the existing model. Render user-provided content as text, not HTML.
- Support keyboard use and small screens; document data format and limitations.
- Automated model tests, plus browser smoke checks if browser tooling is available.

This is a viewer, not a collaborative editor or a claim of domain validation.
