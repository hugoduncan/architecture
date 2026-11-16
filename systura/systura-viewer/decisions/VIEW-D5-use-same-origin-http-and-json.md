# VIEW-D5 Use Same-origin HTTP and JSON

Revision: 1

## Subject

Communication between the Systura viewer browser UI and local service.

## Alternatives

- Same-origin HTTP requests and JSON responses.
- WebSockets.
- Browser assets served separately from the operation API.

## Chosen alternative

Serve packaged browser assets and a fixed JSON operation API from one loopback
HTTP origin. The browser uses relative URLs for service requests.

This selects the connection protocol left open by VIEW-D1 without replacing its
browser/local-service delivery choice. The read-only operations in task 014 are
an initial subset, not a permanent restriction on supported product operations.

## Rationale

Ordinary request/response calls fit manual reads without streaming or cross-origin
configuration. Task 014 implements this choice in the local HTTP service and
browser read module.

## Consequences

A single origin is expected to simplify local delivery; this is not a measured
usability benefit. Connection and request failures need explicit UI states.
JSON transport must preserve exact revision and pin values; the current service
encodes integers as decimal strings before browser parsing.

This transport does not provide review consistency or write authorization.
VIEW-D3's secret write-token obligation remains separate; its delivery and lifetime
are not settled by this choice. The fixed-resource and request-admission policy
is a separate decision.

The Addresses links record intended contributions to explicit failure handling
and local operation. They remain unassessed and unpinned. Runtime tests do not
establish full requirement satisfaction, spoken screen-reader acceptance, or
complete offline acceptance.

## Relationships

- Addresses: [VIEW-R12 — Make Loading and Failure States Explicit](../requirements/VIEW-R12-make-loading-and-failure-states-explicit.md)
- Addresses: [VIEW-R20 — Operate Locally Without Hosted Dependencies](../requirements/VIEW-R20-operate-locally-without-hosted-dependencies.md)
- Related to: [VIEW-D1 — Use Browser-based Local Delivery](VIEW-D1-use-browser-based-local-delivery.md)
- Related to: [VIEW-D3 — Use a Request Token and Localhost by Default](VIEW-D3-use-a-request-token-and-localhost-by-default.md)
