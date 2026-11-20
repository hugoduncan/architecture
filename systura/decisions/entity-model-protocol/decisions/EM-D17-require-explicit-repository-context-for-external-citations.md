# EM-D17 Require Explicit Repository Context for External Citations

Revision: 1

## Subject

Repository context and resolution boundaries for external Systura Entities citations.

## Alternatives

Require separate explicit repository context; introduce a global repository-ID
registry or UUID; require a new compact syntax, serialization, or hosting service.

## Chosen alternative

Keep the Decisions boundary: references are repository-local. An external citation
must identify the intended repository separately and unambiguously for its consumer.
Supply the selected model/entity reference, such as SYSFCA-publication@3; exact
content additionally requires a full retained, reachable Git commit object ID.

These are required components and meanings, not prescribed record fields or a
serialization. Packaging belongs to the consuming document or interface. Do not
introduce a global repository-ID registry, repository UUID, new compact reference
syntax, mandatory repository field in each model, canonical hosting service or
transport, network discovery mechanism, or Decisions-record integration.

### Context is not model identity

A repository URL, local checkout path, or explicitly bound repository name can
supply context. URLs and paths locate repositories; they do not establish model
identity, semantic equivalence, or trust. A local name is usable only with an explicit
binding; an unexplained name such as origin is insufficient for an external consumer.

Moving a repository does not change model/entity IDs. Updating a locator must not
silently select an unrelated repository. A clone can supply retained content, but
a matching model ID alone does not establish that it is the intended repository
or model.

### Resolution

1. Establish which repository the citation means.
2. Apply the selected reference and historical-retrieval rules within that repository.
3. Require matching model/revision and, when supplied, entity.
4. For exact retrieval, require the specified retained, reachable full commit ID.
5. Report ambiguous context, unavailable content, and mismatches explicitly. Do not
   search unrelated repositories and substitute a matching ID.

Repository-context resolution does not authorize network access, cloning, or arbitrary
filesystem access. Those remain caller and implementation policy. Repository locators
are external citation context, not model-managed catalog paths.

## Rationale

The user adopted explicit repository context without a second global identity system.
This follows Decisions' repository-local reference boundary and preserves the selected
Entities model identities, exact-content checks, and no-substitution rules.

## Consequences

Consumers must make context bindings interpretable. A locator alone does not prove
trust or model continuity; the protocol does not automatically discover or access
repositories. Citation packaging is left to consumers rather than an unfinished
mandatory repository-identifier encoding.

EM-D18 separately closes the initial relationship set. Operation details, standalone
publication, and concrete cross-protocol embedding remain open. No repository registry, discovery service,
parser, store, or software component is created. Requirement satisfaction and
Addresses review remain separate.

## Relationships

- Addresses: [EM-R3 — Preserve Independent Model Lifecycle and References](../requirements/EM-R3-preserve-independent-model-lifecycle-and-references.md)
