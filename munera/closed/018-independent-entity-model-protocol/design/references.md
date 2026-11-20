# Selected reference syntax

EM-D10 uses the Decisions `<ID>@<revision>` form at model scope.

| Reference | Example | Meaning |
| --- | --- | --- |
| Logical model | `SYSFCA` | Continuing model, not a particular revision |
| Logical entity | `SYSFCA-publication` | Continuing entity within its owning model |
| Model revision | `SYSFCA@3` | Model revision 3; potentially several exact occurrences |
| Entity at model revision | `SYSFCA-publication@3` | Entity within SYSFCA revision 3; no independent entity revision |

Parse the revision at the final `@`. Require a positive decimal integer without
leading zeroes and reserve `@` from identifiers. EM-D16 specifies local-ID grammar.
The model prefix identifies the owner, so an entity reference selects its owning
model's revision and then the full entity ID.

## Exact citations

Keep the full retained, reachable Git commit ID as a separate component. For example:

```text
Reference: SYSFCA-publication@3
Commit: <full retained, reachable Git commit ID>
```

These lines illustrate components, not selected record fields. Require matching
model ID/revision and entity at the supplied commit. A commit does not replace the
revision number. Without a commit, revision lookup returns retained occurrences;
never silently choose one exact state. EM-D8 supplies retrieval and failure rules.

References are repository-local; external citations must identify the repository.
Current paths and repository location changes do not alter the logical target.
EM-D17 selects external repository context and leaves packaging to consumers.

## Model-local links

Authored entity-to-entity links use bare full IDs, such as `SYSFCA-publication`,
without a revision or commit. Resolve them in the owning model occurrence, not
against the latest entity or an independently pinned target revision.

Historical citations can select a revision and commit. Neither syntax grants
cross-model link permission. No Decisions-style target pins or freshness mechanism
is introduced. Embedding Entities citations in Decisions records remains separate
integration work; no existing tool support is claimed.
