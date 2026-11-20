# EM-D6 Classify Model Changes by Meaning and Identity

Revision: 1

## Subject

Material change and identity continuity in Systura Entities models.

## Alternatives

Revise for every text change; judge materiality by edit size or importance; classify
changes by asserted meaning and review identity continuity separately.

## Chosen alternative

A model change is material if it changes what the model asserts about its subject,
which entities it describes, or how its definitions and relationships are interpreted.
Materiality concerns meaning, not edit size or perceived importance.

### Identity before revision

First review whether the model still describes the same continuing subject under
its continuing purpose and boundary. A change that makes continuing identity
misleading requires a new model ID. An independently maintained alternative also
requires a new model ID. Refinements that preserve continuing meaning do not
automatically require a new ID.

Then review asserted meaning. A material change to a continuing model advances its
whole-model revision. A change only to expression may retain the revision after
review. An entity identity also requires continuity: refining its definition may
preserve its ID; replacing it with a different abstraction requires a new entity
ID. Both are material to the containing model, but neither necessarily requires
a new model ID. Never repurpose an entity ID.

### Classification

| Change | Treatment |
| --- | --- |
| Add or remove an entity from model membership | Material |
| Change entity meaning, responsibility, contract, or boundary | Material; review entity identity continuity |
| Add, remove, retarget, or change relationship meaning or conditions | Material |
| Change a Part of decomposition key or its interpretation | Material |
| Change vocabulary or kind-label meaning | Material if model interpretation changes |
| Add or remove an assigned kind label | Material if the entity assertion changes |
| Resolve an open question with substantive model content | Material, including content previously marked Unknown |
| Change scope or membership criteria | Material; new model ID if continuing identity becomes misleading |
| Correct spelling, formatting, or wording without changing meaning | Non-material after review |
| Rename a display name or repair a path without changing its referent | Non-material after review |
| Repair a source locator for the same source abstraction | Non-material after review |
| Change a locator to a different source abstraction | Material; review entity identity |
| Correct descriptive origin or method metadata | Non-material unless required interpretation changes |
| Rebuild a derived index without changing authoritative content | No material revision |

### Boundary cases

- Correction is not an exemption. Fixing a wrong relationship is material because
  the previous model asserted something different.
- Adding a previously omitted entity is material even if it already existed in
  the described system.
- External code changes do not themselves revise the model. Changes to the model's
  assertions in response may be material.
- Regeneration or a different method does not automatically require a revision or
  new model ID. Review the resulting meaning and identity continuity.
- A clarification that changes the supported interpretation is material, even if
  it matches the author's original intent.
- If any edit in a combined change is material, that change requires a new model
  revision. Do not allocate one revision per edited entity.
- If classification is uncertain, leave the judgment unresolved. Do not claim that
  retaining the revision has been justified. Structural checks and byte comparisons
  cannot supply semantic judgment.

## Rationale

The user adopted these rules after selecting Decisions-style material revisions
at whole-model scope. Changed assertions need a new revision; changed identity needs
a new ID; changed expression alone can retain a revision after review. An entity
model is an evolving description, not a record of one selected alternative, so
material model changes do not universally use the replacement rule for established
Decisions choices.

## Consequences

Small changes can be material and large editorial changes can be non-material.
Model-local vocabulary and relationships must be reviewed with entity definitions.
Review remains semantic and cannot be inferred from structural validity. These
rules complement EM-D3's identity boundary and EM-D4/EM-D5's revision mechanics.

Retirement and restoration remain separate lifecycle decisions; they can require
revision advances without changes to descriptive meaning. Their rules are not
selected here; EM-D7 separately selects them. EM-D9 separately selects replica reconciliation. EM-D10 selects reference syntax. EM-D11 selects storage layout. Exact record grammar and standalone publication remain open. No tooling implementation or complete requirement
satisfaction is claimed.

## Relationships

- Addresses: [EM-R2 — Support Multiple Independently Bounded Models](../requirements/EM-R2-support-multiple-independently-bounded-models.md)
- Addresses: [EM-R3 — Preserve Independent Model Lifecycle and References](../requirements/EM-R3-preserve-independent-model-lifecycle-and-references.md)
