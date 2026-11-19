# VIEW-D10 Restrict Service Resources and Origins

Revision: 1

## Subject

The Systura viewer's local HTTP resource and browser request boundary.

## Alternatives

- Serve fixed assets and operations with Host and origin checks.
- Serve general filesystem paths.
- Rely on loopback binding alone.

## Chosen alternative

Serve only packaged assets and explicitly allowed operations. Do not expose arbitrary
repository paths. Reject unsupported methods and routes; enable no cross-origin
access or cross-origin preflight.

Require exactly one Host field matching the numeric loopback address 127.0.0.1 and
the actual listening port. At port 80, also accept the address without a port.
Do not derive the allowed origin or repository from request headers.

For read API requests, require exactly one Sec-Fetch-Site field with value
`same-origin`. Origin may be absent; if present, require exactly one value matching
the service's browser-serialized HTTP origin. Reject failed checks with HTTP 403,
without model data and before starting a CLI operation. Packaged assets require
the Host check but not the API fetch-metadata check, so initial navigation can load
the application. Mark API responses `Cache-Control: no-store`.

## Rationale

Loopback binding alone does not constrain requests from unrelated browser pages.
Fixed resources and request admission limit the browser-facing execution boundary
without exposing a general filesystem or command interface.

## Consequences

Reduced browser-originated access is an expected benefit, not a claim of complete
local safety. Direct HTTP and real browser tests must verify admission and rejection
before CLI execution, including absent Origin, foreign ports, and duplicate headers
where a direct client can supply them.

Direct API navigation and clients without same-origin fetch metadata are rejected.
Local programs can supply these headers; this policy does not authenticate them.
These checks supplement, not replace, VIEW-D3's secret token for future writes.
Write-token delivery and lifetime, and whether later reads require a token, remain
unresolved. This decision does not authorize write operations or resolve those choices.

The Addresses link identifies an intended contribution and remains unassessed and
unpinned. No requirement satisfaction or complete viewer acceptance is inferred.

## Relationships

- Addresses: [VIEW-R13 — Keep Local Repository Operations Safe](../requirements/VIEW-R13-keep-local-repository-operations-safe.md)
- Related to: [VIEW-D3 — Use a Request Token and Localhost by Default](VIEW-D3-use-a-request-token-and-localhost-by-default.md)
