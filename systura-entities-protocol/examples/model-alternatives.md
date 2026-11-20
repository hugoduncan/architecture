# Two models of one subject

Both models describe a hypothetical publication viewer. Their origin descriptions
are illustrative FCA/KAOS interpretations, not generated output or method completeness.

| Aspect | SYSFCA | SYSKAOS |
| --- | --- | --- |
| Purpose | Group responsibilities by shared concepts | Explore allocation of publication goals |
| Subject | Publication viewer | Publication viewer |
| Scope | Publication/rendering concepts and source module view | Publication coordination and external delivery contract |
| Membership | Abstractions needed for conceptual grouping and two composition views | Abstractions needed to explain goal allocation and external dependency |
| Repeated local suffix | publication | publication |
| Full entity ID | SYSFCA-publication | SYSKAOS-publication |
| Other entities | SYSFCA-rendering, SYSFCA-viewer-module | SYSKAOS-delivery |

[SYSFCA records](fca-records.md) include two Part of assertions from rendering to
publication, with distinct logical-structure and code-organization keys. Those are
two views inside one model, not two model identities. Cycle checks stay separate.
[SYSKAOS records](kaos-records.md) include a Uses assertion to delivery, not composition:
an external dependency can be a model member without being a system constituent.

A single independent decision document can discuss both models. This does not make
it their definition owner or couple lifecycles. A model revision or retirement in
SYSFCA does not alter SYSKAOS or retire that document.

The same name Publication does not establish equivalence. Even if both records cite
the same source location, interpretation and identity remain model-local. Missing
SYSFCA-publication cannot resolve as SYSKAOS-publication. No shared authoritative
entity record or cross-model relationship follows from either explicit prefix.

Rename the FCA model's display name or directory while preserving continuing meaning:
retain SYSFCA. Regenerate it through a different method: review assertions and identity,
not just method name. Maintain an independent alternative: allocate another model ID.
If a purpose/subject change would make continuity misleading, use a new model ID.

Two conflicting copies claiming SYSFCA are not independent models distinguished by
path. Report ambiguity/conflict. Different repositories using SYSFCA for unrelated
models need explicit collision reconciliation before collection integration.
