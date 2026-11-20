# Adopted relationship-boundary cases

These are design cases for EM-D18, not parser conformance tests.

- A valid calls assertion retains the protocol's possible-direct-invocation meaning.
  Scope/conditions can explain when it applies, but cannot redefine calls as ownership.
- An authored corresponds-to assertion is an unknown relation and a validation error.
  Do not silently discard it, index an uninterpreted edge, or convert it to uses.
- Declaring corresponds-to in vocabulary.md does not create a relation type. Kind
  labels and decomposition keys do not extend the relation grammar.
- A model needs correspondence between alternatives. It can state in existing
  descriptive prose outside Relationships: "Unknown: This model needs correspondence
  between alternative abstractions; the initial protocol does not represent it."
  This does not assert a cross-model edge or satisfy the missing modeling need.
- Neither other nor a free-text heading is a generic relationship escape mechanism.
- A future relation proposal must define meaning, endpoint roles, identity, fields,
  checks, index representation, and existing-reader compatibility. It cannot claim
  support merely because a tool can preserve its spelling.
- This decision does not invent a protocol-version marker, migration process, or
  automatic downgrade rule. Those require separate decisions if later needed.
