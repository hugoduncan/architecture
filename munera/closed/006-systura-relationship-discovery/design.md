# Systura relationship discovery

Implement the user's accepted recommendation: explicit typed Markdown links in
proposition definitions, a derived relationship TSV index, and a small generator
and checker. Record relevant requirements and decisions in Systura itself.

Definitions are authoritative. Support Addresses, Affects, Depends on, Replaces,
and Related to. Preserve archived relationships without treating them as active
support. No manually maintained backlinks, inference, graph database, or viewer.

Acceptance: incoming/outgoing edges can be found by ID without reading unrelated
definitions; generation is deterministic; invalid IDs, paths, duplicate edges,
and stale output are detected; retirement/restoration retains identity and edges
when links and proposition indexes are updated. Test real files without mocks.
