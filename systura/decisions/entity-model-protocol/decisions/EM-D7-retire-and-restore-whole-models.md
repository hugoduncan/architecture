# EM-D7 Retire and Restore Whole Models

Revision: 1

## Subject

Retirement and restoration of Systura Entities models.

## Alternatives

Use whole-model lifecycle transitions with revision advances; give each entity an
independent retirement lifecycle; treat retirement as an immutable snapshot or deletion.

## Chosen alternative

Retire and restore at whole-model scope. Active means only not retired; it does
not mean approved, correct, preferred, or consistent with current code.

Retirement preserves the model and entity IDs, advances the model revision under
the selected allocation rules, and is recorded in Git. Keep retired models
discoverable. Retirement must not make retained historical content unavailable.

Restore under the same IDs only if their meaning continues. Restoration advances
the model revision even when descriptive content is unchanged. Record retirement
and restoration in separate commits so both transitions remain available.

Retired models remain editable under the same materiality and identity rules.
Retirement is not an immutable snapshot; retained Git occurrences preserve exact
earlier content. A non-material maintenance edit may retain the revision after
review, but retirement and restoration themselves always advance it.

An independently maintained alternative receives a new model ID. Creating it does
not automatically retire the existing model or redirect citations. Retirement or
restoration must not change another model's lifecycle or the lifecycle of a
Decisions record that cites the model. Existing citations keep their targets.

Initially, entities have no separate retirement lifecycle. Removing an entity
changes model membership and advances the whole-model revision. Its ID remains
reserved and its earlier occurrences remain retrievable. Links in the resulting
model must resolve within that model occurrence; historical presence is not a
substitute for a missing current target.

## Rationale

The user adopted the proposed lifecycle rules. Whole-model transitions follow the
selected revision unit without introducing independent entity lifecycle states.
They preserve reference meaning and separate model maintenance from the lifecycle
of independent consumers. These are independently stated Entities rules, not a
runtime dependency on Decisions.

## Consequences

Lifecycle transitions require revision advances even without changed descriptive
meaning. Retired content remains maintainable and discoverable, while Git retains
exact occurrences. Removing an entity requires review of links in the resulting
model, not fallback to a historical entity.

This choice does not select storage paths, archive layout, lifecycle record syntax,
replica reconciliation, or cross-protocol citation integration. EM-D8 separately
selects historical retrieval operations. No tooling implementation or complete
requirement satisfaction is claimed.

## Relationships

- Addresses: [EM-R3 — Preserve Independent Model Lifecycle and References](../requirements/EM-R3-preserve-independent-model-lifecycle-and-references.md)
