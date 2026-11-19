# VIEW-D12 Use Desktop Chromium with Basic Accessibility Checks

Revision: 1

## Subject

The initial supported browser baseline and accessibility acceptance scope.

## Alternatives

- Use desktop Chromium with basic keyboard, label, status-text, and layout checks.
- Retain VIEW-D11's screen-reader acceptance checks.
- Support multiple browser engines and mobile browsers immediately.

## Chosen alternative

Initially support current desktop Chromium. Record the exact browser version used
for acceptance. Check keyboard operation, visible focus, meaningful control labels,
readable status text, non-spatial navigation, and usable narrow layouts as defined
by VIEW-R11. Screen-reader operation and spoken-output verification are not required.
Do not require specialist assistive tools or desktop automation permission for
accessibility acceptance.

## Rationale

The user requested only basic accessibility and removal of the screen-reader
obligation. Retain the bounded browser baseline while reducing acceptance scope
to basic use. Reduced verification effort is expected, not a measured benefit.

## Consequences

Other browser engines and mobile browsers remain unverified, not inherently
incompatible. Passing these checks does not establish screen-reader support,
formal accessibility conformance, production readiness, or complete viewer acceptance.
Existing accessible markup and automated checks may remain; they do not create a
spoken-output acceptance requirement. Record actual environments and results.

This replaces VIEW-D11's acceptance scope while retaining its Chromium baseline.
VIEW-D11 is retired, not silently rewritten. Addresses links remain unassessed;
implementation and structural validation do not establish satisfaction.

## Relationships

- Replaces: [VIEW-D11 — Start with Desktop Chromium Support](archived/VIEW-D11-start-with-desktop-chromium-support.md)
- Addresses: [VIEW-R11 — Support Accessible Exploration and Review](../requirements/VIEW-R11-support-accessible-exploration-and-review.md)
- Addresses: [VIEW-R14 — Maintain Prototype Maturity](../requirements/VIEW-R14-maintain-prototype-maturity.md)
