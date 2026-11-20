# Selected relationship-entry format

EM-D15 selects one level-three heading per assertion within an entity's
Relationships section. The containing entity is the source.

```text
### <relation> <full-target-entity-id>
### part-of <full-target-entity-id> <decomposition-key>
```

Use exact lowercase tokens part-of, uses, provides, calls, accepts, returns. Headings
are unindented with one ASCII space between tokens. Require exactly one target;
only part-of takes a key, and it is required. Targets are bare full IDs without
revision, commit, display name, or path. Resolve target and key in the owning model
occurrence. No independent relationship IDs.

## Prose and boundaries

Prose below the heading states conditions or scope. It may be absent only if the
relation and endpoints suffice to interpret the assertion. An entry ends at the next
level-three heading or the end of Relationships; the section ends at the next
level-one or level-two heading. Fenced examples do not declare assertions.

Keep general discussion outside Relationships. Prose within it belongs to an entry.
An absent or empty section declares no outgoing links.

## Identity and checks

One assertion per source/relation/target, plus key for part-of. Different conditions
share one identity and must be described together. Both endpoints are actual members
of the same model; Part of keys are declared under Decomposition keys in that same
occurrence. Reject Part of self-links and cycles per model/key; allow multiple parents.

Do not generate inverse/transitive assertions. Derive relationship-index rows from
headings; conditions remain authoritative in the source definition. Existing relation
meanings remain unchanged. Structural checks do not establish semantic adequacy.

This differs deliberately from Decisions linked bullets: full target IDs already
support local resolution and prose supports multi-line conditions. EM-D16 selects exact token/path rules. EM-D17 selects external context; EM-D18 closes the initial six-type set without model-local extensions. EM-D19–EM-D21 select discovery, maintenance, and validation. No parser/store is created. See [relationship cases](../model-boundary-examples/relationships.md).
