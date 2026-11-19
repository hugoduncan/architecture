# VIEW-R11 Support Accessible Exploration and Review

Revision: 2

## Subject

Basic accessibility of viewer exploration and review.

## Required outcome or constraint

Make supported actions operable by keyboard with visible focus. Use meaningful
control labels, readable text, and clear page structure. Show loading, empty,
error, and operation-result states as readable text, not through color alone.
Provide a non-spatial list/detail route to model and review information; graph
position, hover, and dragging must not be the only ways to reach content.

Keep content and controls usable at narrow window sizes. Layout changes must
preserve selection and review context or explicitly invalidate a review; they
must not silently reset a judgment or trigger publication.

Only basic accessibility is required. Screen-reader operation, spoken status
announcements, assistive-tool testing, desktop automation authorization, and formal
accessibility conformance certification are not acceptance requirements. Existing
accessible names and live-region markup may remain without a speech-verification
obligation.

## Rationale/source

The user narrowed the viewer to basic accessibility after spoken screen-reader
checks exceeded the prototype's needs. This refines VIEW-R1 through keyboard access,
clear presentation, and a non-spatial route without a specialist acceptance process.

## Satisfaction criterion

- Use keyboard-only input for supported exploration and review actions; focus is
  visible and controls have meaningful labels.
- Inspect definitions and relationships through the list/detail route without
  relying on hover, dragging, or graph position.
- Check that loading, empty, error, and operation-result states have readable text.
- At a narrow viewport, reach required information and controls. Resize during
  review without publication or silent loss of selection or judgment.

Apply these checks to implemented workflows; they do not require deferred review
features to exist. No screen-reader or spoken-output check is required. These
criteria define obligations, not implementation evidence or satisfaction claims.

## Relationships

- Refines: [VIEW-R1 — Explore and Review Systura Models](VIEW-R1-explore-and-review-systura-models.md)
