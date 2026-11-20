# Entity relationships

Only six relation types are supported initially. Meaning is defined by this protocol,
not model-local redefinition or endpoint labels.

| Token | Source → target meaning | Limits |
| --- | --- | --- |
| part-of | Source is a constituent of target in the named decomposition | Not directory containment, ownership, or shared lifecycle |
| uses | Source relies on target for a stated responsibility/behavior | Not necessarily a call, order, or unconditional use; not proposition-validity dependence |
| provides | Source supplies capabilities described by target contract | Not proof of conformance; no interface label or declaration required |
| calls | Source operation can directly invoke target operation | Not unconditional execution, call-site identity, or runtime instance |
| accepts | Source operation accepts input values described by target abstraction | No parameter entities; not every described value is valid in every context |
| returns | Source operation can return values described by target abstraction | Not guaranteed success or the only possible result |

Endpoints are entity definitions, not runtime values. Accepts/Returns concern values
described by abstractions; they do not force data/behavior separation. Roles depend
on substantive definitions, not mandatory labels.

## Entries

Author outgoing assertions in the source entity's Relationships section. No separate
authoritative edge records or backlinks. Use unindented level-three headings with
one ASCII space between tokens:

```text
### <relation> <full-target-entity-id>
### part-of <full-target-entity-id> <decomposition-key>
```

Use the exact lowercase tokens above. Exactly one bare full target ID is required;
no revision, commit, display name, or path. Only part-of takes a key, and it is required.
Targets must actually belong to the same model occurrence; matching prefixes alone
are insufficient. Keys resolve against local Decomposition keys, not kind labels.

Prose below states scope/conditions. It may be absent only if omission does not change
or obscure interpretation. Multiple conditions/reasons belong in one description.
An entry ends at the next level-three heading or section end; a level-one/two heading
ends Relationships. Fenced examples do not assert links. Keep general discussion
outside the section; prose inside belongs to an entry. An absent/empty section has
no outgoing assertions.

## Identity and composition

Link identity is source/relation/target, plus decomposition key for part-of, within
the owning model. Require one assertion per identity; no independent link IDs.
Different prose conditions do not create parallel identities. Changed prose can be
material despite unchanged link identity. Changing endpoint/type/key changes identity.

Different types can connect the same entities for distinct claims. Prefer precise
relations; do not repeat Calls/Accepts/Returns with a redundant Uses assertion.
Derive incoming navigation, not inverse or transitive assertions. Calls does not
automatically create a Uses assertion.

Reject Part of self-links and cycles per model/key. Multiple parents are allowed;
no strict tree or cross-key cycle inference. Other self-links/cycles depend on meaning:
recursive Calls can be valid. Do not impose a blanket DAG. Decomposition keys have
no implicit default and do not require independently modeled entities.

## Unsupported needs

Unknown relation tokens are validation errors: do not ignore them, map them to uses,
or index uninterpreted edges. No other/free-text type or model-local extension is
provided. Vocabulary cannot add types. Conditions cannot redefine existing meanings.

Retain unsupported needs as explicit questions/limitations in descriptive prose
outside Relationships, not asserted edges or cross-model links. The six relations
do not claim complete coverage. Declares, Instance of, Implements/Realises, Owns, and
Related to are not supported; locators or inaccurate Uses/Part of claims cannot
substitute for their meanings.

Future additions require a separate protocol change defining meaning, endpoint roles,
identity/fields, checks, index representation, and reader compatibility. No version
marker or migration mechanism is selected by this initial boundary. Structural checks
and [semantic review](validation.md) remain separate.
