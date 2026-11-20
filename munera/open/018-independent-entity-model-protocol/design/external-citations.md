# Selected external-citation context

EM-D17 keeps references repository-local and requires separate repository context
for external citations. Context must identify the intended repository unambiguously
for the consumer. Supply a model/entity reference; exact content also requires a
full retained, reachable Git commit object ID.

```text
Repository: https://example.org/team/architecture.git
Reference: SYSFCA-publication@3
Commit: <full retained, reachable commit ID>
```

These lines illustrate components, not required serialization or new record fields.
The consuming document/interface chooses packaging. No global repository registry,
repository UUID, mandatory model field, new compact syntax, hosting service/transport,
network discovery mechanism, or Decisions-record integration is required.

## Meaning and resolution

A repository URL, local checkout path, or explicitly bound repository name can supply
context. A locator does not establish model identity, semantic equivalence, or trust.
A local name requires an explicit binding; unexplained origin is insufficient.
Moving a repository preserves model/entity IDs. Locator updates must not silently
select unrelated repositories. Clones can supply retained content, but matching
model IDs alone do not prove the intended repository or model.

Establish the repository, then apply reference and historical-retrieval rules there.
Require matching model/revision/entity, and the specified retained reachable full
commit for exact retrieval. Report ambiguous context, unavailable content, and
mismatches. Never search unrelated repositories and substitute matching IDs.

Context resolution does not authorize network access, cloning, or arbitrary filesystem
access. These remain caller/implementation policy. External locators are not managed
catalog paths subject to model-storage path grammar.

Concrete cross-protocol embedding stays separate. No registry, discovery service,
parser, or store is created. See [external-citation cases](../model-boundary-examples/external-citations.md).
