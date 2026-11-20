# Adopted external-citation cases

These are design cases for EM-D17, not implemented repository-access operations.

- A citation supplies a repository URL, SYSFCA-publication@3, and a full commit ID.
  Establish repository context, then require matching retained commit/model/revision/
  entity under EM-D8. The URL alone does not establish trust or identity.
- Repository context and SYSFCA@3 without a commit identify a model revision, not
  one exact state. Return retained occurrences under the selected retrieval rules.
- A local checkout path can supply context. It is not a repository-root-relative
  catalog path and does not authorize arbitrary filesystem access.
- A bound local name works where its binding is explicit to the consumer. An
  unexplained origin is ambiguous outside the originating checkout.
- A repository moves: update the locator without changing model/entity IDs, but
  do not silently bind it to an unrelated repository.
- A clone holds the required retained content. It can supply that content when
  established as the intended context; matching a model ID alone is insufficient.
- Intended repository unavailable: report unavailability. A same-named model in
  another repository is not a substitute.
- Repository context is clear but commit/revision/entity does not match: fail under
  existing exact-retrieval rules. Clear context does not weaken content validation.
- A URL appears in a citation: this does not authorize fetching, cloning, or network
  discovery. Caller and implementation policy controls access.
- A consumer stores citation components in its own document or interface format.
  No protocol-required serialization, repository UUID, or model header field follows.
