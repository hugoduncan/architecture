# R1 Relevant Propositions are Discoverable

Revision: 1

## Subject

Discovery of Systura propositions through indexes and definition paths.

## Required outcome or constraint

Propositions must be discoverable using grep and other command line tools,
including after retirement or restoration.

## Rationale/source

Here, relevant means matching a supplied ID or literal title term, not inferred
semantic relevance. Readers need to locate recorded development information
without relying on memory of earlier sessions or reading every definition.

## Satisfaction criterion

- Given an active proposition ID, an exact ID-field search across the indexes
  returns exactly one entry whose path resolves to its matching definition.
- Given a word present in an index title, a case-insensitive literal search of
  the indexes returns that entry without requiring any definition to be read.
- Given a retired proposition ID, the archived indexes return exactly one
  matching entry with a valid archived path, and the active indexes return none.
  The locations distinguish retirement from active status.
- After restoration, the same ID has exactly one active entry and no archived
  entry, and its path resolves to the restored definition.
- After retirement or restoration, repository references to the moved definition
  resolve to its new location, unless explicitly changed to identify a replacement.

These cases establish ID and literal-text discovery, not semantic search recall
or a guarantee that every relevant proposition will be found for an arbitrary query.
