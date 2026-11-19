# VIEW-D22 Inject nullable read infrastructure

Revision: 1


## Subject

Browser ReadDriver infrastructure and the ReadTransport component in
`viewer/reads.mjs`.

## Alternatives

Direct global fetch and wall-clock access; replacement responses in tests;
injected production infrastructure with an explicit disabled state.

## Chosen alternative

ReadDriver accepts a transport and a clock through constructor options. Defaults
use ReadTransport and Date. ReadTransport owns Fetch access and response decoding.
Its Fetch dependency can be injected; null disables network access. A null driver
transport selects that disabled transport. A null clock disables wall-time sampling
and supplies no load timestamp. Construction performs no I/O.

Disabled transport reads fail with `transport-disabled`, without CLI evidence.
They do not synthesize successful results, record requests, or simulate timing.
Queue planning, draining, generation checks, and conditional basis selection
remain the same in both modes. Browser startup uses the enabled defaults.

## Rationale

Narrow driver checks can exercise production scheduling without a browser, service,
CLI, repository, substituted responses, or a test-only mode. Explicit disabled
state also supports a host that has not enabled read infrastructure.

## Consequences

ReadTransport is a new software component within the existing reads module; no
new packaged asset is needed. Null-mode tests cover disabled-read continuation,
waiting replacement, and conditional skipping, not successful transport or
in-flight CLI ordering. Real transport and entry-barrier tests remain necessary.
Expected test isolation is not proof of complete viewer conformance or approval.
