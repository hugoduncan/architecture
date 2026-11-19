# EM-R2 Support Multiple Independently Bounded Models

Revision: 2

## Subject

The independent protocol's model boundary and identity.

## Required outcome or constraint

Support multiple models of the same subject, including method-derived or competing
interpretations, without forced merging or equivalence. Each model must declare
its purpose, subject, scope, membership rules, and independent identity. Model
membership must not imply composition of the system described.

Distinguish models from methods, directories, and decomposition views. Entities,
links, and local vocabulary must resolve unambiguously within their owning model.
The same entity name, local suffix, or source locator in different models must not
silently establish identity or agreement. Changes to one model's vocabulary or
entities must not change another model implicitly.

Model and entity references must be concise and human-readable in comparisons.
Use short semantic model identifiers and prefix each model-local entity identifier
with its model ID. Full entity identifiers must be unique across the managed model
collection, including retained identities, and used in definitions and link targets.
Check collisions when bringing independent collections together; do not claim that
semantic identifiers are automatically unique worldwide. Never silently merge or
redirect colliding references. Names and paths can change without changing IDs.

## Rationale/source

The user identified FCA- and KAOS-derived alternatives associated with one Systura decision structure and requested that the model boundary and identifier be settled. The user then rejected UUIDs and required semantic model IDs and prefixed entity IDs to reduce comparison confusion.

## Satisfaction criterion

- Represent two differently bounded models for one subject with overlapping names
  and local suffixes, with distinct readable full entity IDs in definitions and
  link targets. Example: SYSFCA-publication versus SYSKAOS-publication.
- Represent two composition views inside one model without equating views to models.
- A missing local target does not resolve from another model; conflicting same-ID
  replicas are reported rather than silently merged or selected by location.
- Explain model membership independently of system composition and generation method.

- Reject unresolved model-prefix collisions when combining independent collections;
  no silent merge, suffix-only lookup, or reference redirection is permitted.
