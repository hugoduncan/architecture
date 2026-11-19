# VIEW-R20 Operate Locally Without Hosted Dependencies

Revision: 1

## Subject

The network and data-location constraints of normal viewer operation.

## Required outcome or constraint

Once the viewer and its documented prerequisites are installed, normal model
exploration, inspection, and supported link updates must work without Internet access
or a hosted service. Keep repository content local during normal operation.

Provide required runtime assets locally. Do not require hosted graph rendering,
remote analysis, externally loaded scripts, fonts, or styles, or transmit repository
content through telemetry or diagnostics. Communication with a service on the same
machine is permitted; this requirement does not select a desktop or browser delivery
form. Installation and deliberate software updates are outside the offline-operation
requirement. The developer's separate Git network operations remain outside the viewer.

## Rationale/source

The user explicitly accepted offline operation and local retention of repository
content. This refines VIEW-R1 with a deployment and data-location constraint for the
local development tool, without adding user or role management.

## Satisfaction criterion

- With Internet access disabled after installation, load a local repository, inspect
  its model and review evidence, and update one eligible pin using local dependencies.
- Normal startup and supported operations do not request required assets or services
  from off-machine endpoints.
- Inspection of network activity confirms that repository content is not sent to
  external services, including through telemetry or error reporting.

These are proposed acceptance checks, not implementation or evaluation evidence.

## Relationships

- Refines: [VIEW-R1 — Explore and Review Systura Models](VIEW-R1-explore-and-review-systura-models.md)
