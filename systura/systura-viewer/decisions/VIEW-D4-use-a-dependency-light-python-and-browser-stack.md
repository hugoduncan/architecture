# VIEW-D4 Use a Dependency-light Python and Browser Stack

Revision: 1

## Subject

The Systura viewer runtime and asset delivery stack.

## Alternatives

- Python standard library with plain browser assets.
- A web framework with a frontend build.
- A desktop wrapper.

## Chosen alternative

Use a Python 3.10+ standard-library service with plain HTML, CSS, and JavaScript.
Package all runtime assets locally. Require no frontend build or extra runtime
packages. Git and the local Systura CLI remain prerequisites.

This selects the service and UI stack left open by VIEW-D1. It does not change
that decision's browser/local-service delivery boundary. Transport, service
lifecycle, and browser support are separate choices.

## Rationale

Reuse the CLI's Python prerequisite and reduce prototype setup dependencies.
Task 014 selected this stack and implemented it in the viewer launcher, HTTP
service, and packaged browser assets.

## Consequences

Fewer installation dependencies are expected, not a measured usability benefit.
Routing, rendering, and accessibility remain implementation responsibilities.
Later framework adoption requires an explicit decision change; it does not by
itself establish production readiness.

The read-only implementation supplies evidence for this stack, not full viewer
conformance. Task 014 completed bounded offline acceptance: exploration with
packaged assets and local CLI reads while external networking was unavailable,
with repository preservation checks. Browser background requests and resolver
probes are outside that task scope. VIEW-D12 requires basic accessibility checks,
not spoken screen-reader checks. These results do not establish the full offline
review and update workflow required by VIEW-R20.
The Addresses links below record intended contributions and remain unassessed;
no reviewed target basis or requirement satisfaction is claimed.

## Relationships

- Addresses: [VIEW-R14 — Maintain Prototype Maturity](../requirements/VIEW-R14-maintain-prototype-maturity.md)
- Addresses: [VIEW-R20 — Operate Locally Without Hosted Dependencies](../requirements/VIEW-R20-operate-locally-without-hosted-dependencies.md)
- Related to: [VIEW-D1 — Use Browser-based Local Delivery](VIEW-D1-use-browser-based-local-delivery.md)
