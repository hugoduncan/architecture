# EM-D15 Use Headed Relationship Entries

Revision: 1

## Subject

Authored relationship-entry syntax in Systura Entities entity definitions.

## Alternatives

Use one heading per assertion with optional prose; use Decisions-style linked bullets;
encode conditions on one line or assign independent relationship IDs.

## Chosen alternative

Inside an entity's Relationships section, declare each assertion with an unindented
level-three heading. The containing entity is the source. Use these forms:

```text
### <relation> <full-target-entity-id>
### part-of <full-target-entity-id> <decomposition-key>
```

Use exactly the lowercase tokens part-of, uses, provides, calls, accepts, and returns.
Use one ASCII space between tokens and exactly one target. Only part-of has a key
token, and that token is required. Targets are bare full entity IDs: no revision,
commit, display name, or path in the heading. Resolve targets and decomposition keys
within the owning model occurrence. Do not assign independent relationship IDs.

### Description and boundaries

Prose after the heading describes scope or conditions. It is optional only when
the relation and endpoints suffice to interpret the assertion. An entry ends at the
next level-three heading or the end of the Relationships section. That section ends
at the next level-one or level-two heading. Fenced examples do not declare assertions.

Keep general discussion outside Relationships; prose inside belongs to an entry.
An absent or empty Relationships section declares no outgoing links.

### Identity and validation

Require one assertion per source/relation/target identity, plus decomposition key
for part-of. Different conditions do not create separate identities: describe them
together under one assertion. Both endpoints must be actual members of the same
model. A Part of key must be declared under Decomposition keys in that occurrence.

Reject Part of self-links and cycles per model/key; permit multiple parents. Do not
generate inverse or transitive assertions. Derive relationship-index rows from entry
headings; keep conditions in the authoritative source definition. Apply existing
semantic meanings and review rules; the syntax does not establish semantic adequacy.

## Rationale

The user adopted the proposed heading-based relationship format. Entities already
uses full IDs for local resolution; linked bullets would duplicate navigation or
names. Separate prose supports substantive scope and conditions without one-line
limits. This differs deliberately from Decisions relationship syntax while preserving
source ownership and the selected link identities.

## Consequences

The index is a discovery projection, not a complete interpretation of an assertion.
Different conditions share one link identity; historical citations remain separate
from model-local links. Invalid target membership or undeclared decomposition keys
cannot be repaired by name matching or historical fallback.

This selects relationship syntax, not new relation meanings or an extension mechanism.
EM-D16 separately selects identifier/key tokens and path rules. Repository identifier
encoding and operation details remain open. No Entities parser, store, or new software component is created.
Complete requirement satisfaction and Addresses review remain separate.

## Relationships

- Addresses: [EM-R1 — Keep Entity Models Language Independent and Bounded](../requirements/EM-R1-keep-entity-models-language-independent-and-bounded.md)
- Addresses: [EM-R2 — Support Multiple Independently Bounded Models](../requirements/EM-R2-support-multiple-independently-bounded-models.md)
