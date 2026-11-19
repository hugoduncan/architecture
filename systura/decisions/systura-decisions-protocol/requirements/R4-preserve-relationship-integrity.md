# R4 Preserve Relationship Integrity

Revision: 1

## Subject

Agreement between authored relationships, proposition identities, and their
published discovery index.

## Required outcome or constraint

Relationship discovery must reflect authoritative definitions. Invalid links,
duplicate assertions, and stale derived output must be detectable. Retirement
and restoration must preserve relationships by ID while allowing status-sensitive
interpretation through proposition indexes. Selected reviewable links also retain
their explicit target revision basis. Navigation/index maintenance must not silently
advance that basis or turn an absent pin into an apparent completed review. A stale
known pin differs from an invalid logical target; the discovery index alone need
not carry review bases or establish freshness.

## Rationale/source

The user requested stable IDs, updated references on retirement/restoration, and
accepted a generator/checker rather than another independently maintained index.

## Satisfaction criterion

- Generation fails for unknown endpoint IDs, incorrect target paths or titles,
  unsupported relation labels, invalid endpoint types, or duplicate triples.
- A failed validation leaves the existing derived index unchanged.
- Repeated generation with unchanged inputs produces identical output; check
  fails for missing or stale output and does not modify it.
- After moving a definition and its index entry to the archive and updating
  links, generation retains its incoming and outgoing edge IDs. The archived
  proposition index identifies its retired status.
- Restoring it under the same ID, with updated paths, preserves those edges and
  makes its active status resolvable again. Neither transition invents backlinks.

## Relationships

- Related to: [R3 — Discover Incoming and Outgoing Relationships](R3-discover-incoming-and-outgoing-relationships.md)
