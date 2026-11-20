# EM-D4 Use Whole-model Versions

Revision: 1

## Subject

The unit of versioning for a Systura Entities model.

## Alternatives

Whole-model revisions; independently versioned entity and vocabulary records with
an additional manifest to select a complete model state.

## Chosen alternative

Use whole-model material revisions. Review the model header, entity definitions,
source-owned links, and model-local vocabulary together. Entities do not receive
independent revisions. EM-D5 specifies numbered material revisions and exact
historical retrieval.

A model ID identifies the continuing model. Its revision identifies materially
unchanged model meaning, not one exact set of bytes. An entity citation also names
its full entity ID within that model revision. For exact content, identify a
retained Git commit containing the matching model ID and revision. Interpret links
and vocabulary within that historical occurrence, never against current content.
Report unavailable historical content rather than substitute another state or model.

## Rationale

The user selected whole-model versions, then explicitly selected Systura Decisions-style
material revisions rather than immutable snapshot numbers. Model-local context gives
entities meaning; reviewing the whole model avoids independent record-version coordination.

## Consequences

A material entity, link, or vocabulary change can advance the model revision while
preserving continuing model/entity identities. Non-material wording or navigation
changes may retain the revision after review. Changes that make continuing identity
misleading still require a new identity under the selected model-boundary rules.

The protocol must define its rules independently; matching Decisions mechanics does
not create a Decisions runtime dependency or shared lifecycle. No independent entity
revisions, mandatory duplicate snapshots, or separate publication operation are
introduced. EM-D6 supplies materiality cases; EM-D7 supplies retirement/restoration
rules. EM-D9 supplies replica reconciliation. EM-D10 selects reference syntax; EM-D11 selects storage layout; exact record grammar remains open. No implementation or complete requirement satisfaction is claimed.

## Relationships

- Addresses: [EM-R3 — Preserve Independent Model Lifecycle and References](../requirements/EM-R3-preserve-independent-model-lifecycle-and-references.md)
