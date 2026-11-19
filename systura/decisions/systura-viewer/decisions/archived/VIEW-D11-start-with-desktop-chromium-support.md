# VIEW-D11 Start with Desktop Chromium Support

Revision: 2

## Subject

The initial supported browser baseline for the Systura viewer.

## Alternatives

- Start with one desktop browser baseline.
- Support multiple browser engines and mobile browsers immediately.

## Chosen alternative

Initially support current desktop Chromium. Record the exact browser version used
for acceptance. Retain keyboard-only, screen-reader, and narrow-layout checks;
the browser baseline does not remove these accessibility obligations.

## Rationale

A single initial browser baseline bounds prototype verification while retaining
accessible exploration as a requirement. Reduced verification effort is an expected
benefit, not a measured result.

## Consequences

Other browser engines and mobile browsers remain unverified, not inherently
incompatible. Passing checks on one Chromium version do not establish support for
all versions or complete viewer acceptance. Record acceptance environments and
incomplete checks explicitly. Accessibility-tree inspection is not evidence of
spoken screen-reader announcements.

This choice selects a browser baseline separately from VIEW-D1's delivery form.
It does not change prototype maturity or waive accessibility requirements.
The Addresses links identify intended contributions and remain unassessed and
unpinned; no requirement satisfaction is inferred.

## Relationships

- Addresses: [VIEW-R11 — Support Accessible Exploration and Review](../../requirements/VIEW-R11-support-accessible-exploration-and-review.md)
- Addresses: [VIEW-R14 — Maintain Prototype Maturity](../../requirements/VIEW-R14-maintain-prototype-maturity.md)
