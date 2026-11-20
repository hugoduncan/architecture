# Closed initial relationship set

EM-D18 initially permits only part-of, uses, provides, calls, accepts, and returns.
Their meanings belong to the protocol. Assertion-specific scope/conditions may
clarify a use but must not redefine a relation.

Vocabulary entries declare kind labels and decomposition keys, not new relations.
No model-local extension, other token, or free-text relationship type is selected.
Unknown relation tokens are explicit validation errors: do not ignore them, map
them to uses, or index them as uninterpreted edges.

When a need cannot be expressed, record an explicit question or limitation in
existing descriptive prose outside Relationships. Do not invent an asserted edge
or force meaning into a nearby relation. This prose is not an indexed relationship,
a cross-model link, or a claim that the missing meaning is represented.

A future relation requires a separate protocol change defining meaning/endpoint
roles, assertion identity/fields, structural/semantic checks, index representation,
and reader compatibility. No protocol-version marker or migration mechanism is
selected here. Models/tools cannot silently extend the grammar.

The six relations do not claim complete modeling coverage. EM-D19 selects discovery.
EM-D20–EM-D22 select maintenance, validation, and standalone publication.
Concrete cross-protocol integration remains outside this task.
No parser/store or new software component is created. See [boundary cases](../model-boundary-examples/relationship-boundary.md).
