# Selected replica reconciliation

EM-D9 requires explicit identity and materiality review before integration, following
the Decisions pattern. A clean Git merge is not semantic agreement.

- Identical copies with the same model ID are replicas, not independent models.
  Preserve required commit provenance.
- Different text under one model ID/revision requires materiality review. Non-material
  differences are allowed; explicitly select or combine current wording and preserve
  required exact occurrences.
- Different revisions require continuity and change review. Neither the largest
  revision nor the newest commit automatically selects the current model.
- Materially different meanings under one model ID/revision are an allocation
  conflict. Report it and stop integration.
- Unrelated models claiming one ID are an identity collision. Require explicit
  identity/reference reconciliation before combining collections.
- An independently maintained alternative needs a new model ID. Do not redirect
  citations to the original model.

Apply existing revision rules: material integration allocates above all retained
allocations; non-material integration may retain the revision after review. Review
membership, entity identity, links, vocabulary, and lifecycle across the whole result.
Active/retired disagreement requires explicit lifecycle review; integration must not
bypass revision advances or separately recorded retirement/restoration transitions.

Preserve required historical occurrences and citation targets. Do not silently
renumber revisions, rewrite IDs, or replace cited content. Allocating a later revision
does not repair an earlier material allocation conflict.

The protocol specifies review obligations and valid-result conditions, not a merge
algorithm, coordination service, or automatic repair operation. Known identity or
material allocation conflicts stop with explicit errors. The initial protocol need
not supply a repair operation; any later mechanism must preserve retained reference
meaning. Structural checks cannot decide semantic equivalence or materiality.

EM-D10 selects reference syntax and EM-D11 selects storage layout. EM-D13–EM-D16 select exact record
grammar and EM-D21 selects validation. Concrete cross-protocol integration remains separate. No tooling support is claimed.
