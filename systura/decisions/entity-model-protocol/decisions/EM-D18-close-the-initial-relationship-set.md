# EM-D18 Close the Initial Relationship Set

Revision: 1

## Subject

Relationship-extension boundary for the initial Systura Entities protocol.

## Alternatives

Use a closed set of six types; allow model-local relationship extensions; accept
unknown types as uninterpreted edges or map them to a generic relation.

## Chosen alternative

Initially support only part-of, uses, provides, calls, accepts, and returns. Their
meanings are defined by the protocol. Models can supply assertion-specific scope
and conditions but must not redefine a relation.

Vocabulary entries define kind labels and decomposition keys, not relationship
types. No model-local relationship-extension mechanism, other token, or free-text
relationship type is introduced.

An unknown relation token is an explicit validation error. Do not ignore it, map
it to uses, or index it as an uninterpreted edge.

### Unsupported modeling needs

If the six types cannot express a need, record an explicit question or limitation
in descriptive prose outside Relationships. Do not invent an asserted edge or force
meaning into a nearby existing relation. Such prose is not an indexed relationship,
a cross-model link, or a claim that the missing meaning is represented.

For example, a model may state that it needs correspondence between alternative
abstractions but the initial protocol does not represent that relationship. Keep
that need explicit rather than treating it as an extension declaration.

### Future extension

Adding a relation requires a separate protocol change defining:

- Meaning and permitted endpoint roles.
- Assertion identity and required fields.
- Structural and semantic checks.
- Index representation and compatibility with existing readers.

This choice does not select a protocol-version marker or migration mechanism.
Models and tools must not silently extend the current grammar.

## Rationale

The user adopted a closed initial set consistent with the selected six-token index
and heading formats. The initial protocol remains small without claiming that these
six types cover every modeling need. Missing expressiveness stays visible rather
than being hidden by a generic or redefined relation.

## Consequences

Unknown relations are errors, not partially supported assertions. Prose can retain
unresolved needs but cannot supply an additional structural edge. Future changes
need explicit semantics and compatibility treatment; no extension machinery is
implemented or selected here.

EM-D19 separately selects discovery. Maintenance, validation operations, standalone
publication, and concrete cross-protocol integration remain open. No parser, store, or software component is
created. Requirement satisfaction and Addresses review remain separate.

## Relationships

- Addresses: [EM-R1 — Keep Entity Models Language Independent and Bounded](../requirements/EM-R1-keep-entity-models-language-independent-and-bounded.md)
- Addresses: [EM-R2 — Support Multiple Independently Bounded Models](../requirements/EM-R2-support-multiple-independently-bounded-models.md)
