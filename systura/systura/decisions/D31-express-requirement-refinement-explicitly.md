# D31 Express Requirement Refinement Explicitly

Revision: 1

## Subject

Traceability from a more specific requirement to a broader requirement.

## Alternatives

- Use Related to and prose without a distinguished refinement edge.
- Use Depends on, conflating refinement with validity dependence and review pins.
- Add an unpinned, requirement-to-requirement Refines relationship.

## Chosen alternative

Add `Refines` with index value `refines`. Its source is the more specific child
requirement; its target is the broader parent requirement. Both endpoints must be
requirements. Use the ordinary unpinned `ID — Title` Markdown label and indexed
path. Reject self-refinement and cycles composed of Refines edges, including across
entities and archived records. Multiple parents are permitted when each relationship
is explicitly justified by the child obligation.

The child states a more concrete obligation contributing to the parent's outcome.
The author must explain that contribution in the child rationale or parent refinement
map. A link does not assert that the child alone, or all listed children jointly,
fully satisfy the parent. It supplies no AND/OR grouping, proof of coverage, inheritance,
approval, or automatic transitive assertion. Do not duplicate inverse edges.

Refines is not a Depends on assertion and has no target pin or automatic freshness
stream. Review refinement adequacy when meanings change; declare a separate Depends
on only when actual validity dependence is intended. Preserve the existing pin policy
and relationship meanings selected by D24. No task allocations or existing Related to
links are silently reinterpreted.

## Rationale

The user requested lower-level CLI requirements that refine the high-level goals and
explicitly requested the Refines relationship type. A distinguished edge expresses
that intent without misusing generic relevance or introducing automatic approval.

## Consequences

Protocol and development relationship specifications include the new type. Graph
consumers must preserve its direction and kind. Structural validation can check types,
self-links and cycles, but cannot establish semantic refinement or completeness.
The current Python parser does not support Refines or existing pins; runtime support
remains tooling work, not a claim made by this model/protocol change. No historical
records are migrated or governing decisions replaced by adding this relation.

## Relationships

- Related to: [D24 — Pin Reviewable Relationship Target Revisions](D24-pin-reviewable-relationship-target-revisions.md)
- Addresses: [R3@1 — Discover Incoming and Outgoing Relationships](../requirements/R3-discover-incoming-and-outgoing-relationships.md)
