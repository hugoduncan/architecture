# External-citation decision

## 17. Require explicit repository context (EM-D17)

- **Subject:** Repository context and external citation resolution.
- **Alternatives:** Explicit context with consumer packaging; global registry/UUID;
  prescribed serialization, hosting service, or new compact syntax.
- **Chosen alternative:** References remain repository-local. External citations
  identify the intended repository unambiguously, plus reference and full retained
  reachable commit for exact content. URLs, checkout paths, or explicitly bound
  names can provide context, not proof of trust or identity. Establish context before
  applying existing match/retrieval rules. Fail on ambiguity, unavailability, or
  mismatch; never substitute an unrelated repository with a matching model ID.
  No implied network/cloning/filesystem permission. Packaging is consumer-selected.
- **Rationale:** The user adopted the Decisions boundary without adding another global
  identity system or coupling Entities to a hosting service.
- **Consequences:** No repository UUID, registry, mandatory model field, discovery
  service, transport, or Decisions-record integration. Locator changes must preserve
  intended context. Extensions, operations, and cross-protocol embedding remain open;
  no new software component is created.
